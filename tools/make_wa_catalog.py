"""Schede catalogo WhatsApp Business 1080x1080 (stile pop SmileFix)."""
import asyncio, base64, pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path(__file__).resolve().parent.parent / 'whatsapp-catalogo'
OUT.mkdir(exist_ok=True)
NAVY, AMB = '#14213D', '#FFB703'
LOGO = 'data:image/png;base64,' + base64.b64encode(open('/tmp/site/img/logo-smilefix.png', 'rb').read()).decode()

ITEMS = [
    ('01_ricerca-auto', 'SERVIZIO', 'Ti trovo<br>l’auto <em>giusta</em>', '🚗', '#2A9D8F',
     ['Nuova, usata o km 0', 'Controllo storia e condizioni', 'Ti seguo fino alla consegna']),
    ('02_aste', 'ASTE', 'Auto e moto<br><em>dalle aste</em>', '🔨', '#E76F51',
     ['Controllo il lotto', 'Tutti i costi oltre al prezzo', 'Seguo la partecipazione']),
    ('03_furgoni', 'LAVORO', 'Furgoni e<br><em>veicoli commerciali</em>', '🚐', '#457B9D',
     ['Per artigiani e aziende', 'Km, revisioni, frizione', 'Distribuzione e ruggine']),
    ('04_moto', 'DUE RUOTE', 'La moto<br><em>che cerchi</em>', '🏍️', '#9B5DE5',
     ['Nuove e usate', 'Manutenzione e km verificati', 'Passaggio di proprietà']),
    ('05_guide', 'GRATIS', 'Guide per comprare<br><em>senza sorprese</em>', '📘', '#F4A261',
     ['Controlli prima dell’acquisto', 'Documenti e passaggio', 'Come funzionano le aste']),
]

def html(kick, title, icon, accent, pts):
    rows = ''.join(f'<div class="pt"><span style="background:{accent}">{i+1}</span>{p}</div>' for i, p in enumerate(pts))
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1080px;overflow:hidden;font-family:'Inter',sans-serif;color:{NAVY};background:#FFF6DC;position:relative}}
.kick{{display:inline-block;background:{AMB};border:4px solid {NAVY};border-radius:12px;padding:6px 18px;font-weight:900;letter-spacing:2px;font-size:30px;box-shadow:5px 5px 0 {NAVY}}}
h1{{font-weight:900;letter-spacing:-2px;line-height:1.02;font-size:92px}}
em{{font-style:normal;background:{AMB};padding:0 12px;border-radius:10px}}
.icon{{position:absolute;right:64px;top:52px;width:200px;height:200px;border-radius:40px;background:{accent};border:5px solid {NAVY};box-shadow:8px 8px 0 {NAVY};display:flex;align-items:center;justify-content:center;font-size:120px}}
.card{{position:absolute;left:64px;right:64px;top:560px;background:#fff;border:5px solid {NAVY};border-radius:24px;box-shadow:10px 10px 0 {NAVY};padding:34px 40px}}
.pt{{display:flex;gap:22px;align-items:center;font-size:42px;font-weight:800;margin:10px 0}}
.pt span{{flex:none;width:58px;height:58px;border-radius:14px;color:#fff;display:flex;align-items:center;justify-content:center;border:3px solid {NAVY}}}
.foot{{position:absolute;left:64px;right:64px;bottom:40px;display:flex;justify-content:space-between;align-items:center}}
.url{{background:{NAVY};color:#fff;border-radius:30px;padding:10px 24px;font-weight:800;font-size:30px}}
</style></head><body>
<div style="position:absolute;left:64px;top:70px"><span class="kick">{kick}</span></div>
<div class="icon">{icon}</div>
<h1 style="position:absolute;left:64px;right:64px;top:290px">{title}</h1>
<div class="card">{rows}</div>
<div class="foot"><img src="{LOGO}" style="height:78px"><span class="url">smilefixbroker.com</span></div>
</body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1080})
        for name, kick, title, icon, acc, pts in ITEMS:
            await pg.set_content(html(kick, title, icon, acc, pts))
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / f'{name}.jpg'), type='jpeg', quality=90)
            print(name)
        await b.close()

asyncio.run(main())
