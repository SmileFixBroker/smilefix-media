import json, importlib.util, datetime as dt
spec = importlib.util.spec_from_file_location("c", "tools/w51_content.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
RAW = "https://raw.githubusercontent.com/SmileFixBroker/smilefix-media/main/"
def utc(d, hm): return (dt.datetime.fromisoformat(f"{d}T{hm}:00") - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
END = "🔎 Prima di comprare, controlla · smilefixbroker.com"
idx = {t[0]: i for i, t in enumerate(C.T) if t}
PLAN = {"2026-12-14": ["v1", "v2", "v3"], "2026-12-15": ["v4", "v5", None], "2026-12-16": ["v6", "v7", "v8"],
        "2026-12-17": ["v9", "v10", "v11"], "2026-12-18": ["v12", "v13", None]}
TIMES = ["10:00", "12:30", "17:00"]
R = []
for d, vids in PLAN.items():
    for vid, hm in zip(vids, TIMES):
        if not vid: continue
        i = idx[vid]; t = C.T[i]
        R.append({"key": f"ig-{d}T{hm[:2]}", "data": {"data": utc(d, hm), "canale": "ig", "tipo": "reel", "video": RAW + f"w51v/{vid}.mp4", "titolo": t[10],
                  "immagine": RAW + f"w51/fb_{i+1:02d}.jpg", "testo": t[7].replace("\n\n#", f"\n\n{END} · link in bio\n\n#", 1) + " #smilefixbroker", "inviato": False, "pin_inviato": True}})
        R.append({"key": f"fb-{d}T{hm[:2]}", "data": {"data": utc(d, hm), "canale": "fb", "immagine": RAW + f"w51/fb_{i+1:02d}.jpg", "testo": t[8] + f"\n\n{END}", "inviato": False, "pin_inviato": True}})
json.dump(R, open("w51/records.json", "w"), ensure_ascii=False, indent=1)
print(len(R))
