from kafka import KafkaProducer
import json
from src.producer.binance_client import start_stream
from src.producer.schema import build_trade_message


producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)
TOPIC = "raw_trades"

symbols = [
    "BTCUSDT", "ETHUSDT", "ADAUSDT", "DOTUSDT", "MATICUSDT", "NEARUSDT", # Halal
    "SOLUSDT", "AVAXUSDT", "LINKUSDT",                                  # Doubtful
    "XRPUSDT", "AAVEUSDT", "COMPUSDT", "DOGEUSDT", "SHIBUSDT", "MKRUSDT"  # Haram
]


def handle_trade(data):
    try:
        
        message = build_trade_message(data)

        
        producer.send(TOPIC, value=message)

        
        price = message["price"]
        symbol = message["symbol"]

        print(f"📦 [Bronze + Kafka] Logged: {symbol} @ {price}")

    except Exception as e:
        print("Producer error:", e)


# =========================
# Start Streaming
# =========================
if __name__ == "__main__":
    start_stream(symbols, handle_trade)