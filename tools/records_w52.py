import json, importlib.util, datetime as dt
spec = importlib.util.spec_from_file_location("c", "tools/w52_content.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
RAW = "https://raw.githubusercontent.com/SmileFixBroker/smilefix-media/main/"
def utc(d, hm): return (dt.datetime.fromisoformat(f"{d}T{hm}:00") - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
END = "🔎 Prima di comprare, controlla · smilefixbroker.com"
GT = "#GarageDeiSorrisi #gagdagarage #cartoni #auto #autousata #richiami #natale #fumetti"
idx = {t[0]: i for i, t in enumerate(C.T) if t}
PLAN = {"2026-12-21": ["v1", "v2", "v3"], "2026-12-22": ["cartoon", "v4", "v5"], "2026-12-23": ["v6", "v7", "v8"],
        "2026-12-24": ["v9", "v10", "v11"], "2026-12-25": ["v12", "v13", "v14"]}
TIMES = ["10:00", "12:30", "17:00"]
R = []
def add(key, **d): d.setdefault("inviato", False); d.setdefault("pin_inviato", True); R.append({"key": key, "data": d})
CART_IG = ("😄 Il Garage dei Sorrisi · Episodio 3: Il regalo perfetto?\n\nSpecchietta si sente il regalo di Natale ideale… ma Cofanone ha una domanda scomoda 🎁\n\n"
           "💡 Prima di comprare un usato, controlla i richiami con il numero di telaio.\n\nOgni martedì una nuova Gag da garage 💥\n\n" + GT)
for d, vids in PLAN.items():
    for vid, hm in zip(vids, TIMES):
        k = f"{d}T{hm[:2]}"
        if vid == "cartoon":
            v = RAW + "w52v/garage_ep03_3d.mp4"
            add(f"ig-{k}", data=utc(d, hm), canale="ig", tipo="reel", video=v, titolo="Il Garage dei Sorrisi · Ep. 3", immagine=RAW + "w52/pin_fumetto_w52_1.jpg", testo=CART_IG)
            add(f"fb-{k}", data=utc(d, hm), canale="fb", tipo="reel", video=v, titolo="Il Garage dei Sorrisi · Ep. 3", immagine=RAW + "w52/pin_fumetto_w52_1.jpg", testo=CART_IG.replace(" #fumetti", ""))
            continue
        i = idx[vid]; t = C.T[i]
        cap = t[7].replace("\n\n#", f"\n\n{END} · link in bio\n\n#", 1) + " #smilefixbroker"
        if vid in C.REEL:
            add(f"ig-{k}", data=utc(d, hm), canale="ig", tipo="reel", video=RAW + f"w52v/{vid}.mp4", titolo=t[10], immagine=RAW + f"w52/fb_{i+1:02d}.jpg", testo=cap)
        else:
            n = len([1 for _ in range(1)])
            imgs = sorted(p.name for p in __import__('pathlib').Path('w52').glob(f'car_{vid}_*.jpg'))
            ex = {f"img{j}": RAW + f"w52/{name}" for j, name in enumerate(imgs[1:], 2)}
            add(f"ig-{k}", data=utc(d, hm), canale="ig", tipo="carosello", immagine=RAW + f"w52/{imgs[0]}", testo=cap, **ex)
        add(f"fb-{k}", data=utc(d, hm), canale="fb", immagine=RAW + f"w52/fb_{i+1:02d}.jpg", testo=t[8] + f"\n\n{END}")
# sabato 26/12 12:30 futuro dell'auto (carosello) · domenica 27/12 17:00 "Dimmi cosa cerchi"
d = "2026-12-26"
add(f"ig-{d}T12", data=utc(d, "12:30"), canale="ig", tipo="carosello", immagine=RAW + "w52/futuro_ig_1.jpg", testo=C.FUT_IG_CAPTION + "\n\n#futuroauto #autoelettrica #batteria #soh #autousata #ev #mobilità #smilefixbroker",
    **{f"img{k}": RAW + f"w52/futuro_ig_{k}.jpg" for k in range(2, 6)})
add(f"fb-{d}T12", data=utc(d, "12:30"), canale="fb", immagine=RAW + "w52/futuro_ig_1.jpg", testo=C.FUT_IG_CAPTION)
d = "2026-12-27"
add(f"ig-{d}T17", data=utc(d, "17:00"), canale="ig", tipo="carosello", immagine=RAW + "w52/dom_cerco.jpg", img2=RAW + "w52/fb_02.jpg",
    testo=C.DOM_IG + f"\n\n{END} · link in bio\n\n#brokerauto #autousata #cercoauto #asteauto #bergamo #garanzia #smilefixbroker")
add(f"fb-{d}T17", data=utc(d, "17:00"), canale="fb", immagine=RAW + "w52/dom_cerco.jpg", testo=C.DOM_IG + f"\n\n{END}")
# Bluesky 17:55 lun/mer/ven · Telegram 17:55
for d, fid, t in C.BS:
    add(f"bluesky-{d}T18", data=utc(d, "17:55"), canale="bluesky", testo=t, immagine=RAW + (f"w52/futuro_rich.jpg" if fid == "f4" and d == "2026-12-21" else f"w52/futuro_{fid}.jpg"))
for i, (d, *_rest) in enumerate(C.TG):
    add(f"telegram-{d}T18", data=utc(d, "17:55"), canale="telegram", testo=C.TG_TXT[d], immagine=RAW + f"w52/tg_{i+1:02d}.jpg")
json.dump(R, open("w52/records.json", "w"), ensure_ascii=False, indent=1)
print(len(R), "record;", sum(1 for x in R if x['data']['canale'] in ('ig', 'fb')), "IG/FB")
