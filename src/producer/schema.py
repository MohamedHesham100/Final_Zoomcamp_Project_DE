import time

HALAL = {"BTCUSDT", "ETHUSDT", "ADAUSDT", "DOTUSDT", "MATICUSDT", "NEARUSDT"}
DOUBTFUL = {"SOLUSDT", "AVAXUSDT", "LINKUSDT"}
HARAM = {"XRPUSDT", "AAVEUSDT", "COMPUSDT", "DOGEUSDT", "SHIBUSDT", "MKRUSDT"}


def compliance_status(symbol: str) -> str:
    if symbol in HALAL:
        return "Halal"
    elif symbol in DOUBTFUL:
        return "Doubtful"
    elif symbol in HARAM:
        return "Haram"
    return "Unknown"


def build_trade_message(data: dict) -> dict:
    
    return {
        "symbol": data["s"],
        "price": float(data["p"]),
        "quantity": float(data["q"]),
        "trade_time": int(data["T"]),
        "is_buyer_mm": data["m"],
        "compliance_status": compliance_status(data["s"]),
    }