import requests
import time
import os

TOKEN = os.getenv("8682643025:AAHxAqVdAtqUSUEjJ_IXl2mE6Pgs_5iM6V8")
CHAT_ID = os.getenv("-1003716042132")
API_KEY = os.getenv("8ea5fc4188124e04b21a9c9d2e0d9280")

in_trade = False
prices = []

def get_price():
    try:
        url = "https://api.twelvedata.com/price"
        params = {
            "symbol": "XAU/USD",
            "apikey": API_KEY
        }

        r = requests.get(url, params=params, timeout=10).json()

        if "price" in r:
            return float(r["price"])
        return None

    except:
        return None


def get_trend(price):
    prices.append(price)
    if len(prices) > 12:
        prices.pop(0)

    if len(prices) < 12:
        return "NO_TRADE"

    if prices[-1] > prices[0]:
        return "BULLISH"
    elif prices[-1] < prices[0]:
        return "BEARISH"
    else:
        return "RANGE"


def generate_signal(price):
    trend = get_trend(price)

    if trend == "NO_TRADE" or trend == "RANGE":
        return None

    if trend == "BULLISH":
        sl = price - 8
        tp1 = price + 8
        tp2 = price + 16
        direction = "BUY"
    else:
        sl = price + 8
        tp1 = price - 8
        tp2 = price - 16
        direction = "SELL"

    return f"""🔥 XAUUSD {direction}

Entry: {round(price,2)}
SL: {round(sl,2)}
TP1: {round(tp1,2)}
TP2: {round(tp2,2)}"""


def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": text
    })


while True:
    price = get_price()

    if price:
        signal = generate_signal(price)

        if signal and not in_trade:
            send_message(signal)
            in_trade = True

    time.sleep(300)
    in_trade = False
