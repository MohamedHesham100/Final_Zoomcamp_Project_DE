/* @bruin
name: daily_crypto_metrics
type: pg.sql
connection: postgres-default
materialization:
  type: table
retries: 2
retry_delay: 300
start_date: "2026-01-01"


depends:
  - silver_trades

columns:

  - name: metric_id
    description: "Unique identifier for each daily metric record"
    checks:
      - name: unique
      - name: not_null 
  - name: symbol
    description: "The cryptocurrency pair (e.g., BTCUSDT)"
  - name: trade_date
    description: "The date when the trades occurred"
  - name: compliance_status
    description: "The Sharia compliance status: Halal, Haram, or Doubtful based on predefined financial filters"
  - name: total_trades
    description: "Total number of transactions recorded for this symbol on this day"
  - name: avg_price
    description: "The volume-weighted average price (rounded to 2 decimals)"
  - name: total_quantity
    description: "The total amount of the asset traded"
  - name: total_volume_usd
    description: "The total value of all trades in USD (rounded to 2 decimals)"
  - name: price_spread
    description: "The difference between the highest and lowest price of the day"
  - name: volatility_percentage
    description: "The percentage of price movement relative to the average price (Risk Indicator)"
  - name: last_updated
    description: "Timestamp of the last pipeline run"

custom_checks:
  
  - name: check_positive_prices
    description: "Ensure average price is always positive"
    query: "SELECT CASE WHEN MIN(avg_price) >= 0 THEN 0 ELSE 1 END FROM daily_crypto_metrics"
    value: 0
  
  - name: check_volume_consistency
    description: "Ensure total volume is greater than zero"
    query: "SELECT COUNT(*) FROM daily_crypto_metrics WHERE total_volume_usd <= 0"
    value: 0
@bruin */

SELECT 
    MD5(symbol || DATE(trade_timestamp)::text || compliance_status) AS metric_id,
    symbol,
    DATE(trade_timestamp) AS trade_date,
    compliance_status,
    COUNT(*) AS total_trades,
    ROUND((SUM(price * quantity) / NULLIF(SUM(quantity), 0))::numeric, 2) AS avg_price,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(price * quantity)::numeric, 2) AS total_volume_usd,
    MIN(processed_at) AS source_min_processed_at,
    MAX(processed_at) AS source_max_processed_at,
    ROUND((MAX(price) - MIN(price))::numeric, 2) AS price_spread,
    ROUND(((MAX(price) - MIN(price)) / NULLIF(AVG(price), 0) * 100)::numeric, 2) AS volatility_percentage,
    NOW() AS last_updated
FROM silver_trades
WHERE trade_timestamp >= CURRENT_DATE - INTERVAL '2 day'
GROUP BY symbol, DATE(trade_timestamp), compliance_status;