# Fumetti Pinterest con i 3 personaggi del logo SmileFix (moto, auto, furgone) che parlano tra loro.
# Uso: python3 make_fumetti_pin.py  -> w50/pin_fumetto_XX.jpg (1000x1500)
import pathlib, sys
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/smilefix-media/w50')
OUT.mkdir(parents=True, exist_ok=True)
INK = '#16283A'

def face(cx, cy, s, mood):
    """occhi + bocca. mood: smile, laugh, wow, worried, cool, wink, angry"""
    ex = 16 * s; er = 9 * s
    out = ''
    for side in (-1, 1):
        x = cx + side * ex
        if mood == 'cool':
            continue
        if mood == 'wink' and side == 1:
            out += f'<path d="M{x-er} {cy} q{er} {-er*.8} {2*er} 0" stroke="{INK}" stroke-width="{3*s}" fill="none" stroke-linecap="round"/>'
            continue
        r = er * (1.25 if mood == 'wow' else 1)
        out += f'<circle cx="{x}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="{2.6*s}"/>'
        py = cy + (2*s if mood == 'worried' else 0)
        out += f'<circle cx="{x + 1.5*s}" cy="{py}" r="{er*.5}" fill="{INK}"/><circle cx="{x+3*s}" cy="{py-2.5*s}" r="{er*.16}" fill="#fff"/>'
        if mood == 'angry':
            out += f'<path d="M{x-er} {cy-er*1.6} L{x+er} {cy-er*1.1}" transform="scale({1 if side==1 else 1},1)" stroke="{INK}" stroke-width="{3*s}" stroke-linecap="round"/>' if side == -1 else f'<path d="M{x+er} {cy-er*1.6} L{x-er} {cy-er*1.1}" stroke="{INK}" stroke-width="{3*s}" stroke-linecap="round"/>'
        if mood == 'worried':
            out += f'<path d="M{x-er} {cy-er*1.2} L{x+er} {cy-er*1.7}" stroke="{INK}" stroke-width="{2.6*s}" stroke-linecap="round"/>' if side == -1 else f'<path d="M{x+er} {cy-er*1.2} L{x-er} {cy-er*1.7}" stroke="{INK}" stroke-width="{2.6*s}" stroke-linecap="round"/>'
    if mood == 'cool':
        out += f'<rect x="{cx-ex-er*1.4}" y="{cy-er}" width="{2*ex+er*2.8}" height="{er*1.6}" rx="{er*.6}" fill="{INK}"/>'
    # guance
    out += f'<circle cx="{cx-ex*1.9}" cy="{cy+er*1.6}" r="{er*.55}" fill="#F7907E" opacity=".9"/><circle cx="{cx+ex*1.9}" cy="{cy+er*1.6}" r="{er*.55}" fill="#F7907E" opacity=".9"/>'
    my = cy + er * 2.2
    if mood in ('smile', 'cool', 'wink'):
        out += f'<path d="M{cx-12*s} {my} q{12*s} {11*s} {24*s} 0" stroke="{INK}" stroke-width="{3*s}" fill="none" stroke-linecap="round"/>'
    elif mood == 'laugh':
        out += f'<path d="M{cx-14*s} {my-2*s} q{14*s} {20*s} {28*s} 0 z" fill="{INK}"/><path d="M{cx-7*s} {my+5*s} q{7*s} {5*s} {14*s} 0" fill="#F7907E"/>'
    elif mood == 'wow':
        out += f'<ellipse cx="{cx}" cy="{my+3*s}" rx="{6*s}" ry="{8*s}" fill="{INK}"/>'
    elif mood == 'worried':
        out += f'<path d="M{cx-12*s} {my+6*s} q{6*s} {-8*s} {12*s} 0 q{6*s} {8*s} {12*s} 0" stroke="{INK}" stroke-width="{3*s}" fill="none" stroke-linecap="round"/>'
        out += f'<path d="M{cx+ex*2.4} {cy-er*1.5} q{-6*s} {10*s} 0 {14*s} q{6*s} {-4*s} 0 {-14*s}z" fill="#7CC6F2" stroke="{INK}" stroke-width="{1.6*s}"/>'
    elif mood == 'angry':
        out += f'<path d="M{cx-12*s} {my+5*s} q{12*s} {-9*s} {24*s} 0" stroke="{INK}" stroke-width="{3*s}" fill="none" stroke-linecap="round"/>'
    return out

