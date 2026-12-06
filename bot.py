import os
import urllib.request
import urllib.parse
import json

token = os.environ["BOT_TOKEN"].strip()
chat_id = os.environ["CHAT_ID"].strip()

h = "https" + "://"
addr = "EQC47093oX5Xhb0xuk2lCr2RhS8rj-vul61u4W2UH5ORmG_O"
url = h + "api.dexscreener" + ".com/latest/dex/tokens/" + addr

res = urllib.request.urlopen(url)
data = json.loads(res.read().decode())
price = float(data["pairs"][0]["priceUsd"])

text = f"Цена GRAM: ${price:.5f}"
tg_url = h + "api.telegram" + ".org/bot" + token + "/sendMessage"
params = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode()

urllib.request.urlopen(tg_url, data=params)
print("Успешно отправлено:", text)
