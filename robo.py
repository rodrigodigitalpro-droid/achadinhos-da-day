"""Robô do Telegram: posta os achadinhos do dia no canal.
Precisa de TELEGRAM_TOKEN e TELEGRAM_CANAL (ex.: @achadinhosdaday) no ambiente."""
import json, os, datetime, urllib.request, urllib.parse

d = json.load(open(os.path.join(os.path.dirname(__file__), "produtos.json"), encoding="utf-8"))
by = {p["id"]: p for p in d["produtos"]}
hoje = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).date()
ids = d["agenda"].get(hoje.isoformat())
if not ids:
    L = d["produtos"]; n = hoje.toordinal()
    ids = [L[n % len(L)]["id"], L[(n + 7) % len(L)]["id"]]
T, C = os.environ["TELEGRAM_TOKEN"], os.environ["TELEGRAM_CANAL"]
def api(metodo, dados):
    req = urllib.request.Request(f"https://api.telegram.org/bot{T}/{metodo}", data=urllib.parse.urlencode(dados).encode())
    return json.load(urllib.request.urlopen(req))
for i in ids:
    p = by[i]
    txt = f"✨ <b>{p['nome']}</b>\n\n{p['frase']}\n\n🛒 <a href=\"{p['link']}\">Ver na Shopee</a>\n<i>É link de afiliada: você não paga nada a mais.</i>"
    if p["foto"]:
        api("sendPhoto", {"chat_id": C, "photo": p["foto"], "caption": txt, "parse_mode": "HTML"})
    else:
        api("sendMessage", {"chat_id": C, "text": txt, "parse_mode": "HTML"})
print("postado:", ids)
