import json
import websocket

BINANCE_WS = "wss://stream.binance.com:9443/ws"

def start_stream(symbols, on_message_callback):
    streams = "/".join([f"{s.lower()}@trade" for s in symbols])
    url = f"{BINANCE_WS}/{streams}"

    def on_message(ws, message):
        data = json.loads(message)
        on_message_callback(data)

    def on_error(ws, error):
        print("❌ WebSocket error:", error)

    def on_close(ws, close_status_code, close_msg):
        print("🔴 WebSocket closed")

    def on_open(ws):
        print("✅ Connected to Binance stream")

    ws = websocket.WebSocketApp(
        url,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close,
        on_open=on_open,
    )

    ws.run_forever()