def arms(x1, x2, y, s, pose):
    """braccia sottili con mani tonde. pose: up, down, point"""
    def arm(x, side):
        if pose == 'down':
            hx, hy = x + side * 22 * s, y + 30 * s
        elif pose == 'point' and side == 1:
            hx, hy = x + 42 * s, y - 4 * s
        else:
            hx, hy = x + side * 24 * s, y - 34 * s
        return (f'<path d="M{x} {y} Q{x+side*16*s} {(y+hy)/2-6*s} {hx} {hy}" stroke="{INK}" stroke-width="{3.4*s}" fill="none" stroke-linecap="round"/>'
                f'<circle cx="{hx}" cy="{hy}" r="{6.5*s}" fill="#fff" stroke="{INK}" stroke-width="{3*s}"/>')
    return arm(x1, -1) + arm(x2, 1)

def car(mood='smile', pose='up', s=1.0):
    w, h = 220 * s, 190 * s
    b = (f'<path d="M{55*s} {70*s} q{0} {-42*s} {55*s} {-42*s} q{55*s} 0 {55*s} {42*s}z" fill="#CDEBFA" stroke="{INK}" stroke-width="{5*s}"/>'
         f'<rect x="{25*s}" y="{68*s}" width="{170*s}" height="{82*s}" rx="{30*s}" fill="#FFB31A" stroke="{INK}" stroke-width="{5*s}"/>'
         f'<rect x="{45*s}" y="{142*s}" width="{34*s}" height="{30*s}" rx="{12*s}" fill="{INK}"/><rect x="{141*s}" y="{142*s}" width="{34*s}" height="{30*s}" rx="{12*s}" fill="{INK}"/>')
    b += arms(25*s, 195*s, 100*s, s, pose) + face(110*s, 100*s, s, mood)
    return f'<svg viewBox="{-40*s} {-50*s} {300*s} {240*s}" width="{300*s}" height="{240*s}">{b}</svg>'

def van(mood='smile', pose='up', s=1.0):
    b = (f'<rect x="{40*s}" y="{20*s}" width="{140*s}" height="{140*s}" rx="{26*s}" fill="#52B3E0" stroke="{INK}" stroke-width="{5*s}"/>'
         f'<rect x="{58*s}" y="{34*s}" width="{104*s}" height="{36*s}" rx="{12*s}" fill="#CDEBFA" stroke="{INK}" stroke-width="{4*s}"/>'
         f'<rect x="{52*s}" y="{152*s}" width="{34*s}" height="{26*s}" rx="{11*s}" fill="{INK}"/><rect x="{134*s}" y="{152*s}" width="{34*s}" height="{26*s}" rx="{11*s}" fill="{INK}"/>')
    b += arms(40*s, 180*s, 100*s, s, pose) + face(110*s, 100*s, s, mood)
    return f'<svg viewBox="{-40*s} {-50*s} {300*s} {240*s}" width="{300*s}" height="{240*s}">{b}</svg>'

def moto(mood='smile', pose='up', s=1.0):
    b = (f'<rect x="{102*s}" y="{110*s}" width="{16*s}" height="{70*s}" rx="{8*s}" fill="{INK}"/>'
         f'<path d="M{55*s} {85*s} q0 {-75*s} {55*s} {-75*s} q{55*s} 0 {55*s} {75*s}z" fill="#FF6B57" stroke="{INK}" stroke-width="{5*s}"/>'
         f'<rect x="{55*s}" y="{62*s}" width="{110*s}" height="{20*s}" fill="#fff" stroke="{INK}" stroke-width="{4*s}"/>'
         f'<path d="M{60*s} {82*s} h{100*s} q0 {42*s} {-50*s} {42*s} q{-50*s} 0 {-50*s} {-42*s}z" fill="#fff" stroke="{INK}" stroke-width="{5*s}"/>')
    b += arms(58*s, 162*s, 84*s, s, pose) + face(110*s, 96*s, s * .85, mood)
    return f'<svg viewBox="{-40*s} {-50*s} {300*s} {240*s}" width="{300*s}" height="{240*s}">{b}</svg>'

CHAR = {'auto': car, 'furgone': van, 'moto': moto}
TAG = {'auto': ('#FFB31A', 'Auto'), 'furgone': ('#52B3E0', 'Furgone'), 'moto': ('#FF6B57', 'Moto')}

