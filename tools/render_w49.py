# Render w49+ (nuova linea PNL): immagini IG/FB/PIN/TG/storie + fotogrammi video. Uso: python3 render_w49.py w49
import base64, pathlib, re, sys, importlib.util
from playwright.sync_api import sync_playwright
WK = sys.argv[1]
spec = importlib.util.spec_from_file_location("c", f"/home/claude/smilefix-media/tools/{WK}_content.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
OUT = pathlib.Path(f'/home/claude/smilefix-media/{WK}'); OUT.mkdir(exist_ok=True)
FR = pathlib.Path(f'/home/claude/smilefix-media/{WK}v/frames'); FR.mkdir(parents=True, exist_ok=True)
b64 = lambda p, m='png': f'data:image/{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
LOGO = b64('/tmp/site/img/logo-smilefix.png')
COV = {i: b64(f'/home/claude/tiktokshop/v{i}.png') for i in (1, 2, 3, 4, 5)}
NAVY, NAVY2, AMB, CREAM, INK = '#10283C', '#0A1B2A', '#FFB000', '#F7F3EA', '#10283C'
OK, KO = '#2BB673', '#E5484D'
# colore della rubrica (sistema semaforo: rosso solo per difetti/attenzione, verde solo per "conviene")
RC = {'C': AMB, 'D': KO, 'L': AMB, 'A': OK}
RN = {'C': 'CONSIGLIO PRATICO', 'D': 'DIFETTO COMUNE', 'L': 'GUIDE DA TASCA', 'A': "DALL'ASTA"}

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{overflow:hidden;font-family:'Inter',sans-serif;position:relative}}
.dark{{background:radial-gradient(120% 80% at 80% 0%,#1d3d58 0%,{NAVY} 45%,{NAVY2} 100%);color:#fff}}
.light{{background:{CREAM};color:{INK}}}
.logo{{position:absolute;background:#fff;border-radius:18px;padding:8px 12px;box-shadow:0 10px 30px rgba(0,0,0,.25)}}
.logo img{{display:block}}
.chip{{display:inline-flex;align-items:center;gap:12px;font-weight:900;letter-spacing:3px;border-radius:999px;padding:10px 22px;color:{NAVY}}}
.chip i{{width:16px;height:16px;border-radius:50%;background:{NAVY};display:inline-block}}
h1{{font-weight:900;letter-spacing:-2px;line-height:1.02}}
h1 em,.em{{font-style:normal;color:{AMB}}}
.light h1 em{{color:{NAVY};background:linear-gradient(transparent 58%,{AMB} 58%)}}
.card{{border-radius:28px}}
.dark .card{{background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.14)}}
.light .card{{background:#fff;border:2px solid #e4dccb;box-shadow:0 14px 40px rgba(16,40,60,.08)}}
.bar{{position:absolute;left:0;right:0;bottom:0;background:{AMB};color:{NAVY};display:flex;justify-content:space-between;align-items:center;font-weight:900}}
.src{{position:absolute;font-weight:600;opacity:.75}}
.n{{flex:none;border-radius:14px;display:flex;align-items:center;justify-content:center;font-weight:900;color:{NAVY}}}
"""
def page(w, h, skin, body):
    return f'<html><head><style>{CSS}</style></head><body class="{skin}" style="width:{w}px;height:{h}px">{body}</body></html>'

def chip(r, s=1.0):
    return f'<span class="chip" style="background:{RC[r]};font-size:{26*s}px;{"color:#fff" if r in "DA" else ""}"><i style="{"background:#fff" if r in "DA" else ""}"></i>{RN[r]}</span>'

def items_html(items, r, s=1.0, upto=None):
    out = ''
    for i, x in enumerate(items):
        vis = 'opacity:1' if (upto is None or i < upto) else 'opacity:0'
        out += f'<div style="display:flex;gap:{22*s}px;align-items:center;font-size:{40*s}px;font-weight:800;margin-bottom:{22*s}px;line-height:1.15;{vis}"><span class="n" style="width:{58*s}px;height:{58*s}px;background:{RC[r]};font-size:{30*s}px;{"color:#fff" if r in "DA" else ""}">{i+1}</span><span>{x}</span></div>'
    return f'<div class="card" style="padding:{40*s}px {40*s}px {20*s}px">{out}</div>'

def defect_html(d, s=1.0, hide=False):
    models, prob, check = d
    return f'''<div class="card" style="padding:{36*s}px {40*s}px">
<div style="font-size:{28*s}px;font-weight:700;opacity:.8;letter-spacing:1px">{models}</div>
<div style="display:flex;gap:{20*s}px;align-items:flex-start;margin-top:{26*s}px"><span class="n" style="width:{60*s}px;height:{60*s}px;background:{KO};color:#fff;font-size:{36*s}px">!</span><div style="font-size:{42*s}px;font-weight:900;line-height:1.15">{prob}</div></div>
<div style="display:flex;gap:{20*s}px;align-items:flex-start;margin-top:{26*s}px;opacity:{0 if hide else 1}"><span class="n" style="width:{60*s}px;height:{60*s}px;background:{AMB};font-size:{34*s}px">✓</span><div style="font-size:{36*s}px;font-weight:700;line-height:1.2">{check}</div></div></div>'''

def covers_html(v, h):
    if v == 0:
        return f'<div style="position:relative;height:{h}px;width:{h*0.72+h*0.86*0.666+20:.0f}px">' + ''.join(
            f'<img src="{COV[i]}" style="position:absolute;height:{h*0.86:.0f}px;left:{(i-1)*h*0.36:.0f}px;top:{(3-i)*h*0.05:.0f}px;border-radius:10px;box-shadow:0 30px 60px rgba(0,0,0,.45);transform:rotate({(i-2)*5}deg)">' for i in (1, 2, 3)) + '</div>'
    return f'<img src="{COV[v]}" style="height:{h}px;border-radius:12px;box-shadow:0 34px 70px rgba(0,0,0,.5)">'

def book_html(data, s=1.0, skin='dark'):
    v, items = data
    li = ''.join(f'<div style="font-size:{36*s}px;font-weight:800;margin-bottom:{18*s}px;display:flex;gap:14px"><span style="color:{AMB if skin=="dark" else NAVY}">●</span>{x}</div>' for x in items)
    return f'<div style="display:flex;gap:{44*s}px;align-items:center"><div style="flex:none">{covers_html(v, int(420*s))}</div><div>{li}<div style="margin-top:{18*s}px;font-size:{28*s}px;font-weight:700;opacity:.75">Kindle · cartaceo · Kindle Unlimited</div></div></div>'

def lot_html(d, s=1.0):
    name, sub, price, mkt, close = d
    return f'''<div class="card" style="padding:{40*s}px {44*s}px">
<div style="font-size:{30*s}px;font-weight:700;opacity:.8">{sub}</div>
<div style="font-size:{30*s}px;font-weight:800;margin-top:{26*s}px">Te lo portiamo a casa con</div>
<div style="font-size:{min(150*s,170)}px;font-weight:900;letter-spacing:-5px;line-height:1;color:{OK};white-space:nowrap">{price}</div>
<div style="display:flex;gap:16px;align-items:center;margin-top:{20*s}px;font-size:{34*s}px;font-weight:800">Valore di mercato <span style="border:3px solid currentColor;border-radius:12px;padding:4px 16px">{mkt}</span></div>
<div style="margin-top:{26*s}px;display:inline-block;background:{AMB};color:{NAVY};border-radius:12px;padding:8px 18px;font-size:{30*s}px;font-weight:900">⏳ {close}</div></div>'''

def quiz_html(d, r, s=1.0):
    head, opts, ok = d
    o = ''.join(f'<div class="card" style="padding:{24*s}px {32*s}px;margin-bottom:{18*s}px;font-size:{40*s}px;font-weight:800;display:flex;gap:22px;{"background:"+OK+";color:#fff;border-color:"+OK if i==ok else ""}"><span style="opacity:.7">{"ABC"[i]}</span><span>{o_}</span></div>' for i, o_ in enumerate(opts))
    return f'<div style="font-size:{30*s}px;font-weight:700;opacity:.75;margin-bottom:{20*s}px">{head}</div>{o}'

def block(kind, data, r, s=1.0, skin='dark'):
    if kind == 'list': return items_html(data, r, s)
    if kind == 'defect': return defect_html(data, s)
    if kind == 'book': return book_html(data, s, skin)
    if kind == 'lot': return lot_html(data, s)
    if kind == 'quiz': return quiz_html(data, r, s)

def tg_html(it):
    d, r, title, rows, src = it
    rr = ''.join(f'<div style="display:flex;gap:26px;border-bottom:2px solid rgba(255,255,255,.12);padding:18px 0"><span style="color:{RC[r]};font-weight:900;font-size:34px">0{i+1}</span><span style="font-size:36px;font-weight:700">{x}</span></div>' for i, x in enumerate(rows))
    return page(1080, 1080, 'dark', f'''<div class="logo" style="top:46px;left:66px"><img src="{LOGO}" style="height:56px"></div>
<div style="position:absolute;right:66px;top:58px">{chip(r, .8)}</div>
<h1 style="position:absolute;left:66px;right:66px;top:170px;font-size:62px">{title}</h1>
<div style="position:absolute;left:66px;right:66px;top:330px">{rr}</div>
<div class="src" style="left:66px;bottom:100px;font-size:22px">{src}</div>
<div class="bar" style="height:70px;padding:0 66px;font-size:24px"><span>Bollettino SmileFix</span><span>🔎 {C.LINK}</span></div>''')

def story_html(it):
    d, r, kick, q, opts, foot = it
    o = ''.join(f'<div class="card" style="padding:36px 44px;margin-bottom:30px;font-size:56px;font-weight:900">{x}</div>' for x in opts)
    return page(1080, 1920, 'dark', f'''<div class="logo" style="top:130px;left:70px"><img src="{LOGO}" style="height:70px"></div>
<div style="position:absolute;left:70px;top:300px">{chip(r, 1.2)}</div>
<div style="position:absolute;left:72px;top:420px;font-size:44px;font-weight:900;color:{AMB};letter-spacing:2px;text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:70px;right:70px;top:500px;font-size:112px">{q}</h1>
<div style="position:absolute;left:70px;right:70px;top:960px">{o}</div>
<div style="position:absolute;left:72px;right:70px;bottom:300px;font-size:42px;font-weight:800;opacity:.85">{foot}</div>
<div class="bar" style="height:110px;padding:0 70px;font-size:38px;bottom:150px"><span>SmileFix</span><span>🔎 {C.LINK}</span></div>''')


PH = '/home/claude/smilefix-media/photos/'
_phc = {}
def photo(n):
    if n not in _phc: _phc[n] = b64(PH + n + '.jpg', 'jpeg')
    return _phc[n]
PH_IG = ['docs','enginebay','book_pocket_2','gavel_1.2','phone','turbo','scooter_1','frost','book_dash_1','dipstick','cafebook','steering','stethoscope','keys_3.5','book_dash_6',
         'keys_tag','gear','odometer','cafebook','gavel_5','battery','book_pocket_6','scooter_6','turbo','handshake']
PH_FB = ['enginebay','docs','gavel_1.2','book_pocket_2','turbo','scooter_1','book_dash_1','dipstick','frost','keys_tag','steering','stethoscope','cafebook','keys_3.5','phone',
         'cafebook','gavel_5','odometer','gear','book_dash_6','scooter_6','battery','turbo','book_pocket_6','keys_tag']
PH_PIN = ['docs','enginebay','steering','cafebook','handshake']
ILL = ('gavel','keys_3','scooter')

def ig_html(i, it):
    r, kind, kick, title, data, src = it[:6]; ph = PH_IG[i]
    note = '<div style="position:absolute;right:30px;top:560px;font-size:18px;font-weight:600;opacity:.7">Immagine illustrativa</div>' if ph.startswith(ILL) else ''
    sc = {'book': .8, 'lot': .9, 'quiz': .95}.get(kind, 1.0)
    return page(1080, 1350, 'dark', f'''<div style="position:absolute;left:0;right:0;top:0;height:640px;background:url({photo(ph)}) center 40%/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:645px;background:linear-gradient(rgba(10,27,42,.55),rgba(10,27,42,0) 30%,rgba(10,27,42,0) 45%,{NAVY2} 100%)"></div>{note}
<div class="logo" style="top:40px;left:52px"><img src="{LOGO}" style="height:56px"></div>
<div style="position:absolute;right:52px;top:52px">{chip(r, .9)}</div>
<div style="position:absolute;left:60px;right:60px;top:380px"><div style="font-size:28px;font-weight:800;color:{AMB};letter-spacing:2px;text-transform:uppercase;text-shadow:0 2px 10px #000">{kick}</div>
<h1 style="font-size:76px;margin-top:10px;text-shadow:0 4px 20px rgba(0,0,0,.6)">{title}</h1></div>
<div style="position:absolute;left:0;right:0;top:640px;bottom:0;background:{NAVY2}"></div>
<div style="position:absolute;left:60px;right:60px;top:{676 if kind!='book' else 690}px">{block(kind, data, r, sc)}</div>
<div class="src" style="left:60px;bottom:100px;font-size:22px">{src}</div>
<div class="bar" style="height:76px;padding:0 60px;font-size:26px"><span>📌 Salva il post</span><span>🔎 {C.LINK}</span></div>''')

def fb_html(i, it):
    r, kind, head, title, data, src = it[:6]; ph = PH_FB[i]
    note = '<div style="position:absolute;right:24px;top:470px;font-size:17px;font-weight:600;color:#fff;opacity:.8">Immagine illustrativa</div>' if ph.startswith(ILL) else ''
    sc = {'book': .72, 'lot': .8, 'quiz': .85}.get(kind, .9)
    return page(1080, 1350, 'light', f'''<div style="position:absolute;left:0;right:0;top:0;height:500px;background:url({photo(ph)}) center 45%/cover"></div>{note}
<div style="position:absolute;left:0;right:0;top:500px;height:12px;background:{RC[r]}"></div>
<div class="logo" style="top:36px;left:50px"><img src="{LOGO}" style="height:54px"></div>
<div style="position:absolute;right:50px;top:48px">{chip(r, .85)}</div>
<div style="position:absolute;left:62px;top:548px;font-size:24px;font-weight:800;letter-spacing:2px;text-transform:uppercase;opacity:.65">{head}</div>
<h1 style="position:absolute;left:60px;right:60px;top:588px;font-size:62px;line-height:1.06">{title}</h1>
<div style="position:absolute;left:60px;right:60px;top:{770 if kind!='book' else 760}px">{block(kind, data, r, sc, 'light')}</div>
<div class="src" style="left:62px;bottom:100px;font-size:22px">{src}</div>
<div class="bar" style="height:76px;padding:0 62px;font-size:24px"><span>SmileFix Broker · report settimanale</span><span>🔎 {C.LINK}</span></div>''')

def pin_html(i, it):
    d, r, title, items, src = it[:5]; ph = PH_PIN[i]
    return page(1000, 1500, 'dark', f'''<div style="position:absolute;left:0;right:0;top:0;height:620px;background:url({photo(ph)}) center 40%/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:625px;background:linear-gradient(rgba(10,27,42,.5),rgba(10,27,42,0) 30%,rgba(10,27,42,0) 40%,{NAVY2} 100%)"></div>
<div style="position:absolute;left:0;right:0;top:620px;bottom:0;background:{NAVY2}"></div>
<div class="logo" style="top:40px;left:50px"><img src="{LOGO}" style="height:54px"></div>
<div style="position:absolute;right:50px;top:52px">{chip(r, .8)}</div>
<div style="position:absolute;left:52px;right:52px;top:380px"><div style="font-size:24px;font-weight:900;letter-spacing:3px;color:{AMB}">GUIDA DA SALVARE</div><h1 style="font-size:62px;margin-top:10px;text-shadow:0 4px 20px rgba(0,0,0,.6)">{title}</h1></div>
<div style="position:absolute;left:52px;right:52px;top:700px">{items_html(items, r, .95)}</div>
<div class="src" style="left:54px;bottom:100px;font-size:22px">{src}</div>
<div class="bar" style="height:74px;padding:0 52px;font-size:25px"><span>📌 Salva la guida</span><span>🔎 {C.LINK}</span></div>''')

# ---------- fotogrammi video (1080x1920) ----------
LB = '<div style="position:absolute;left:0;right:0;top:0;height:150px;background:#000"></div><div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#000"></div>'
def vhead(r, idx, tot):
    dots = ''.join(f'<span style="width:{40 if i==idx else 14}px;height:14px;border-radius:8px;background:{AMB if i<=idx else "rgba(255,255,255,.3)"};display:inline-block"></span>' for i in range(tot))
    return f'<div class="logo" style="top:110px;left:70px"><img src="{LOGO}" style="height:64px"></div><div style="position:absolute;right:70px;top:128px">{chip(r, .9)}</div><div style="position:absolute;left:70px;top:236px;display:flex;gap:10px">{dots}</div>'

def cine_frame(img, kick, title, r):
    if img in ('v1', 'v2', 'v3', 'v4', 'all'):
        v = 0 if img == 'all' else int(img[1])
        visual = f'<div style="position:absolute;left:0;right:0;top:470px;display:flex;justify-content:center">{covers_html(v, 900) if v else covers_html(0, 760)}</div>'
        glow = f'radial-gradient(60% 40% at 50% 45%,rgba(255,176,0,.28),transparent 70%)'
    else:
        word = 'GLC' if img == 'glc' else 'AK 550'
        visual = f'<div style="position:absolute;left:-40px;right:-40px;top:560px;text-align:center;font-size:{330 if img=="glc" else 250}px;font-weight:900;letter-spacing:-10px;color:transparent;-webkit-text-stroke:3px rgba(255,176,0,.55)">{word}</div><div style="position:absolute;left:0;right:0;top:980px;height:6px;background:linear-gradient(90deg,transparent,{AMB},transparent);box-shadow:0 0 60px {AMB}"></div>'
        glow = f'radial-gradient(70% 30% at 50% 52%,rgba(255,176,0,.22),transparent 70%)'
    return page(1080, 1920, 'dark', f'''<div style="position:absolute;inset:0;background:{glow}"></div>{visual}
<div style="position:absolute;inset:0;background:linear-gradient(transparent 55%,rgba(5,12,20,.92) 78%)"></div>
<div style="position:absolute;left:80px;right:80px;bottom:330px"><div style="font-size:40px;font-weight:800;letter-spacing:6px;color:{AMB};text-transform:uppercase">{kick}</div><h1 style="font-size:116px;margin-top:16px">{title}</h1></div>
<div class="logo" style="top:190px;left:70px"><img src="{LOGO}" style="height:60px"></div>{LB}''')

CLIP = {'glc': ('gavel', 0.0), 'kym': ('scooter', 0.0), 'v1': ('book_pocket', 0.0), 'v2': ('book_dash', 0.0), 'v3': ('book_pocket', 3.5), 'all': ('book_dash', 3.0), 'v4': ('book_pocket', 1.5),
        'keys': ('keys', 0.5), 'scooter_end': ('scooter', 4.4)}
def clip_overlay(kick, title, illustr=False):
    note = '<div style="position:absolute;right:70px;bottom:170px;font-size:24px;font-weight:600;opacity:.7">Immagini illustrative</div>' if illustr else ''
    return f'''<html><head><style>{CSS}</style></head><body class="dark" style="width:1080px;height:1920px;background:transparent">
<div style="position:absolute;inset:0;background:linear-gradient(rgba(5,12,20,.35),transparent 25%,transparent 50%,rgba(5,12,20,.92) 80%)"></div>
<div class="logo" style="top:190px;left:70px"><img src="{LOGO}" style="height:60px"></div>
<div style="position:absolute;left:80px;right:80px;bottom:330px"><div style="font-size:40px;font-weight:800;letter-spacing:6px;color:{AMB};text-transform:uppercase;text-shadow:0 2px 12px #000">{kick}</div><h1 style="font-size:116px;margin-top:16px;text-shadow:0 4px 24px rgba(0,0,0,.6)">{title}</h1></div>{note}{LB}</body></html>'''

def scene_frames(sc, r, idx, tot):
    """Ritorna una lista di (html, secondi): le liste si rivelano un punto alla volta (chunking)."""
    k = sc[0]; H = vhead(r, idx, tot); F = []
    wrap = lambda body: page(1080, 1920, 'dark', H + body)
    if k == 'hook':
        F.append((wrap(f'<div style="position:absolute;left:70px;right:70px;top:640px"><div style="font-size:48px;font-weight:800;color:{AMB};letter-spacing:3px;text-transform:uppercase">{sc[1]}</div><h1 style="font-size:132px;margin-top:24px">{sc[2]}</h1></div>'), 2.4))
    elif k == 'list':
        n = len(sc[2])
        for u in range(1, n + 1):
            F.append((wrap(f'<h1 style="position:absolute;left:70px;right:70px;top:440px;font-size:96px">{sc[1]}</h1><div style="position:absolute;left:70px;right:70px;top:720px">{items_html(sc[2], r, 1.5, u)}</div>'), 0.95 if u < n else 2.2))
    elif k == 'defect':
        body = f'<div style="position:absolute;left:70px;right:70px;top:420px"><div style="font-size:44px;font-weight:800;color:{KO};letter-spacing:3px">⚠ SOTTO LA LENTE</div><h1 style="font-size:120px;margin-top:14px">{sc[1]}</h1></div>'
        F.append((wrap(body + f'<div style="position:absolute;left:70px;right:70px;top:820px">{defect_html((sc[2], sc[3], sc[4]), 1.45, True)}</div>'), 1.8))
        F.append((wrap(body + f'<div style="position:absolute;left:70px;right:70px;top:820px">{defect_html((sc[2], sc[3], sc[4]), 1.45)}</div>'), 2.4))
    elif k == 'book':
        v, t, items = sc[1], sc[2], sc[3]
        F.append((wrap(f'<h1 style="position:absolute;left:70px;right:70px;top:380px;font-size:100px">{t}</h1><div style="position:absolute;left:70px;right:70px;top:620px;display:flex;justify-content:center">{covers_html(v, 620 if v else 560)}</div><div style="position:absolute;left:70px;right:70px;top:1330px">{items_html(items, "L", 1.2)}</div>'), 3.4))
    elif k == 'lot':
        F.append((wrap(f'<h1 style="position:absolute;left:70px;right:70px;top:400px;font-size:104px">{sc[1]}</h1><div style="position:absolute;left:70px;right:70px;top:700px">{lot_html(sc[1:], 1.35)}</div><div style="position:absolute;left:70px;right:70px;bottom:300px;font-size:30px;font-weight:600;opacity:.75">Stima chiavi in mano se aggiudicato alla base d\'asta. L\'esito non è garantito.</div>'), 3.8))
    elif k == 'big':
        F.append((wrap(f'<div style="position:absolute;left:70px;right:70px;top:620px"><div style="font-size:52px;font-weight:800;color:{AMB};letter-spacing:2px">{sc[1]}</div><div style="font-size:{170 if len(sc[2])<10 else 128}px;font-weight:900;letter-spacing:-5px;margin-top:20px;line-height:1">{sc[2]}</div><div style="font-size:58px;font-weight:800;margin-top:30px;opacity:.9">{sc[3]}</div></div>'), 2.6))
    elif k == 'quiz':
        q, opts, ok = sc[1], sc[2], sc[3]
        base = f'<div style="position:absolute;left:70px;top:400px">{chip("C", 1.1).replace(RN["C"], "QUIZ")}</div><h1 style="position:absolute;left:70px;right:70px;top:520px;font-size:96px">{q}</h1>'
        F.append((wrap(base + f'<div style="position:absolute;left:70px;right:70px;top:1050px">{quiz_html(("", opts, -1), r, 1.45)}</div>'), 2.4))
        F.append((wrap(base + f'<div style="position:absolute;left:70px;right:70px;top:1050px">{quiz_html(("", opts, ok), r, 1.45)}</div>'), 1.8))
    elif k in ('cine', 'clip'):
        F.append((clip_overlay(sc[2], sc[3], sc[1] in ('glc', 'kym', 'keys', 'scooter_end')), 3.4))
    return F

def cta_frame():
    return page(1080, 1920, 'dark', f'''<div style="position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 40%,rgba(255,176,0,.22),transparent 70%)"></div>
<div style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center"><div class="logo" style="position:static;padding:18px 26px"><img src="{LOGO}" style="height:120px"></div></div>
<h1 style="position:absolute;left:80px;right:80px;top:640px;font-size:92px;text-align:center">Stai cercando un'auto,<br>una moto o <em>un furgone?</em></h1>
<div style="position:absolute;left:80px;right:80px;top:1060px;font-size:60px;font-weight:800;text-align:center;line-height:1.25">Scrivici: ti diciamo<br>se è un buon affare.</div>
<div class="bar" style="height:130px;padding:0 80px;font-size:52px;bottom:330px;justify-content:center;gap:24px"><span>🔎 {C.LINK}</span></div>''')

if __name__ == '__main__':
    pages = {}
    for i, it in enumerate(C.IG): pages[OUT / f'ig_{i+1:02d}.jpg'] = ig_html(i, it)
    for i, it in enumerate(C.FB): pages[OUT / f'fb_{i+1:02d}.jpg'] = fb_html(i, it)
    for i, it in enumerate(C.PIN): pages[OUT / f'pin_{i+1:02d}.jpg'] = pin_html(i, it)
    for i, it in enumerate(C.TG): pages[OUT / f'tg_{i+1:02d}.jpg'] = tg_html(it)
    for i, it in enumerate(C.ST): pages[OUT / f'story_{i+1:02d}.jpg'] = story_html(it)
    manifest = {}
    for v in C.TT + C.YT:
        vid, r, scenes = v[0], v[1], v[2]; seq = []
        for si, sc in enumerate(scenes):
            for fi, (h, dur) in enumerate(scene_frames(sc, r, si, len(scenes) + 1)):
                p = FR / f'{vid}_{si}_{fi}.jpg'; pages[p.with_suffix('.png') if sc[0] in ('cine', 'clip') else p] = h; seq.append((si, str(p).replace('.jpg', '.png') if sc[0] in ('cine', 'clip') else str(p), dur, ('%s:%s' % CLIP[sc[1]]) if sc[0] in ('cine', 'clip') else ''))
        manifest[vid] = seq
    pages[FR / 'cta.jpg'] = cta_frame()
    only = sys.argv[2:]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for path, h in pages.items():
            if only and not any(o in path.name for o in only): continue
            w, hh = map(int, re.search(r'<body class="\w+" style="width:(\d+)px;height:(\d+)px', h).groups())
            pg.set_viewport_size({'width': w, 'height': hh}); pg.set_content(h); pg.wait_for_timeout(80)
            if path.suffix == '.png': pg.screenshot(path=str(path), omit_background=True)
            else: pg.screenshot(path=str(path), type='jpeg', quality=90)
        b.close()
    import json; json.dump(manifest, open(FR.parent / 'manifest.json', 'w'))
    print(len(pages), 'immagini')
