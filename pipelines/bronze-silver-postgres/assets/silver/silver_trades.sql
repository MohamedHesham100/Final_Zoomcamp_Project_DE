/* @bruin
name: silver_trades
type: pg.sql
connection: postgres-default
materialization:
  type: table

columns:
  - name: symbol
    type: varchar
    checks:
      - name: not_null

custom_checks:
  - name: table_not_empty
    description: "Ensure silver_trades is not empty"
   
    query: "SELECT CASE WHEN COUNT(*) > 0 THEN 0 ELSE 1 END FROM silver_trades"
    value: 0
@bruin */

SELECT 
    symbol,
    price,
    quantity,
    TO_TIMESTAMP(trade_time / 1000) AS trade_timestamp,
    compliance_status,
    (price * quantity) AS total_value,
    NOW() AS processed_at
FROM trades_live;