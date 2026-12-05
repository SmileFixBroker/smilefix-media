import json, importlib.util, datetime as dt
WK = 'w50'
spec = importlib.util.spec_from_file_location("c", f"tools/{WK}_content.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
RAW = f"https://raw.githubusercontent.com/SmileFixBroker/smilefix-media/main/"
def utc(d, hm): t = dt.datetime.fromisoformat(f"{d}T{hm}:00") - dt.timedelta(hours=1); return t.strftime("%Y-%m-%dT%H:%M:%S.000Z")
END = "🔎 Prima di comprare, controlla · smilefixbroker.com"
GT = "#GarageDeiSorrisi #gagdagarage #fumetti #auto #autousata #cartoni"
R = []
def add(key, d, hm, canale, testo, **kw):
    rec = {"data": utc(d, hm), "canale": canale, "testo": testo, "inviato": False, "pin_inviato": True}; rec.update(kw)
    R.append({"key": key, "data": rec})
vids = {v[0]: v for v in C.V}
# giorno -> (post T1 idx, reel T1, post T2 idx, reel T2)
PLAN = {"2026-12-07": (0, "v1", 1, "v2"), "2026-12-08": ("fum", "cartoon", 3, "v3"), "2026-12-09": (4, "v4", 5, "v5"),
        "2026-12-10": (6, "v6", 7, "v7"), "2026-12-11": (8, "v8", None, "cartoon")}
def reel_text(vid, ig=True):
    if vid == "cartoon":
        return ("😄 Il Garage dei Sorrisi · Episodio 1: Km scalati?\n\nSpecchietta giura di avere 40.000 km… ma Cofanone ha buona memoria 😏\n\nOgni martedì una nuova Gag da garage 💥\n\n" + GT)
    v = vids[vid]; r = v[1]
    t = f"{v[3]}\n\n{v[4]}"
    if r == "A" or vid == "v2":
        if C.OFFER not in t: t += "\n\n" + C.OFFER
    return t + f"\n\n{END}" + (" · link in bio" if ig else "") + "\n\n#auto #autousata #smilefixbroker"
def vurl(vid): return RAW + ("w50v/garage_ep01_3d.mp4" if vid == "cartoon" else f"w50v/{vid}.mp4")
for d, (p1, r1, p2, r2) in PLAN.items():
    for slot, hm in ((p1, "10:00"), (p2, "18:00")):
        if slot is None: continue
        if slot == "fum":
            cap = "😄 Il Garage dei Sorrisi · Episodio 1\nKm scalati? Ti scopriamo in 2 minuti\n\nScorri 👉 la battuta è alla fine.\n\n💡 Con la sola targa, sul Portale dell'Automobilista vedi i km registrati a ogni revisione.\n\n" + GT
            add(f"ig-{d}T10", d, "10:00", "ig", cap, tipo="carosello", immagine=RAW + "w50/ig_fumetto_01_1.jpg",
                **{f"img{k}": RAW + f"w50/ig_fumetto_01_{k}.jpg" for k in range(2, 6)})
            add(f"fb-{d}T10", d, "10:00", "fb", cap.replace("Scorri 👉 la battuta è alla fine.\n\n", ""), immagine=RAW + "w50/pin_fumetto_01.jpg")
            continue
        it = C.IG[slot]; fb = C.FB[slot]; r = it[0]
        fonte = f"\n\n📊 {it[5]}" if r == "D" else ""
        add(f"ig-{d}T{hm[:2]}", d, hm, "ig", f"{it[6]}{fonte}\n\n{END} · link in bio\n\n{it[7]} #smilefixbroker", immagine=RAW + f"w50/ig_{slot+1:02d}.jpg")
        add(f"fb-{d}T{hm[:2]}", d, hm, "fb", f"{fb[6]}{fonte}\n\n{END}", immagine=RAW + f"w50/fb_{slot+1:02d}.jpg")
    for vid, hm in ((r1, "12:30"), (r2, "21:00")):
        title = "Il Garage dei Sorrisi · Ep. 1" if vid == "cartoon" else vids[vid][3]
        add(f"ig-{d}T{hm[:2]}", d, hm, "ig", reel_text(vid), tipo="reel", video=vurl(vid), titolo=title, immagine=RAW + "w50/ig_fumetto_01_1.jpg")
        add(f"fb-{d}T{hm[:2]}", d, hm, "fb", reel_text(vid, False), tipo="reel", video=vurl(vid), titolo=title, immagine=RAW + "w50/ig_fumetto_01_1.jpg")
# sabato 12/12 12:30: carosello futuro dell'auto
d = "2026-12-12"
add(f"ig-{d}T12", d, "12:30", "ig", C.FUT_IG_CAPTION + "\n\n#futuroauto #euro7 #autoelettriche #auto #smilefixbroker", tipo="carosello",
    immagine=RAW + "w50/futuro_ig_1.jpg", **{f"img{k}": RAW + f"w50/futuro_ig_{k}.jpg" for k in range(2, 6)})
add(f"fb-{d}T12", d, "12:30", "fb", C.FUT_IG_CAPTION, immagine=RAW + "w50/futuro_ig_1.jpg")
# Pinterest (fumetti) e Bluesky (futuro) alle 18:00 nello scenario 8037547
for i, (d, title, desc) in enumerate(C.PIN, 1):
    R.append({"key": f"pinterest-{d}T09", "data": {"data": utc(d, "09:00"), "canale": "pinterest", "titolo": title, "descrizione": desc, "testo": desc,
              "link": "https://smilefixbroker.com/guide/", "immagine": RAW + f"w50/pin_fumetto_{i:02d}.jpg", "inviato": False, "pin_inviato": False}})
for d, fid, t in C.BS:
    add(f"bluesky-{d}T18", d, "17:55", "bluesky", t, immagine=RAW + f"w50/futuro_{fid}.jpg")
for i, (d, r, title, rows, src) in enumerate(C.TG):
    t = f"<b>{title}</b>\n\n" + "\n".join("▪️ " + x for x in rows) + f"\n\n<i>{src}</i>\n🔎 smilefixbroker.com"
    add(f"telegram-{d}T18", d, "17:55", "telegram", t, immagine=RAW + f"w50/tg_{i+1:02d}.jpg")
json.dump(R, open(f"{WK}/records.json", "w"), ensure_ascii=False, indent=1)
print(len(R), "record;", sum(1 for x in R if x['data']['canale'] in ('ig', 'fb')), "IG/FB")
