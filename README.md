import urllib.request
import json
import os
import time

TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def get_price():
    urls = [
        ("https://coingecko.com", lambda d: d["gram"]["usd"]),
        ("https://coinpaprika.com", lambda d: d["quotes"]["USD"]["price"])
    ]
    
    for url, parser in urls:
        for _ in range(2):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as response:
                    data = json.loads(response.read().decode())
                    price = float(parser(data))
                    if price > 0:
                        return price
            except Exception:
                time.sleep(2)
    return None

def send_telegram(text):
    tg_url = f"https://telegram.org{TOKEN}/sendMessage"
    payload = json.dumps({
        "chat_id": CHAT_ID,
        "text": text,
        "disable_notification": True
    }).encode('utf-8')
    
    for _ in range(3):
        try:
            tg_req = urllib.request.Request(tg_url, data=payload, headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(tg_req, timeout=10) as response:
                if response.status == 200:
                    return True
        except Exception:
            time.sleep(2)
    return False

if __name__ == "__main__":
    if not TOKEN or not CHAT_ID:
        exit(0)
        
    price = get_price()
    if price is not None:
        formatted_price = f"{price:.4f}".rstrip('0').rstrip('.') if price < 1 else f"{price:.2f}"
        send_telegram(f"{formatted_price}$")
