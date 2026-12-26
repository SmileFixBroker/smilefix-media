import json, importlib.util, datetime as dt, pathlib
spec = importlib.util.spec_from_file_location("c", "/home/claude/smilefix-media/tools/w53_content.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
s2 = importlib.util.spec_from_file_location("r", "/home/claude/smilefix-media/tools/render_w53.py"); RR = importlib.util.module_from_spec(s2); s2.loader.exec_module(RR)
RAW = "https://raw.githubusercontent.com/SmileFixBroker/smilefix-media/main/"
def utc(d, hm): return (dt.datetime.fromisoformat(f"{d}T{hm}:00") - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
END = "🔎 Prima di comprare, controlla · smilefixbroker.com"
# finestre IG/FB w53 (diverse dalla w52 10:00/12:30/17:00) – stesse da impostare nello scenario 8159207
WIN = {"2026-12-28": ["09:20", "13:05", "18:10"], "2026-12-29": ["10:35", "12:50", "19:25"], "2026-12-30": ["09:45", "14:10", "17:40"],
       "2026-12-31": ["10:15", "12:05", "16:20"], "2027-01-01": ["11:40", "15:30", "18:55"], "2027-01-02": ["12:15"], "2027-01-03": ["17:35"]}
GT = "#GarageDeiSorrisi #gagdagarage #cartoni #animazione3d #auto #autousata #gomme #inverno"
CART_IG = ("😄 Il Garage dei Sorrisi · Episodio 4: Gomme quasi nuove?\n\nSpecchietta è fiera delle sue gomme invernali… ma chi sta ridendo dentro la ruota? 👻 Debutta «la Fregatura»!\n\n"
           "💡 Le ultime 4 cifre del codice DOT sono settimana e anno di produzione della gomma.\n\nE tu, hai mai letto il DOT delle tue gomme? 👇\n\n" + GT)
CART_FB = ("Nuovo episodio del Garage dei Sorrisi! 😄 Specchietta giura che le sue gomme sono quasi nuove, Cofanone le fa leggere il codice DOT e Sgommina scopre la verità… mentre il fantasmino «la Fregatura» scappa brontolando 👻\n\n"
           "Il trucco: le ultime quattro cifre dopo DOT sono settimana e anno di produzione.\n\n#GarageDeiSorrisi #cartoni")
R = []
def add(key, **d): d.setdefault("inviato", False); d.setdefault("pin_inviato", True); R.append({"key": key, "data": d})
for d, ks in C.PLAN.items():
    for k, hm in zip(ks, WIN[d]):
        key = f"{d}T{hm[:2]}"
        if k == "cartoon":
            add(f"ig-{key}", data=utc(d, hm), canale="ig", tipo="reel", video=RAW + "w53v/garage_ep04_ig.mp4", titolo="Il Garage dei Sorrisi · Ep. 4", immagine=RAW + "w53/pin_fumetto_w53_1.jpg", testo=CART_IG)
            add(f"fb-{key}", data=utc(d, hm), canale="fb", tipo="reel", video=RAW + "w53v/garage_ep04_fb.mp4", titolo="Il Garage dei Sorrisi · Ep. 4", immagine=RAW + "w53/pin_fumetto_w53_1.jpg", testo=CART_FB)
            continue
        if k == 'fm':
            add(f"ig-{key}", data=utc(d, hm), canale="ig", tipo="carosello", immagine=RAW + "w53/igfut_1.jpg", testo=C.TX['fm'][0], **{f"img{j}": RAW + f"w53/igfut_{j}.jpg" for j in range(2, 7)})
            add(f"fb-{key}", data=utc(d, hm), canale="fb", immagine=RAW + "w53/fbfut.jpg", testo=C.TX['fm'][1]); continue
        cap = C.TX[k][0]
        if '\n\n#' in cap: cap = cap.replace('\n\n#', f"\n\n{END} · link in bio\n\n#", 1)
        cap += " #smilefixbroker"
        if k in C.IG_REEL:
            add(f"ig-{key}", data=utc(d, hm), canale="ig", tipo="reel", video=RAW + f"w53v/i{k}.mp4", titolo=C.TX[k][2], immagine=RAW + f"w53/fb_{k}.jpg", testo=cap)
        else:
            imgs = sorted(p.name for p in pathlib.Path('/home/claude/smilefix-media/w53').glob(f'ig_{k}_*.jpg'))
            add(f"ig-{key}", data=utc(d, hm), canale="ig", tipo="carosello", immagine=RAW + f"w53/{imgs[0]}", testo=cap, **{f"img{j}": RAW + f"w53/{n}" for j, n in enumerate(imgs[1:], 2)})
        add(f"fb-{key}", data=utc(d, hm), canale="fb", immagine=RAW + f"w53/fb_{k}.jpg", testo=C.TX[k][1] + f"\n\n{END}")
# Bluesky solo ven 1/1 (27-31 dal Chrome) e Telegram, giro TG/BS 17:55
add("bluesky-2027-01-01T18", data=utc("2027-01-01", "17:55"), canale="bluesky", immagine=RAW + "w53/fbfut.jpg",
    testo="Moto e scooter: nei primi dieci mesi del 2026 le immatricolazioni hanno già superato l'intero 2025 (Confindustria ANCMA), ma i ricavi della filiera calano. Mercato che cresce nei numeri, soffre nei margini. https://www.motorbox.com/moto/magazine-moto/mercato-moto-scooter-italia-crescita-vendite-calo-guadagni-ancma")
for d, *_ in RR.TG:
    add(f"telegram-{d}T18", data=utc(d, "17:55"), canale="telegram", testo=RR.TG_TXT[d], immagine=RAW + f"w53/tg_{d}.jpg")
json.dump(R, open("/home/claude/smilefix-media/w53/records.json", "w"), ensure_ascii=False, indent=1)
print(len(R), "record;", sum(1 for x in R if x['data']['canale'] in ('ig', 'fb')), "IG/FB")
