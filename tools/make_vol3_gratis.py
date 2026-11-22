# Grafiche promo "Vol. 3 gratis su Kindle 24-28/11/2026". Uso: python3 make_vol3_gratis.py
import base64, pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/home/claude/smilefix-media/w48')
logo = 'data:image/png;base64,' + base64.b64encode(open('/tmp/site/img/logo-smilefix.png', 'rb').read()).decode()
NAVY, AMB, PINK, GREEN = '#10283C', '#FFB000', '#FF5C8A', '#00B894'

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{overflow:hidden;font-family:'Inter',sans-serif;color:{NAVY};background:#FFF6DC;
background-image:radial-gradient(#e9dcb8 1.6px,transparent 1.6px);background-size:26px 26px;position:relative}}
.logo{{position:absolute;background:#fff;border:4px solid {NAVY};border-radius:16px;padding:6px 10px;box-shadow:5px 5px 0 {NAVY}}}
.logo img{{display:block;height:56px}}
.kick{{display:inline-block;background:{AMB};border:4px solid {NAVY};border-radius:12px;padding:6px 16px;font-weight:900;letter-spacing:2px;text-transform:uppercase;box-shadow:5px 5px 0 {NAVY}}}
h1{{font-weight:900;letter-spacing:-2px;line-height:1.02}}
.card{{background:#fff;border:5px solid {NAVY};border-radius:24px;box-shadow:9px 9px 0 {NAVY}}}
.url{{background:{NAVY};color:#fff;border-radius:30px;padding:8px 20px;font-weight:800}}
em{{font-style:normal;background:{AMB};padding:0 10px;border-radius:8px}}"""

def page(w, h, body):
    return f'<html><head><style>body{{width:{w}px;height:{h}px}}{CSS}</style></head><body>{body}</body></html>'

def book(scale=1.0):
    s = scale
    return f'''<div style="width:{300*s}px;height:{420*s}px;background:{NAVY};border:5px solid {NAVY};border-radius:18px;box-shadow:12px 12px 0 {AMB};color:#fff;display:flex;flex-direction:column;justify-content:space-between;padding:{26*s}px">
<div style="font-weight:900;font-size:{22*s}px;letter-spacing:2px;color:{AMB}">GUIDE DA TASCA SMILEFIX</div>
<div><div style="font-weight:900;font-size:{40*s}px;color:{AMB}">VOL.</div><div style="font-weight:900;font-size:{150*s}px;line-height:.9;color:{AMB}">3</div></div>
<div style="font-weight:900;font-size:{38*s}px;line-height:1.05">Decidere<br>e firmare</div></div>'''

STEPS = ["Il semaforo per decidere", "La trattativa", "Il pagamento sicuro", "Il passaggio di proprietà"]
def steps(fs):
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;font-size:{fs}px;font-weight:800;margin-bottom:{fs*0.45:.0f}px"><span style="flex:none;width:{fs*1.25:.0f}px;height:{fs*1.25:.0f}px;border-radius:10px;background:{GREEN};color:#fff;display:flex;align-items:center;justify-content:center">{i+1}</span>{x}</div>' for i, x in enumerate(STEPS))

def ig(kick, title, badge):
    return page(1080, 1350, f'''<div class="logo" style="top:46px;right:56px"><img src="{logo}"></div>
<div style="position:absolute;left:64px;top:58px"><span class="kick" style="font-size:28px;background:{PINK};color:#fff">{kick}</span></div>
<h1 style="position:absolute;left:64px;right:64px;top:160px;font-size:92px">{title}</h1>
<div style="position:absolute;left:80px;top:470px">{book(1.0)}</div>
<div class="card" style="position:absolute;left:470px;right:64px;top:470px;padding:34px 30px">{steps(34)}</div>
<div class="card" style="position:absolute;left:64px;right:64px;top:990px;padding:26px 34px;background:{AMB};font-size:46px;font-weight:900;text-align:center">{badge}</div>
<div style="position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:26px"><span>📚 Kindle · Amazon.it</span><span class="url">link in bio</span></div>''')

def fb():
    return f'''<html><head><style>*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;background:#F4EFE3;color:#1b1b1b;font-family:'DejaVu Serif',serif;position:relative}}</style></head><body>
<div style="position:absolute;left:70px;right:70px;top:56px;border-bottom:4px double #1b1b1b;padding-bottom:14px;display:flex;justify-content:space-between;align-items:center"><b style="font-size:48px">La Gazzetta del Motore</b><img src="{logo}" style="height:58px"></div>
<div style="position:absolute;left:70px;right:70px;top:146px;display:flex;justify-content:space-between;font-family:Inter;font-weight:700;font-size:20px;letter-spacing:2px;border-bottom:2px solid #1b1b1b;padding-bottom:10px"><span>EDIZIONE SMILEFIX BROKER</span><span style="color:#b03a2e">LIBRI</span><span>NOVEMBRE 2026</span></div>
<h1 style="position:absolute;left:70px;right:70px;top:220px;font-size:74px;line-height:1.06">Comprare un'auto usata senza sorprese: il Vol. 3 è gratis su Kindle fino al 28 novembre</h1>
<div style="position:absolute;left:70px;top:620px;font-family:Inter">{book(1.05).replace(AMB+';color:#fff', AMB+';color:#fff')}</div>
<div style="position:absolute;left:470px;right:70px;top:620px;font-family:Inter;background:#fff;border:2px solid #1b1b1b;border-radius:6px;padding:30px">
<div style="font-size:26px;font-weight:800;color:#b03a2e;letter-spacing:2px;margin-bottom:18px">DENTRO IL LIBRO</div>{steps(32).replace(GREEN, '#b03a2e')}</div>
<div style="position:absolute;left:70px;right:70px;bottom:46px;border-top:2px solid #1b1b1b;padding-top:14px;display:flex;justify-content:space-between;font-family:Inter;font-weight:700;font-size:22px"><span>Guide da tasca SmileFix · Amazon.it</span><span>smilefixbroker.com</span></div>
</body></html>'''

def story():
    return page(1080, 1920, f'''<div class="logo" style="top:120px;left:70px"><img src="{logo}"></div>
<div style="position:absolute;left:70px;top:320px"><span class="kick" style="font-size:44px;background:{PINK};color:#fff">Solo 24–28 novembre</span></div>
<h1 style="position:absolute;left:70px;right:70px;top:440px;font-size:124px">Il Vol. 3 è <em>gratis</em> su Kindle</h1>
<div style="position:absolute;left:70px;top:860px">{book(1.15)}</div>
<div class="card" style="position:absolute;left:500px;right:70px;top:860px;padding:34px 30px">{steps(36)}</div>
<div class="card" style="position:absolute;left:70px;right:70px;top:1440px;padding:34px 40px;font-size:50px;font-weight:900;text-align:center">Cerca «Decidere e firmare SmileFix» su Amazon</div>
<div style="position:absolute;left:70px;right:70px;bottom:200px;display:flex;justify-content:flex-end"><span class="url" style="font-size:38px">smilefixbroker.com</span></div>''')

pages = {
    OUT / 'ig_vol3_gratis.jpg': ig('Gratis fino al 28/11', 'Il Vol. 3 oggi<br>è <em>gratis</em> su Kindle', '📘 0 € su Kindle dal 24 al 28 novembre'),
    OUT / 'ig_vol3_ultimi.jpg': ig('Ultimi giorni', 'Vol. 3 gratis:<br>ancora fino a <em>sabato</em>', '⏳ Gratis su Kindle fino al 28 novembre'),
    OUT / 'fb_vol3_gratis.jpg': fb(),
    OUT / 'story_vol3_gratis.jpg': story(),
}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for path, h in pages.items():
        w, hh = (1080, 1920) if 'story' in path.name else (1080, 1350)
        pg.set_viewport_size({'width': w, 'height': hh}); pg.set_content(h); pg.wait_for_timeout(150)
        pg.screenshot(path=str(path), type='jpeg', quality=88)
    b.close()
print('ok', len(pages))
