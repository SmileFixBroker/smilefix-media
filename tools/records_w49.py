import json, importlib.util, datetime as dt, sys
WK='w49'
spec=importlib.util.spec_from_file_location("c",f"tools/{WK}_content.py");C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
RAW=f"https://raw.githubusercontent.com/SmileFixBroker/smilefix-media/main/{WK}/"
def utc(d,hm): t=dt.datetime.fromisoformat(f"{d}T{hm}:00")-dt.timedelta(hours=1); return t.strftime("%Y-%m-%dT%H:%M:%S.000Z")
R=[]
END="🔎 Prima di comprare, controlla · smilefixbroker.com"
for i,it in enumerate(C.IG):
    d=C.DAYS[i//5]; hm=C.IG_TIMES[i%5]; r=it[0]; src=it[5]
    fonte=f"\n\n📊 {src}" if r=="D" else ""
    R.append({"key":f"ig-{d}T{hm[:2]}","data":{"data":utc(d,hm),"canale":"ig","testo":f"{it[6]}{fonte}\n\n{END} · link in bio\n\n{it[7]} {C.IG_BASE}","immagine":RAW+f"ig_{i+1:02d}.jpg","inviato":False,"pin_inviato":True}})
for i,it in enumerate(C.FB):
    d=C.DAYS[i//5]; hm=C.IG_TIMES[i%5]; r=it[0]; src=it[5]
    fonte=f"\n\n📊 {src}" if r=="D" else ""
    R.append({"key":f"fb-{d}T{hm[:2]}","data":{"data":utc(d,hm),"canale":"fb","testo":f"{it[6]}{fonte}\n\n{END}","immagine":RAW+f"fb_{i+1:02d}.jpg","inviato":False,"pin_inviato":True}})
for i,(d,r,title,rows,src) in enumerate(C.TG):
    t=f"<b>{title}</b>\n\n"+"\n".join("▪️ "+x for x in rows)+f"\n\n<i>{src}</i>\n🔎 smilefixbroker.com"
    R.append({"key":f"telegram-{d}T09","data":{"data":utc(d,"09:00"),"canale":"telegram","testo":t,"immagine":RAW+f"tg_{i+1:02d}.jpg","inviato":False,"pin_inviato":True}})
for i,it in enumerate(C.PIN):
    d,r,title,items,src,desc=it
    R.append({"key":f"pinterest-{d}T09","data":{"data":utc(d,"09:00"),"canale":"pinterest","titolo":title,"descrizione":desc,"testo":desc,"link":"https://smilefixbroker.com/guide/","immagine":RAW+f"pin_{i+1:02d}.jpg","inviato":False,"pin_inviato":False}})
for d,t in C.BS:
    R.append({"key":f"bluesky-{d}T18","data":{"data":utc(d,"18:00"),"canale":"bluesky","testo":t,"inviato":False,"pin_inviato":True}})
json.dump(R,open(f"{WK}/records.json","w"),ensure_ascii=False,indent=1)
json.dump(R,open("import/records.json","w"),ensure_ascii=False,indent=1)
print(len(R), max(len(x['data']['testo']) for x in R if x['data']['canale']=='bluesky'))
