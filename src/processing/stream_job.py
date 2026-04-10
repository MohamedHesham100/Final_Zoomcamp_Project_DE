from pyflink.table import EnvironmentSettings, TableEnvironment
import uuid

# =========================
# 1. Environment Setup
# =========================
env_settings = EnvironmentSettings.in_streaming_mode()
t_env = TableEnvironment.create(env_settings)

config = t_env.get_config().get_configuration()
config.set_string("parallelism.default", "1")

# =========================
# 2. Kafka Source (Redpanda)
# =========================
group_id = "flink_crypto_stable_v1"

t_env.execute_sql(f"""
CREATE TABLE raw_trades (
    symbol STRING,
    price DOUBLE,
    quantity DOUBLE,
    trade_time BIGINT,
    is_buyer_mm BOOLEAN,
    compliance_status STRING,
    proc_time AS PROCTIME() 
) WITH (
    'connector' = 'kafka',
    'topic' = 'raw_trades',
    'properties.bootstrap.servers' = 'redpanda:29092',
    'properties.group.id' = '{group_id}', 
    'scan.startup.mode' = 'earliest-offset', 
    'format' = 'json',
    'json.ignore-parse-errors' = 'true'
)
""")


t_env.execute_sql("""
CREATE TABLE trades_live (
    symbol STRING,
    price DOUBLE,
    quantity DOUBLE,
    trade_time BIGINT,
    compliance_status STRING
) WITH (
    'connector' = 'jdbc',
    'url' = 'jdbc:postgresql://postgres:5432/pure_market',
    'table-name' = 'trades_live',
    'username' = 'user',
    'password' = 'password',
    'driver' = 'org.postgresql.Driver',
    'sink.buffer-flush.max-rows' = '100',
    'sink.buffer-flush.interval' = '1s'
)
""")

# =========================
# 4. Postgres Sink (Aggregated 10s)
# =========================

t_env.execute_sql("""
CREATE TABLE market_stats (
    symbol STRING,
    window_start TIMESTAMP(3),
    window_end TIMESTAMP(3),
    avg_price DOUBLE,
    total_volume DOUBLE,
    trades BIGINT,
    PRIMARY KEY (symbol, window_start) NOT ENFORCED
) WITH (
    'connector' = 'jdbc',
    'url' = 'jdbc:postgresql://postgres:5432/pure_market',
    'table-name' = 'market_stats',
    'username' = 'user',
    'password' = 'password',
    'driver' = 'org.postgresql.Driver',
    'sink.buffer-flush.max-rows' = '1',
    'sink.buffer-flush.interval' = '0'
)
""")

# =========================
# 5. Debugging Sink
# =========================
t_env.execute_sql("""
CREATE TABLE debug_print (
    symbol STRING,
    price DOUBLE
) WITH ('connector' = 'print')
""")

# =========================
# 6. Execution Pipelines
# =========================
statement_set = t_env.create_statement_set()

statement_set.add_insert_sql("""
INSERT INTO trades_live
SELECT symbol, price, quantity, trade_time, compliance_status
FROM raw_trades
""")

statement_set.add_insert_sql("""
INSERT INTO market_stats
SELECT
    symbol,
    TUMBLE_START(proc_time, INTERVAL '10' SECOND),
    TUMBLE_END(proc_time, INTERVAL '10' SECOND),
    AVG(price),
    SUM(quantity),
    COUNT(*)
FROM raw_trades
GROUP BY symbol, TUMBLE(proc_time, INTERVAL '10' SECOND)
""")

statement_set.add_insert_sql("INSERT INTO debug_print SELECT symbol, price FROM raw_trades")

print("🚀 Flink Job Starting (Back to Original DB)...")
statement_set.execute().wait()