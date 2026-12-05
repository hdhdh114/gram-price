import os
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]

def get_gram_price():
    url = "https://coingecko.com"
    response = requests.get(url, timeout=10).json()
    price = response["gram"]["usd"]
    return f"{price:.4f}$"

def send_to_telegram(text):
    url = f"https://telegram.org{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_ID,
        "text": text
    }
    requests.post(url, json=payload, timeout=10)

if __name__ == "__main__":
    price_text = get_gram_price()
    send_to_telegram(price_text)
