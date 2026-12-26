# Render w53 – GRAFICA NUOVA E DIVERSA PER OGNI SOCIAL (Enea 26/12)
#  IG caroselli/reel: "editoriale crema" · FB: "polaroid" quadrata 1080x1080 · TikTok: "sticker" a tutto schermo, veloce
#  YouTube: "documentario" (foto 16:9 + terzo inferiore + fonte) · Storie: "banda diagonale" · Stato WA: "chat" · Telegram: "biglietto"
import sys, re, json, base64, pathlib, importlib.util
from playwright.sync_api import sync_playwright
T = pathlib.Path('/home/claude/smilefix-media/tools')
s_ = importlib.util.spec_from_file_location('c', T / 'w53_content.py'); C = importlib.util.module_from_spec(s_); s_.loader.exec_module(C)
OUT = pathlib.Path('/home/claude/smilefix-media/w53'); OUT.mkdir(exist_ok=True)
FR = pathlib.Path('/home/claude/smilefix-media/w53v/frames'); FR.mkdir(parents=True, exist_ok=True)
b64 = lambda p, m='png': f'data:image/{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
LOGO = b64('/tmp/site/img/logo-smilefix.png')
_ph = {}
def ph(n):
    if n not in _ph: _ph[n] = b64(f'/home/claude/smilefix-media/photos/{n}.jpg', 'jpeg')
    return _ph[n]