def panel(chars, bubble, who_idx, bg, extra=''):
    sc = 1.45 if len(chars) == 1 else .78
    figs = ''.join(f'<div class="fig">{CHAR[c](m, p, sc)}<div class="tag" style="background:{TAG[c][0]}">{TAG[c][1]}</div></div>' for c, m, p in chars)
    n = len(chars)
    tail = {1: 50, 2: [27, 73][who_idx], 3: [17, 50, 83][who_idx]}[n]
    return (f'<div class="panel" style="background:{bg}">{extra}<div class="bubble">{bubble}<i style="left:{tail}%"></i></div>'
            f'<div class="figs">{figs}</div></div>')

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1000px;height:1500px;overflow:hidden;background:#FFF6DC;font-family:'Inter',sans-serif;color:{INK};position:relative;
background-image:radial-gradient(rgba(22,40,58,.12) 1.6px,transparent 1.6px);background-size:24px 24px}}
.head{{position:absolute;left:44px;right:44px;top:34px;display:flex;align-items:center;justify-content:space-between}}
.kick{{background:{INK};color:#FFE04D;font-weight:900;font-size:26px;letter-spacing:2px;padding:10px 18px;border-radius:12px;transform:rotate(-2deg)}}
h1{{position:absolute;left:44px;right:44px;top:100px;font-size:62px;font-weight:900;letter-spacing:-1.5px;line-height:1.02}}
.grid{{position:absolute;left:36px;right:36px;top:250px;height:1000px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:22px}}
.panel{{border:6px solid {INK};border-radius:22px;box-shadow:8px 8px 0 {INK};position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:18px}}
.bubble{{position:relative;background:#fff;border:4px solid {INK};border-radius:22px;padding:14px 16px;font-size:27px;font-weight:800;line-height:1.18;z-index:2}}
.bubble i{{position:absolute;bottom:-22px;width:30px;height:24px;background:#fff;border-right:4px solid {INK};border-bottom:4px solid {INK};transform:translateX(-50%) skewX(-25deg) rotate(10deg);clip-path:polygon(0 0,100% 0,100% 100%)}}
.figs{{display:flex;justify-content:space-around;align-items:flex-end;margin:0 -14px -6px}}
.fig{{display:flex;flex-direction:column;align-items:center}}
.fig svg{{display:block}}
.tag{{margin-top:-14px;border:3px solid {INK};border-radius:20px;padding:2px 12px;font-weight:900;font-size:17px}}
.fx{{position:absolute;font-weight:900;color:{INK};z-index:1}}
.tip{{position:absolute;left:36px;right:36px;bottom:92px;background:#FFE04D;border:5px solid {INK};border-radius:18px;padding:16px 22px;font-size:26px;font-weight:800;line-height:1.25;box-shadow:6px 6px 0 {INK}}}
.foot{{position:absolute;left:44px;right:44px;bottom:30px;display:flex;justify-content:space-between;font-weight:900;font-size:24px}}
"""

def strip(title, kicker, panels, tip):
    body = (f'<div class="head"><span class="kick">{kicker}</span><span style="font-weight:900;font-size:26px">😄 Le avventure di SmileFix</span></div>'
            f'<h1>{title}</h1><div class="grid">{"".join(panels)}</div>'
            f'<div class="tip">💡 {tip}</div>'
            f'<div class="foot"><span>Auto · Moto · Furgone</span><span>smilefixbroker.com</span></div>')
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

Y, B, R, G, P = '#FFE7A3', '#CFEFFF', '#FFD3CB', '#D6F5C8', '#E5DBFF'
STRIPS = [
 ("Km scalati?<br>Ti scopriamo in 2 minuti", "FUMETTO #1", [
   panel([('auto', 'cool', 'up')], "Ho solo 40.000 km. Praticamente nuova! 😎", 0, Y),
   panel([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "Strano… all'ultima revisione ne avevi 140.000!", 0, B),
   panel([('auto', 'worried', 'down')], "Ehm… ho fatto una dieta? 😅", 0, R),
   panel([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Targa sul Portale dell'Automobilista: la dieta è finita!", 0, G)],
  "Con la sola targa, sul Portale dell'Automobilista vedi i km registrati a ogni revisione. Gratis, dal divano."),
 ("Il motore caldo<br>non è gentilezza", "FUMETTO #2", [
   panel([('furgone', 'laugh', 'up')], "Che carino il venditore: mi ha scaldato il motore prima che arrivassi! ☕", 0, B),
   panel([('moto', 'wow', 'up'), ('furgone', 'smile', 'down')], "Carino? Ti sta nascondendo i rumori!", 0, R),
   panel([('furgone', 'angry', 'down')], "Quindi niente tè caldo… 😤", 0, Y),
   panel([('auto', 'wink', 'point'), ('furgone', 'smile', 'down')], "La prossima volta la vogliamo fredda come un ghiacciolo! 🧊", 0, G)],
  "Chiedi di trovare l'auto a motore freddo e tocca il cofano: i primi 10 secondi di avviamento dicono tantissimo."),
 ("Prova su strada?<br>Spegni la radio!", "FUMETTO #3", [
   panel([('auto', 'laugh', 'up')], "🎶 La la laaa… questa la so tutta! 🎤", 0, Y, '<span class="fx" style="right:24px;top:110px;font-size:46px">♪ ♫</span>'),
   panel([('moto', 'angry', 'up'), ('auto', 'laugh', 'down')], "Spegni! Siamo in prova su strada!", 0, R),
   panel([('auto', 'worried', 'down')], "Ma era la mia canzone preferita… 🥲", 0, P),
   panel([('furgone', 'wink', 'point'), ('auto', 'smile', 'down')], "La canzone da ascoltare è quella della frizione!", 0, B)],
  "In 15 minuti di prova ascolta frizione, cambio, sterzo, freni e sospensioni. La musica dopo l'acquisto."),
 ("All'asta il prezzo base<br>è solo l'antipasto", "FUMETTO #4", [
   panel([('moto', 'wow', 'up')], "Ho visto all'asta un furgone a 3.000 €! 🤩", 0, R),
   panel([('furgone', 'angry', 'up'), ('moto', 'smile', 'down')], "Ehi! Io valgo molto di più!", 0, B),
   panel([('auto', 'smile', 'point'), ('moto', 'worried', 'down')], "Aggiungi diritti, spese, passaggio, trasporto…", 0, Y),
   panel([('moto', 'laugh', 'up'), ('furgone', 'cool', 'down')], "Ok: prima i conti, poi alzo la mano! ✋", 0, G)],
  "Il prezzo da confrontare col mercato è quello chiavi in mano: aggiudicazione + diritti + spese + passaggio + trasporto."),
 ("Acconto per «bloccarla»?<br>No grazie!", "FUMETTO #5", [
   panel([('auto', 'wow', 'up')], "Mi hanno chiesto 500 € di acconto per «bloccarmi»… senza vedermi! 😱", 0, Y),
   panel([('furgone', 'laugh', 'down'), ('auto', 'wow', 'down')], "Bloccarti? Sei un'auto, mica un telefono!", 0, B),
   panel([('moto', 'smile', 'point'), ('auto', 'smile', 'down')], "Prima la vedi, poi paghi. Con bonifico tracciabile!", 0, R),
   panel([('auto', 'cool', 'up')], "Allora resto libera… e affascinante 😎", 0, G)],
  "Mai acconti a scatola chiusa: bonifico tracciabile, conto intestato a chi vende, passaggio di proprietà nello stesso momento."),
]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
        for i, (t, k, pans, tip) in enumerate(STRIPS, 1):
            pg.set_content(strip(t, k, pans, tip)); pg.wait_for_timeout(150)
            pg.screenshot(path=str(OUT / f'pin_fumetto_{i:02d}.jpg'), type='jpeg', quality=90)
        b.close()
    print('ok', len(STRIPS))

# --- Carosello Instagram 1080x1350 (4:5): copertina + 4 vignette (consiglio sull'ultima) ---
CSS_C = CSS.replace('width:1000px;height:1500px', 'width:1080px;height:1350px')
def carousel_slides(title, kicker, panels, tip, n):
    sl = []
    cover = (f'<div class="head"><span class="kick">{kicker}</span><span style="font-weight:900;font-size:26px">😄 Le avventure di SmileFix</span></div>'
             f'<h1 style="top:150px;font-size:96px">{title}</h1>'
             f'<div style="position:absolute;left:0;right:0;bottom:170px;display:flex;justify-content:space-around">{car("laugh","up",1.1)}{moto("wink","up",1.1)}{van("smile","up",1.1)}</div>'
             f'<div class="tip" style="bottom:70px;text-align:center">Scorri 👉 la battuta è alla fine</div>')
    sl.append(cover)
    for i, p in enumerate(panels):
        big = p.replace('class="panel"', 'class="panel" style="position:absolute;left:50px;right:50px;top:120px;bottom:' + ('330px' if i == 3 else '110px') + ';', 1)
        big = big.replace('style="position:absolute;left:50px;right:50px;top:120px;bottom:330px;" style="background:', 'style="position:absolute;left:50px;right:50px;top:120px;bottom:330px;background:')
        big = big.replace('style="position:absolute;left:50px;right:50px;top:120px;bottom:110px;" style="background:', 'style="position:absolute;left:50px;right:50px;top:120px;bottom:110px;background:')
        s = (f'<div class="head"><span class="kick">{kicker} · {i+1}/4</span><span style="font-weight:900;font-size:26px">smilefixbroker.com</span></div>{big}')
        if i == 3: s += f'<div class="tip" style="bottom:60px">💡 {tip}</div>'
        sl.append(s)
    return [f'<html><head><meta charset="utf-8"><style>{CSS_C}.panel .bubble{{font-size:46px}}.panel svg{{transform:scale(2.0);transform-origin:50% 100%}}</style></head><body>{b}</body></html>' for b in sl]

def export_carousels(outdir):
    outdir = pathlib.Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, (t, k, pans, tip) in enumerate(STRIPS, 1):
            for j, h in enumerate(carousel_slides(t, k, pans, tip, i), 1):
                pg.set_content(h); pg.wait_for_timeout(120)
                pg.screenshot(path=str(outdir / f'ig_fumetto_{i:02d}_{j}.jpg'), type='jpeg', quality=90)
        b.close()
