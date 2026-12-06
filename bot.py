import os
import urllib.request
import urllib.parse
import json

token = os.environ["BOT_TOKEN"].strip()
chat_id = os.environ["CHAT_ID"].strip()

h = "https" + "://"
addr = "EQC47093oX5Xhb0xuk2lCr2RhS8rj-vul61u4W2UH5ORmG_O"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

def get_price():
    # 1. TonAPI
    try:
        u1 = h + "tonapi" + ".io/v2/rates?tokens=" + addr + "&currencies=usd"
        r1 = urllib.request.urlopen(urllib.request.Request(u1, headers=headers), timeout=10)
        d1 = json.loads(r1.read().decode())
        return float(d1["rates"][addr]["prices"]["USD"])
    except Exception:
        pass

    # 2. GeckoTerminal
    try:
        u2 = h + "api.geckoterminal" + ".com/api/v2/simple/networks/ton/token_price/" + addr
        r2 = urllib.request.urlopen(urllib.request.Request(u2, headers=headers), timeout=10)
        d2 = json.loads(r2.read().decode())
        prices = d2["data"]["attributes"]["token_prices"]
        return float(list(prices.values())[0])
    except Exception:
        pass

    # 3. STON.fi
    u3 = h + "api.ston" + ".fi/v1/assets/" + addr
    r3 = urllib.request.urlopen(urllib.request.Request(u3, headers=headers), timeout=10)
    d3 = json.loads(r3.read().decode())
    return float(d3["asset"]["dex_usd_price"])

price = get_price()
text = f"Цена GRAM: ${price:.5f}"

tg_url = h + "api.telegram" + ".org/bot" + token + "/sendMessage"
params = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode()
urllib.request.urlopen(tg_url, data=params, timeout=10)
print("Успешно отправлено:", text)