NAVY, NAVY2, AMB, CREAM, KO, OK = '#10283C', '#0A1B2A', '#FFB000', '#F7F3EA', '#E5484D', '#2BB673'
RCOL = {'A': OK, 'C': AMB, 'D': KO, 'L': AMB, 'P': '#4FB3D9'}
RNAME = {'A': "DALL'ASTA", 'C': 'DA SAPERE', 'D': 'ATTENZIONE', 'L': 'GUIDE DA TASCA', 'P': 'PODCAST'}
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{overflow:hidden;font-family:Inter,sans-serif;position:relative}
em{font-style:normal;color:#FFB000}.logo{position:absolute;background:#fff;border-radius:14px;padding:8px 12px;box-shadow:0 6px 18px rgba(0,0,0,.18)}.logo img{display:block}"""
def page(w, h, body, bg=CREAM): return f'<html><head><style>{CSS}</style></head><body style="width:{w}px;height:{h}px;background:{bg}">{body}</body></html>'
def logo(top=44, left=48, h=56): return f'<div class="logo" style="top:{top}px;left:{left}px"><img src="{LOGO}" style="height:{h}px"></div>'
ILL = '<div style="position:absolute;right:{r}px;bottom:{b}px;font-size:18px;color:{c}">Immagine illustrativa</div>'
def illus(k): return not C.TH[k][7].startswith('w53_') or C.TH[k][7] in ('w53_tire_dot', 'w53_battery_frost', 'w53_defrost')
def real(k): return C.TH[k][7] in ('w53_sharan', 'w53_cali', 'w53_sharan_boot', 'w53_cali_boot')

# ===================== INSTAGRAM: editoriale crema =====================
def ig_cover(k):
    r, kick, title, pts, (pn, pl), src, p1, p2 = C.TH[k]
    return page(1080, 1350, f'''<div style="position:absolute;left:0;right:0;top:0;height:800px;background:url({ph(p1)}) center/cover;border-radius:0 0 80px 0"></div>
{logo()}<div style="position:absolute;right:48px;top:52px;background:{RCOL[r]};color:{NAVY if r in 'CLP' else '#fff'};font:900 26px Inter;letter-spacing:3px;padding:12px 22px;border-radius:40px">{RNAME[r]}</div>
<div style="position:absolute;right:60px;top:690px;width:220px;height:220px;border-radius:50%;background:{NAVY};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:8px solid {CREAM}">
<b style="font-size:{58 if len(pn)<6 else 44}px;font-weight:900;color:{AMB};letter-spacing:-1px">{pn}</b><span style="font-size:22px;font-weight:700;padding:0 20px;line-height:1.15">{pl}</span></div>
<div style="position:absolute;left:64px;top:850px;font:800 28px Inter;letter-spacing:5px;color:#8A6A1F;text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:64px;right:300px;top:900px;font-size:{80 if len(title)<34 else 66}px;line-height:1.02;color:{NAVY};font-weight:900;letter-spacing:-2px">{title}</h1>
<div style="position:absolute;left:64px;bottom:60px;height:10px;width:180px;background:{AMB};border-radius:6px"></div>
<div style="position:absolute;right:64px;bottom:44px;font:800 28px Inter;color:{NAVY}">Scorri →</div>
{ILL.format(r=64, b=760 + 0, c='rgba(255,255,255,.75)') if illus(k) else ''}''')
def ig_slide(k, n, tot, text):
    r, kick, title, pts, _, src, p1, p2 = C.TH[k]
    return page(1080, 1350, f'''{logo()}<div style="position:absolute;right:48px;top:56px;font:900 28px Inter;color:{NAVY};opacity:.6">{n}/{tot}</div>
<div style="position:absolute;right:-80px;top:160px;width:420px;height:420px;border-radius:50%;background:url({ph(p2)}) center/cover;border:14px solid #fff;box-shadow:0 20px 50px rgba(16,40,60,.18)"></div>
<div style="position:absolute;left:50px;top:300px;font-size:330px;font-weight:900;line-height:.8;color:transparent;-webkit-text-stroke:6px {AMB}">{n-1}</div>
<div style="position:absolute;left:64px;top:660px;font:800 28px Inter;letter-spacing:5px;color:#8A6A1F;text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:64px;right:64px;top:712px;font-size:{86 if len(text)<30 else 70}px;line-height:1.05;color:{NAVY};font-weight:900;letter-spacing:-1.5px">{text}</h1>
<div style="position:absolute;left:64px;right:64px;bottom:120px;height:3px;background:rgba(16,40,60,.15)"></div>
<div style="position:absolute;left:64px;bottom:56px;font:700 24px Inter;color:{NAVY};opacity:.7">{src}</div>''')
def ig_end(k, tot):
    r, kick, title, pts, _, src, p1, p2 = C.TH[k]
    com = r in 'A' or k in ('c1', 'c6', 'dm')
    return page(1080, 1350, f'''{logo()}<div style="position:absolute;right:48px;top:56px;font:900 28px Inter;color:#fff;opacity:.6">{tot}/{tot}</div>
<div style="position:absolute;left:64px;right:64px;top:300px;color:#fff"><div style="font-size:110px">{'✍️' if com else '🔖'}</div>
<h1 style="font-size:96px;font-weight:900;letter-spacing:-2px;line-height:1.02;margin:24px 0">{'Prima di comprare,<br><em>controlla.</em>' if not com else 'Oppure fallo<br><em>fare a noi.</em>'}</h1>
<div style="font-size:40px;font-weight:700;line-height:1.35;opacity:.92">{'Salva il post: ti servirà quando vai a vedere un\'auto.' if not com else 'Dimmi cosa cerchi e il budget. Prezzo finale tutto incluso, garanzia legale.'}</div></div>
<div style="position:absolute;left:64px;bottom:70px;background:{AMB};color:{NAVY};font:900 36px Inter;padding:18px 30px;border-radius:999px">🔎 {C.LINK}</div>''', bg=NAVY)
def ig_carousel(k):
    pts = C.TH[k][3][:4]; tot = len(pts) + 2
    return [ig_cover(k)] + [ig_slide(k, i, tot, t) for i, t in enumerate(pts, 2)] + [ig_end(k, tot)]

# ===================== FACEBOOK: polaroid quadrata =====================
def fb_card(k):
    r, kick, title, pts, (pn, pl), src, p1, p2 = C.TH[k]
    li = ''.join(f'<div style="font:700 30px Inter;margin-top:10px">✓ {x}</div>' for x in pts[:3])
    return page(1080, 1080, f'''<div style="position:absolute;inset:0;background:repeating-linear-gradient(45deg,#12304A 0 22px,#10283C 22px 44px)"></div>
<div style="position:absolute;left:70px;top:120px;width:560px;height:640px;background:#fff;padding:22px 22px 0;transform:rotate(-3deg);box-shadow:0 30px 60px rgba(0,0,0,.45)">
<div style="width:516px;height:500px;background:url({ph(p1)}) center/cover"></div>
<div style="font:800 34px Inter;color:{NAVY};text-align:center;margin-top:30px">{kick}</div></div>
<div style="position:absolute;left:530px;top:90px;width:56px;height:150px;background:rgba(255,224,150,.75);transform:rotate(18deg)"></div>
<div style="position:absolute;right:56px;top:110px;width:330px;color:#fff">
<div style="display:inline-block;background:{RCOL[r]};color:{NAVY if r in 'CLP' else '#fff'};font:900 22px Inter;letter-spacing:3px;padding:8px 16px;border-radius:8px">{RNAME[r]}</div>
<h1 style="font-size:{56 if len(title)<36 else 46}px;line-height:1.05;font-weight:900;margin:22px 0">{title}</h1>{li}</div>
<div style="position:absolute;right:70px;bottom:250px;width:190px;height:190px;border-radius:50%;background:{AMB};color:{NAVY};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(8deg);box-shadow:0 10px 24px rgba(0,0,0,.35)">
<b style="font-size:{50 if len(pn)<6 else 38}px;font-weight:900">{pn}</b><span style="font:700 18px Inter;padding:0 18px;line-height:1.1">{pl}</span></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:{AMB};display:flex;align-items:center;justify-content:space-between;padding:0 60px">
<div class="logo" style="position:static;box-shadow:none"><img src="{LOGO}" style="height:58px"></div>
<div style="font:900 34px Inter;color:{NAVY}">{'Scrivici in privato 💬' if r=='A' or k in ('c1','c6','dm') else 'Salva e condividi 📌'}</div></div>
<div style="position:absolute;left:70px;bottom:170px;font:600 20px Inter;color:rgba(255,255,255,.7)">{src}{' · Immagine illustrativa' if illus(k) else ''}</div>''', bg=NAVY)

# ===================== TIKTOK: sticker veloce =====================
def tt_bg(p, dark=.5): return f'<div style="position:absolute;inset:-20px;background:url({ph(p)}) center/cover;filter:saturate(1.15)"></div><div style="position:absolute;inset:0;background:rgba(0,0,0,{dark})"></div>'
def stick(txt, size=96, rot=-2, bg='#fff', col=NAVY): return f'<span style="display:inline-block;background:{bg};color:{col};font:900 {size}px/1.08 Inter;padding:10px 26px;border-radius:18px;transform:rotate({rot}deg);margin:8px 0;box-shadow:8px 8px 0 rgba(0,0,0,.35)">{txt}</span>'
def tt_frames(k):
    r, kick, title, pts, (pn, pl), src, p1, p2 = C.TH[k]
    L = logo(70, 60, 56); out = []
    words = title.split(); half = len(words) // 2
    hook = stick(' '.join(words[:half]) or title, 92, -3) + '<br>' + stick(' '.join(words[half:]), 92, 2, AMB)
    out.append((page(1080, 1920, f'{tt_bg(p1,.35)}{L}<div style="position:absolute;left:60px;right:60px;top:620px;text-align:center">{hook}</div>'
                     f'<div style="position:absolute;left:0;right:0;top:1180px;text-align:center;font-size:150px">{"🔨" if r=="A" else "⚠️" if r=="D" else "👀"}</div>'
                     + (ILL.format(r=40, b=330, c='rgba(255,255,255,.7)') if illus(k) else ''), NAVY), 2.9))
    for i, x in enumerate(pts[:4]):
        out.append((page(1080, 1920, f'{tt_bg(p2 if i % 2 else p1,.55)}{L}<div style="position:absolute;left:70px;top:520px;font:900 220px Inter;color:{AMB};-webkit-text-stroke:6px #000">{i+1}</div>'
                         f'<div style="position:absolute;left:60px;right:60px;top:820px">{stick(x, 78 if len(x) < 30 else 64, (-1) ** i * 2)}</div>', NAVY), 2.5))
    out.append((page(1080, 1920, f'{tt_bg(p1,.6)}{L}<div style="position:absolute;left:60px;right:60px;top:700px;text-align:center">'
                     f'<div style="font:900 200px Inter;color:{AMB};-webkit-text-stroke:5px #000">{pn}</div><div>{stick(pl, 64, 0)}</div></div>'
                     f'<div style="position:absolute;left:60px;right:60px;bottom:330px;text-align:center;font:700 30px Inter;color:#fff">{src}</div>', NAVY), 2.8))
    return out

# ===================== YOUTUBE: documentario =====================
def yt_frame(k, chap, tot, head, body, p, foot=''):
    r = C.TH[k][0]
    return page(1080, 1920, f'''<div style="position:absolute;left:0;right:0;top:0;height:220px;background:#000"></div>
<div style="position:absolute;left:0;right:0;top:220px;height:860px;background:url({ph(p)}) center/cover"></div>
<div style="position:absolute;left:0;right:0;top:1000px;height:80px;background:linear-gradient(180deg,transparent,#0A1B2A)"></div>
<div style="position:absolute;left:0;right:0;top:1080px;bottom:0;background:{NAVY2}"></div>
{logo(60, 54, 58)}<div style="position:absolute;right:54px;top:78px;font:800 26px Inter;color:#fff;letter-spacing:4px">CAPITOLO {chap}/{tot}</div>
<div style="position:absolute;left:54px;right:54px;top:1030px;background:{NAVY};border-left:14px solid {RCOL[r]};padding:30px 34px;box-shadow:0 20px 40px rgba(0,0,0,.4)">
<div style="font:800 26px Inter;letter-spacing:4px;color:{AMB};text-transform:uppercase">{head}</div>
<div style="font:900 {66 if len(body)<46 else 54}px/1.12 Inter;color:#fff;margin-top:12px">{body}</div></div>
<div style="position:absolute;left:54px;right:54px;bottom:300px;font:600 28px/1.4 Inter;color:rgba(255,255,255,.8)">{foot}</div>
{ILL.format(r=40, b=850, c='rgba(255,255,255,.75)') if illus(k) else ''}''', NAVY2)
def yt_frames(k):
    r, kick, title, pts, (pn, pl), src, p1, p2 = C.TH[k]
    tot = len(pts[:4]) + 3; out = [(yt_frame(k, 1, tot, kick, title, p1, 'In questo video: ' + ' · '.join(pts[:3])), 5.0)]
    for i, x in enumerate(pts[:4]): out.append((yt_frame(k, i + 2, tot, f'Punto {i+1}', x, p2 if i % 2 else p1), 4.4))
    out.append((yt_frame(k, tot - 1, tot, 'Il numero da ricordare', f'{pn} · {pl}', p2, 'Fonte: ' + src.replace('Fonte: ', '').replace('Fonti: ', '')), 4.5))
    out.append((yt_frame(k, tot, tot, 'Perché conta', 'Prima di comprare, controlla: ' + pts[0].lower(), p1, 'Salva il video e guarda la guida completa su smilefixbroker.com/guide/'), 4.2))
    return out

# ===================== IG REEL (aste, KDP, podcast): editoriale verticale =====================
def ig_reel_frames(k):
    r, kick, title, pts, (pn, pl), src, p1, p2 = C.TH[k]; out = []
    base = lambda inner, p: page(1080, 1920, f'''<div style="position:absolute;left:60px;right:60px;top:180px;height:1000px;border-radius:60px;background:url({ph(p)}) center/cover;box-shadow:0 30px 60px rgba(16,40,60,.25)"></div>{logo(60, 60, 60)}{inner}''')
    out.append((base(f'<div style="position:absolute;left:80px;right:80px;top:1240px"><div style="font:800 30px Inter;letter-spacing:5px;color:#8A6A1F;text-transform:uppercase">{kick}</div><h1 style="font:900 84px/1.03 Inter;color:{NAVY};margin-top:14px;letter-spacing:-2px">{title}</h1></div>', p1), 3.0))
    for i, x in enumerate(pts[:3]):
        out.append((base(f'<div style="position:absolute;left:80px;right:80px;top:1260px;display:flex;gap:30px;align-items:center"><div style="min-width:130px;height:130px;border-radius:50%;background:{AMB};color:{NAVY};font:900 70px Inter;display:flex;align-items:center;justify-content:center">{i+1}</div><h2 style="font:900 66px/1.08 Inter;color:{NAVY}">{x}</h2></div>', p2 if i == 1 else p1), 2.4))
    out.append((base(f'<div style="position:absolute;left:80px;right:80px;top:1250px;text-align:center"><div style="font:900 150px Inter;color:{NAVY};letter-spacing:-4px">{pn}</div><div style="font:800 46px Inter;color:#8A6A1F">{pl}</div><div style="font:600 26px Inter;color:{NAVY};opacity:.7;margin-top:20px">{src}</div></div>', p1), 2.8))
    return out

def cta(kind):
    if kind == 't':
        return page(1080, 1920, f'''<div style="position:absolute;inset:0;background:{AMB}"></div>{logo(70, 60, 64)}<div style="position:absolute;left:60px;right:60px;top:640px;text-align:center">
{stick("Prima di comprare,", 86, -3)}<br>{stick("controlla.", 110, 2, NAVY, '#fff')}<br>{stick("Oppure fallo fare a noi 😉", 58, -1)}</div>
<div style="position:absolute;left:0;right:0;bottom:360px;text-align:center;font:900 54px Inter;color:{NAVY}">🔎 {C.LINK}</div>''', AMB)
    if kind == 'y':
        return page(1080, 1920, f'''<div style="position:absolute;inset:0;background:{NAVY2}"></div>{logo(60, 54, 58)}<div style="position:absolute;left:54px;right:54px;top:620px;border-left:14px solid {AMB};padding-left:40px;color:#fff">
<div style="font:800 30px Inter;letter-spacing:5px;color:{AMB}">IN SINTESI</div><h1 style="font:900 96px/1.05 Inter;margin-top:20px">Prima di comprare,<br>controlla.</h1>
<div style="font:700 44px/1.35 Inter;margin-top:40px;opacity:.9">Guide gratuite e richieste su<br><b style="color:{AMB}">{C.LINK}</b></div></div>''', NAVY2)
    return page(1080, 1920, f'''{logo(60, 60, 60)}<div style="position:absolute;left:80px;right:80px;top:640px"><div style="font-size:120px">✍️</div><h1 style="font:900 100px/1.02 Inter;color:{NAVY};letter-spacing:-2px;margin-top:20px">Dimmi cosa<br>cerchi.</h1>
<div style="font:700 46px/1.35 Inter;color:{NAVY};margin-top:30px">Prezzo finale tutto incluso,<br>garanzia legale.</div><div style="display:inline-block;margin-top:50px;background:{AMB};color:{NAVY};font:900 40px Inter;padding:20px 34px;border-radius:999px">🔎 {C.LINK}</div></div>''')

# ===================== STORIE: banda diagonale =====================
ST = [  # data, rubrica, kicker, titolo, 3 righe, foto, fonte, sticker link
 ("lun28", 'A', "Dall'asta", "VW Sharan 7 posti 2019", ["14.900 € tutto incluso", "In Italia da 16.990 €", "Ultimo giorno: dom 03/01"], 'w53_sharan', "Prezzo finale stimato. Esito non garantito", "smilefixbroker.com"),
 ("mar29", 'C', "Da sapere", "Le tue gomme quanti anni hanno?", ["Cerca DOT sul fianco", "Ultime 4 cifre = data", "0822 = 8ª sett. 2022"], 'w53_tire_dot', "Fonti: Pirelli, ACI · Immagine illustrativa", "smilefixbroker.com/guide/"),
 ("mer30", 'A', "Dall'asta", "VW T6 California Beach 2016", ["25.900 € tutto incluso", "In Italia da 33.500 €", "Ultimo giorno: dom 03/01"], 'w53_cali', "Prezzo finale stimato. Esito non garantito", "smilefixbroker.com"),
 ("gio31", 'L', "Guide da tasca", "Comprare all'asta, Vol. 4", ["Leggere il lotto", "Prezzo massimo", "Kindle e cartaceo"], 'gavel_5', "Guide da tasca SmileFix · Immagine illustrativa", "amazon.it/dp/B0HQHSP681"),
 ("ven01", 'P', "Buon 2027!", "Podcast: l'usato d'inverno", ["Gomme e DOT", "Batteria al freddo", "Su Spotify"], 'w53_defrost', "Auto usata senza sorprese · Immagine illustrativa", "open.spotify.com/show/3Zp4FYMVJ07JOhOLZk0Uh4"),
 ("sab02", 'C', "Il futuro della moto", "Elettriche: +35,6% nel 2026", ["11.071 da gen a nov", "Ancora una nicchia", "90 mln di incentivi 2027-30"], 'scooter_1', "Fonte: MIT/UNRAE per ANCMA · Immagine illustrativa", "smilefixbroker.com/guide/"),
]
def story(it):
    d, r, kick, title, lines, p, src, link = it
    li = ''.join(f'<div style="font:800 46px Inter;color:#fff;margin-top:18px">→ {x}</div>' for x in lines)
    return page(1080, 1920, f'''<div style="position:absolute;inset:0;background:url({ph(p)}) center/cover"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.05) 40%,rgba(10,27,42,.85))"></div>
<div style="position:absolute;left:-200px;right:-200px;top:820px;height:330px;background:{AMB};transform:rotate(-7deg);box-shadow:0 20px 50px rgba(0,0,0,.35)"></div>
{logo(130, 64, 62)}<div style="position:absolute;left:80px;right:80px;top:850px;transform:rotate(-7deg)"><div style="font:800 32px Inter;letter-spacing:5px;color:{NAVY};text-transform:uppercase">{kick}</div>
<h1 style="font:900 {84 if len(title)<26 else 70}px/1.02 Inter;color:{NAVY};margin-top:10px">{title}</h1></div>
<div style="position:absolute;left:80px;right:80px;top:1260px">{li}<div style="font:600 24px Inter;color:rgba(255,255,255,.75);margin-top:28px">{src}</div></div>
<div style="position:absolute;left:0;right:0;bottom:250px;text-align:center;font:700 26px Inter;color:rgba(255,255,255,.7)">⬆ spazio per lo sticker link</div>''', NAVY)

# ===================== STATO WHATSAPP: chat (rotazione nuova: max 2 consigli) =====================
WA = [  # data, etichetta, messaggio "in arrivo", risposta, foto, fonte
 ("2026-12-28", "Asta della settimana", "Cerco una monovolume 7 posti, budget 15.000 € 🙏", "Questa settimana seguiamo una VW Sharan 2019: 14.900 € prezzo finale tutto incluso. In Italia da 16.990 €.", 'w53_sharan', "Prezzo finale stimato. Esito asta non garantito"),
 ("2026-12-29", "Cartone del martedì", "Avete visto il nuovo episodio? 😂", "Ep. 4 del Garage dei Sorrisi: arriva il fantasmino «la Fregatura»… e si nasconde in una gomma!", 'w53_tire_dot', "Il Garage dei Sorrisi · Immagine illustrativa"),
 ("2026-12-30", "Cosa facciamo e come", "Ma come funziona con voi?", "Ci scrivi cosa cerchi e il budget, noi cerchiamo in Italia e alle aste, controlliamo storia, km e richiami. Prezzo finale tutto incluso.", 'keys_tag', "SmileFix Broker"),
 ("2026-12-31", "Consiglio", "Stasera festa, domani si guida 🥂", "Limite 0,5 g/l, neopatentati zero alcol. Decidete prima chi guida. Buon anno! 🎆", 'keys_3.5', "Fonte: art. 186 CdS"),
 ("2027-01-01", "Podcast", "Buon anno! Avete un podcast vero?", "Sì 🎧 «Auto usata senza sorprese»: l'ultima puntata è sull'usato d'inverno. Su Spotify e Apple Podcasts.", 'cafebook', "Auto usata senza sorprese"),
 ("2027-01-02", "Curiosità di mercato", "È vero che il gasolio costa più della benzina?", "Sì: il 23/12 benzina self 1,865 €/l, gasolio 2,124 €/l. 26 centesimi in più al litro.", 'gear', "Fonte: MIMIT · Immagine illustrativa"),
 ("2027-01-03", "Dimmi cosa cerchi", "Vorrei cambiare auto nel 2027…", "Scrivici modello (o tipo), budget e quando ti serve: la troviamo noi, con garanzia legale.", 'handshake', "SmileFix Broker"),
]
WA_TXT = {
 "2026-12-28": "🔨 Asta della settimana: VW Sharan 7 posti del 2019 a 14.900 €, prezzo finale stimato tutto incluso (in Italia da 16.990 €). Ultimo giorno per partecipare: domenica 03/01. Scrivici ASTA.",
 "2026-12-29": "😄 È uscito l'episodio 4 del Garage dei Sorrisi: debutta il fantasmino «la Fregatura»! Lo trovi su TikTok, YouTube e Facebook.",
 "2026-12-30": "Come lavoriamo? Ci scrivi cosa cerchi e il budget, noi cerchiamo in Italia e alle aste, controlliamo storia, km e richiami e ti diamo il prezzo finale tutto incluso. 👉 smilefixbroker.com",
 "2026-12-31": "🥂 Stasera si festeggia: limite 0,5 g/l, neopatentati zero alcol. Decidete prima chi guida. Buon anno da SmileFix! 🎆",
 "2027-01-01": "🎧 Buon 2027! Nel podcast «Auto usata senza sorprese» trovi la puntata sull'usato d'inverno. Su Spotify e Apple Podcasts.",
 "2027-01-02": "⛽ Lo sapevi? Il 23/12 il gasolio self costava 2,124 €/l e la benzina 1,865 €/l (MIMIT): 26 centesimi di differenza.",
 "2027-01-03": "✍️ Vuoi cambiare auto, moto o furgone nel 2027? Scrivici modello, budget e quando ti serve: la troviamo noi.",
}
def stato(it):
    d, lab, q, a, p, src = it
    return page(1080, 1920, f'''<div style="position:absolute;inset:0;background:url({ph(p)}) center/cover;filter:blur(2px) brightness(.55)"></div>
{logo(120, 60, 60)}<div style="position:absolute;right:60px;top:138px;background:{AMB};color:{NAVY};font:900 28px Inter;padding:10px 20px;border-radius:30px">{lab}</div>
<div style="position:absolute;left:60px;right:240px;top:560px;background:#fff;color:#111;border-radius:40px 40px 40px 8px;padding:34px 40px;font:700 52px/1.25 Inter;box-shadow:0 14px 30px rgba(0,0,0,.3)">{q}</div>
<div style="position:absolute;left:200px;right:60px;top:900px;background:#D9FDD3;color:#0B2A1A;border-radius:40px 40px 8px 40px;padding:34px 40px;font:800 50px/1.28 Inter;box-shadow:0 14px 30px rgba(0,0,0,.3)">{a}<div style="text-align:right;font:600 26px Inter;color:#4A7A5A;margin-top:10px">SmileFix ✓✓</div></div>
<div style="position:absolute;left:60px;right:60px;bottom:200px;text-align:center;font:600 26px Inter;color:rgba(255,255,255,.85)">{src}</div>''', NAVY)

# ===================== TELEGRAM: biglietto 1280x720 =====================
TG = [
 ("2026-12-29", 'D', "Batteria e freddo", ["A 0 °C un quinto di capacità in meno", "Prova l'avviamento a motore freddo", "Spie che sfarfallano: test batteria"], "Fonte: Sky TG24", 'w53_battery_frost'),
 ("2026-12-31", 'L', "Guide da tasca · Vol. 4: Comprare all'asta", ["Leggere il lotto", "Prezzo massimo", "Kindle e cartaceo"], "Guide da tasca SmileFix", 'gavel_5'),
 ("2027-01-03", 'A', "Aste seguite questa settimana", ["VW Sharan 7 posti 2019", "VW T6 California Beach 2016", "Dimmi cosa cerchi e il budget"], "SmileFix Broker", 'w53_cali'),
]
TG_TXT = {
 "2026-12-29": "<b>🔋 Batteria e freddo: il controllo da fare</b>\n\nA 0 °C la capacità disponibile della batteria cala di un quinto, sotto zero di più (fonte Sky TG24). Se guardi un'usata, chiedi di trovarla a motore freddo e ascolta l'avviamento.\n\n🎧 Ne parliamo anche nel podcast: " + C.POD,
 "2026-12-31": "<b>📚 Guide da tasca · Vol. 4: Comprare all'asta</b>\n\nCome leggere il lotto, calcolare il prezzo massimo e mettere in conto tutti i costi fino a casa.\n\nKindle e cartaceo: " + C.AMZ[4],
 "2027-01-03": "<b>Aste seguite questa settimana</b>\n\n▪️ VW Sharan 7 posti 2019, prezzo finale tutto incluso\n▪️ VW T6 California Beach 2016, prezzo finale tutto incluso\n\n" + C.OFFER_S + "\n🔎 smilefixbroker.com",
}
def tg_card(it):
    d, r, title, lines, src, p = it
    li = ''.join(f'<div style="font:800 36px Inter;margin-top:14px">• {x}</div>' for x in lines)
    return page(1280, 720, f'''<div style="position:absolute;left:40px;top:40px;bottom:40px;right:40px;background:#fff;border-radius:30px;overflow:hidden;display:flex">
<div style="width:440px;background:url({ph(p)}) center/cover"></div><div style="width:0;border-left:6px dashed {AMB}"></div>
<div style="flex:1;padding:50px 50px;color:{NAVY}"><div style="display:inline-block;background:{RCOL[r]};color:{NAVY if r in 'CLP' else '#fff'};font:900 20px Inter;letter-spacing:3px;padding:8px 14px;border-radius:8px">{RNAME[r]}</div>
<h1 style="font:900 50px/1.08 Inter;margin:20px 0 10px">{title}</h1>{li}<div style="font:600 20px Inter;opacity:.6;margin-top:24px">{src}</div></div></div>
<div class="logo" style="right:70px;bottom:70px"><img src="{LOGO}" style="height:46px"></div>''', NAVY)

# ===================== FUTURO DELLA MOTO (sab IG + FB, grafiche diverse) =====================
FUT = [("11.071", "due ruote elettriche immatricolate da gennaio a novembre 2026"), ("+35,59%", "rispetto allo stesso periodo del 2025"),
       ("1.208 su 17.971", "a novembre: ancora una nicchia"), ("90 mln €", "di incentivi previsti per il 2027-2030")]
def fut_ig(i):
    n, l = FUT[i]
    return page(1080, 1350, f'''{logo()}<div style="position:absolute;right:48px;top:56px;font:900 26px Inter;color:{NAVY};letter-spacing:3px">IL FUTURO DELLA MOTO · {i+2}/6</div>
<div style="position:absolute;left:64px;right:64px;top:300px;height:12px;background:{AMB};width:{220 + 180*i}px;border-radius:6px"></div>
<div style="position:absolute;left:64px;right:64px;top:380px;font:900 {170 if len(n)<9 else 110}px/1 Inter;color:{NAVY};letter-spacing:-5px">{n}</div>
<div style="position:absolute;left:64px;right:64px;top:620px;font:800 58px/1.15 Inter;color:{NAVY}">{l}</div>
<div style="position:absolute;left:64px;right:64px;bottom:60px;font:600 24px Inter;color:{NAVY};opacity:.7">Fonte: MIT/UNRAE per Confindustria ANCMA</div>''')
def fut_fb():
    rows = ''.join(f'<div style="display:flex;gap:24px;align-items:baseline;margin-top:18px"><b style="font:900 54px Inter;color:{AMB};min-width:330px">{n}</b><span style="font:700 28px Inter;color:#fff">{l}</span></div>' for n, l in FUT)
    return page(1080, 1080, f'''<div style="position:absolute;inset:0;background:url({ph('scooter_6')}) center/cover;filter:brightness(.35)"></div>
{logo(50, 56, 56)}<div style="position:absolute;left:60px;right:60px;top:200px"><div style="font:800 28px Inter;letter-spacing:5px;color:{AMB}">IL FUTURO DELLA MOTO</div>
<h1 style="font:900 70px/1.05 Inter;color:#fff;margin:16px 0 30px">Due ruote elettriche:<br>crescono, ma quanto?</h1>{rows}</div>
<div style="position:absolute;left:60px;bottom:50px;font:600 22px Inter;color:rgba(255,255,255,.75)">Fonte: MIT/UNRAE per Confindustria ANCMA · Immagine illustrativa</div>''', NAVY)

if __name__ == '__main__':
    only = sys.argv[1:]; pages = {}; manifest = {}
    for k in C.TH:
        if k in ('fm', 'dm'): pass
        else:
            pages[OUT / f'fb_{k}.jpg'] = fb_card(k)
            if k not in C.IG_REEL:
                for i, h in enumerate(ig_carousel(k), 1): pages[OUT / f'ig_{k}_{i}.jpg'] = h
    for i, h in enumerate(ig_carousel('dm'), 1): pages[OUT / f'ig_dm_{i}.jpg'] = h
    pages[OUT / 'fb_dm.jpg'] = fb_card('dm')
    pages[OUT / 'igfut_1.jpg'] = ig_cover('fm')
    for i in range(4): pages[OUT / f'igfut_{i+2}.jpg'] = fut_ig(i)
    pages[OUT / 'igfut_6.jpg'] = ig_end('fm', 6)
    pages[OUT / 'fbfut.jpg'] = fut_fb()
    for it in ST: pages[OUT / f'storia_{it[0]}.jpg'] = story(it)
    for it in WA: pages[OUT / f'stato_{it[0]}.jpg'] = stato(it)
    for it in TG: pages[OUT / f'tg_{it[0]}.jpg'] = tg_card(it)
    for vid, r in C.TT + C.YT:
        k = vid[1:]; fr = tt_frames(k) if vid[0] == 't' else yt_frames(k) if vid[0] == 'y' else ig_reel_frames(k)
        seq = []
        for fi, (h, dur) in enumerate(fr):
            p = FR / f'{vid}_{fi}.jpg'; pages[p] = h; seq.append((fi, str(p), dur, ''))
        manifest[vid] = seq
    for kd in 'tyi': pages[FR / f'cta_{kd}.jpg'] = cta(kd)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for path, h in pages.items():
            if only and not any(o in path.name for o in only): continue
            w, hh = map(int, re.search(r'<body style="width:(\d+)px;height:(\d+)px', h).groups())
            pg.set_viewport_size({'width': w, 'height': hh}); pg.set_content(h); pg.wait_for_timeout(80)
            pg.screenshot(path=str(path), type='jpeg', quality=88)
        b.close()
    json.dump(manifest, open(FR.parent / 'manifest.json', 'w'))
    print(len(pages), 'immagini')
