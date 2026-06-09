import requests

BOT_TOKEN = "PASTE_YOUR_BOT_TOKEN"
CHAT_ID = "PASTE_YOUR_CHAT_ID"

message = """
🚀 TEST SIGNAL

Coin: BTCUSDT
Direction: LONG

Entry: 100000
SL: 99000

TP1: 101000
TP2: 102000

Confidence: 75%
"""

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

requests.post(
    url,
    data={
        "chat_id": CHAT_ID,
        "text": message
    }
)

print("Signal Sent")
