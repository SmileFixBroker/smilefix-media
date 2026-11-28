import base64, json, sys
from playwright.sync_api import sync_playwright
logo='data:image/png;base64,'+base64.b64encode(open('/tmp/site/img/logo-smilefix.png','rb').read()).decode()
N='#10283C';A='#FFB000';G='#2BB673'
def html(c):
    rows=''.join(f'<div class="row"><span>{k}</span><b>{v}</b></div>' for k,v in c['righe'])
    notes=''.join(f'<li>{x}</li>' for x in c['note'])
    return f'''<html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{N};font-family:Inter,sans-serif;color:#fff;position:relative;overflow:hidden}}
.logo{{position:absolute;left:56px;top:50px;background:#FFF4D6;border-radius:18px;padding:8px 14px}}.logo img{{width:130px;display:block}}
.chip{{position:absolute;right:56px;top:66px;background:{G};font-weight:800;font-size:26px;padding:10px 22px;border-radius:40px}}
.k{{position:absolute;left:58px;top:190px;color:{A};font-weight:800;font-size:28px;letter-spacing:3px}}
h1{{position:absolute;left:56px;right:56px;top:232px;font-size:76px;font-weight:900;letter-spacing:-2px;line-height:1.02}}
.sub{{position:absolute;left:58px;top:{c.get('subtop',400)}px;font-size:32px;color:#cfdbe6}}
.card{{position:absolute;left:56px;right:56px;top:{c.get('cardtop',470)}px;background:#fff;color:{N};border-radius:28px;padding:36px 42px}}
.row{{display:flex;justify-content:space-between;font-size:36px;padding:16px 0;border-bottom:2px solid #E3E9EF}}.row b{{font-weight:900}}
.tot{{display:flex;justify-content:space-between;align-items:baseline;margin-top:18px;gap:20px}}.tot span{{font-size:30px;font-weight:800;line-height:1.2}}.tot b{{font-size:84px;font-weight:900;white-space:nowrap}}
.save{{background:{G};color:#fff;border-radius:14px;padding:10px 18px;font-size:34px;font-weight:800;display:inline-block;margin-top:16px}}
ul{{position:absolute;left:62px;right:56px;top:{c.get('notetop',1000)}px;list-style:none}}li{{font-size:31px;color:#dfe7ee;margin-bottom:8px;padding-left:30px;position:relative}}li:before{{content:'•';color:{A};position:absolute;left:4px;font-weight:900}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:90px;background:{A};color:{N};font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}}
</style></head><body><div class="logo"><img src="{logo}"></div><div class="chip">🔨 ESEMPIO DI CALCOLO</div>
<div class="k">{c['cat']}</div><h1>{c['titolo']}</h1><div class="sub">{c['sub']}</div>
<div class="card">{rows}<div class="tot"><span>Chiavi in mano,<br>tutto incluso*</span><b>{c['chiavi']}</b></div><div class="save">✅ {c['save']}</div></div>
<ul>{notes}</ul><div class="bar">🔎 smilefixbroker.com · *stima con il metodo SmileFix</div></body></html>'''
cards=json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
    for name,c in cards.items():
        pg.set_content(html(c),wait_until='networkidle');pg.screenshot(path=f'w49/extra/{name}.jpg',type='jpeg',quality=92);print(name)
    b.close()
