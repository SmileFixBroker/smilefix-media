# Fumetti animati per YouTube Shorts (1080x1920) dalle strisce di make_fumetti_pin.py.
# Uso: python3 make_fumetti_video.py OUTDIR [indici 1..5]
import sys, math, subprocess, hashlib, pathlib, importlib.util
import numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright
T = pathlib.Path(__file__).parent
def load(n):
    s = importlib.util.spec_from_file_location(n, T / f'{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
FP = load('make_fumetti_pin'); MG = load('music_genres')
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/smilefix-media/w50v'); OUT.mkdir(parents=True, exist_ok=True)
ONLY = [int(x) for x in sys.argv[2:]]
FPS, SR, W, H = 24, 44100, 1080, 1920
INK = FP.INK
GEN = ['funk', 'pop', 'tropical', 'synthwave', 'lofi']

# --- dati delle strisce: ricavo personaggi/battute dal sorgente (STRIPS contiene già HTML: rifaccio la lista "pulita")
RAW = [
 ("Km scalati?<br>Ti scopriamo in 2 minuti", [
   ([('auto', 'cool')], "Ho solo 40.000 km. Praticamente nuova! 😎", '#FFE7A3'),
   ([('furgone', 'wow'), ('auto', 'smile')], "Strano… all'ultima revisione ne avevi 140.000!", '#CFEFFF'),
   ([('auto', 'worried')], "Ehm… ho fatto una dieta? 😅", '#FFD3CB'),
   ([('moto', 'laugh'), ('auto', 'worried')], "Targa sul Portale dell'Automobilista: la dieta è finita!", '#D6F5C8')]),
 ("Il motore caldo<br>non è gentilezza", [
   ([('furgone', 'laugh')], "Che carino il venditore: mi ha scaldato il motore prima che arrivassi! ☕", '#CFEFFF'),
   ([('moto', 'wow'), ('furgone', 'smile')], "Carino? Ti sta nascondendo i rumori!", '#FFD3CB'),
   ([('furgone', 'angry')], "Quindi niente tè caldo… 😤", '#FFE7A3'),
   ([('auto', 'wink'), ('furgone', 'smile')], "La prossima volta la vogliamo fredda come un ghiacciolo! 🧊", '#D6F5C8')]),
 ("Prova su strada?<br>Spegni la radio!", [
   ([('auto', 'laugh')], "🎶 La la laaa… questa la so tutta! 🎤", '#FFE7A3'),
   ([('moto', 'angry'), ('auto', 'laugh')], "Spegni! Siamo in prova su strada!", '#FFD3CB'),
   ([('auto', 'worried')], "Ma era la mia canzone preferita… 🥲", '#E5DBFF'),
   ([('furgone', 'wink'), ('auto', 'smile')], "La canzone da ascoltare è quella della frizione!", '#CFEFFF')]),
 ("All'asta il prezzo base<br>è solo l'antipasto", [
   ([('moto', 'wow')], "Ho visto all'asta un furgone a 3.000 €! 🤩", '#FFD3CB'),
   ([('furgone', 'angry'), ('moto', 'smile')], "Ehi! Io valgo molto di più!", '#CFEFFF'),
   ([('auto', 'smile'), ('moto', 'worried')], "Aggiungi diritti, spese, passaggio, trasporto…", '#FFE7A3'),
   ([('moto', 'laugh'), ('furgone', 'cool')], "Ok: prima i conti, poi alzo la mano! ✋", '#D6F5C8')]),
 ("Acconto per «bloccarla»?<br>No grazie!", [
   ([('auto', 'wow')], "Mi hanno chiesto 500 € di acconto per «bloccarmi»… senza vedermi! 😱", '#FFE7A3'),
   ([('furgone', 'laugh'), ('auto', 'wow')], "Bloccarti? Sei un'auto, mica un telefono!", '#CFEFFF'),
   ([('moto', 'smile'), ('auto', 'smile')], "Prima la vedi, poi paghi. Con bonifico tracciabile!", '#FFD3CB'),
   ([('auto', 'cool')], "Allora resto libera… e affascinante 😎", '#D6F5C8')]),
]
TIPS = [s[3] for s in FP.STRIPS]

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#FFF6DC;font-family:'Inter',sans-serif;color:{INK};position:relative;
background-image:radial-gradient(rgba(22,40,58,.12) 2px,transparent 2px);background-size:30px 30px}}
.top{{position:absolute;left:60px;right:60px;top:70px;display:flex;justify-content:space-between;align-items:center}}
.kick{{background:{INK};color:#FFE04D;font-weight:900;font-size:34px;letter-spacing:2px;padding:12px 22px;border-radius:14px}}
.brand{{font-weight:900;font-size:32px}}
h1{{position:absolute;left:60px;right:60px;font-weight:900;letter-spacing:-2px;line-height:1.02}}
.panel{{position:absolute;left:50px;right:50px;top:300px;height:1300px;border:8px solid {INK};border-radius:32px;box-shadow:12px 12px 0 {INK};overflow:hidden}}
.bubble{{position:absolute;left:40px;right:40px;top:40px;background:#fff;border:6px solid {INK};border-radius:34px;padding:30px 34px;font-size:56px;font-weight:800;line-height:1.16;transform-origin:20% 100%}}
.figs{{position:absolute;left:0;right:0;bottom:30px;display:flex;justify-content:space-around;align-items:flex-end}}
.fig{{display:flex;flex-direction:column;align-items:center}}
.tag{{margin-top:-16px;border:4px solid {INK};border-radius:26px;padding:4px 18px;font-weight:900;font-size:30px}}
.card{{position:absolute;left:60px;right:60px;border:8px solid {INK};border-radius:30px;box-shadow:12px 12px 0 {INK};padding:44px 48px;font-weight:800}}
.cnt{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-weight:900;font-size:36px}}
"""

VDIR = OUT / 'voice'
PITCH = {'moto': (1.33, 1.06), 'auto': (1.2, 1.03), 'furgone': (0.86, 0.97)}
def cartoon(src, who):
    pt, tp = PITCH[who]; tmp = VDIR / f'_c_{src}'
    subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(VDIR / src), '-af',
                    f'aresample=44100,rubberband=pitch={pt}:tempo={tp}:formant=shifted,highpass=f=90,acompressor=threshold=-18dB:ratio=3,loudnorm=I=-16:TP=-1.5',
                    '-ac', '1', '-ar', str(SR), str(tmp)], check=True)
    x, _ = sf.read(tmp); tmp.unlink(); return x
VOICES = {}
def voices(si):
    if si in VOICES: return VOICES[si]
    v = [(cartoon(f's{si+1}_p{k+1}.wav', ch[0][0]), ch[0][0]) for k, (ch, _, _) in enumerate(RAW[si][1])]
    v.append((cartoon(f's{si+1}_tip.wav', 'furgone'), 'furgone')); v.append((cartoon('end.wav', 'auto'), 'auto'))
    VOICES[si] = v; return v

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x):  # 0->1 con rimbalzo
    x = max(0, min(1, x)); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1
def typed(txt, k):
    chars = list(txt); n = int(len(chars) * max(0, min(1, k))); return ''.join(chars[:n])

def figs_html(chars, t, speaking, sc):
    out = ''
    for i, (c, mood) in enumerate(chars):
        talk = speaking and i == 0
        m = mood
        if talk and int(t * 7) % 2 == 0 and mood not in ('cool',):
            m = 'wow' if mood != 'wow' else 'laugh'
        pose = 'up' if (talk and int(t * 3) % 2 == 0) else ('point' if talk else 'down')
        bob = (abs(math.sin(t * 9)) * 26 if talk else math.sin(t * 3 + i) * 6)
        rot = math.sin(t * 9) * 4 if talk else 0
        svg = FP.CHAR[c](m, pose, sc)
        out += (f'<div class="fig" style="transform:translateY({-bob:.1f}px) rotate({rot:.1f}deg)">{svg}'
                f'<div class="tag" style="background:{FP.TAG[c][0]}">{FP.TAG[c][1]}</div></div>')
    return out

def frame_html(si, t, scenes):
    title, panels = RAW[si]; tip = TIPS[si]
    top = f'<div class="top"><span class="kick">FUMETTO #{si+1}</span><span class="brand">😄 Le avventure di SmileFix</span></div>'
    for name, st, du, data in scenes:
        if st <= t < st + du:
            lt = t - st; break
    else:
        name, st, du, data = scenes[-1]; lt = t - st
    if name == 'title':
        s = pop(lt / .6)
        figs = figs_html([('moto', 'laugh'), ('auto', 'smile'), ('furgone', 'wink')], lt, False, 1.0)
        return (top + f'<h1 style="top:560px;font-size:118px;transform:scale({s:.3f});transform-origin:0 50%">{title}</h1>'
                f'<div class="figs" style="bottom:{220 - 160 * (1 - ease(lt / .8)):.0f}px">{figs}</div>')
    if name == 'panel':
        chars, line, bg, vl = data
        x = (1 - ease(lt / .35)) * 1100
        chars, line, bg, vl = data
        b = pop((lt - .3) / .4)
        k = (lt - .55) / vl
        speaking = 0 < k < 1.0
        sc = 3.0 if len(chars) == 1 else 1.55
        small = f'<h1 style="top:150px;font-size:58px">{title.replace("<br>", " ")}</h1>'
        return (top + small + f'<div class="panel" style="background:{bg};transform:translateX({x:.0f}px)">'
                f'<div class="bubble" style="transform:scale({b:.3f})">{typed(line, k)}&#8203;</div>'
                f'<div class="figs">{figs_html(chars, lt, speaking, sc)}</div></div>')
    if name == 'tip':
        s = pop(lt / .5)
        return (top + f'<h1 style="top:330px;font-size:96px">Il consiglio 💡</h1>'
                f'<div class="card" style="top:560px;background:#FFE04D;font-size:62px;line-height:1.22;transform:scale({s:.3f})">{typed(tip, (lt - .6) / data)}&#8203;</div>'
                f'<div class="figs" style="bottom:120px">{figs_html([("furgone", "smile"), ("auto", "wink")], lt, .6 < lt < .6 + data, 1.2)}</div>')
    # finale
    s = pop(lt / .5)
    return (f'<h1 style="top:280px;font-size:92px;text-align:center;transform:scale({s:.3f})">Prima di comprare,<br><span style="background:#FFE04D;padding:0 16px;border-radius:14px">controlla</span> 🔎</h1>'
            f'<div class="figs" style="bottom:620px">{figs_html([("moto", "laugh"), ("auto", "laugh"), ("furgone", "laugh")], lt * 1.5, True, 1.05)}</div>'
            f'<div class="card" style="top:1420px;background:#fff;text-align:center;font-size:64px;font-weight:900">smilefixbroker.com</div>'
            f'<div class="cnt">Iscriviti per la prossima avventura 😄</div>')

def timeline(si):
    V = voices(si); sc = [('title', 0.0, 2.2, None)]; t = 2.2; pops = []; vo = []
    for k, (chars, line, bg) in enumerate(RAW[si][1]):
        vl = len(V[k][0]) / SR; du = .55 + vl + .75
        sc.append(('panel', t, du, (chars, line, bg, vl))); pops.append(t + .3); vo.append((t + .55, V[k][0])); t += du
    vl = len(V[4][0]) / SR; du = .6 + vl + 1.1
    sc.append(('tip', t, du, vl)); pops.append(t); vo.append((t + .6, V[4][0])); t += du
    vl = len(V[5][0]) / SR; du = max(2.8, .5 + vl + 1.6)
    sc.append(('end', t, du, None)); vo.append((t + .5, V[5][0])); t += du
    return sc, t, (pops, vo)

def sfx_pop():
    L = int(.12 * SR); tt = np.arange(L) / SR
    f = 500 + 900 * tt / tt[-1]
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30)

def jingle():
    J = np.zeros(int(1.2 * SR))
    for k, n in enumerate((84, 88, 91, 96)):
        L = int(.9 * SR); tt = np.arange(L) / SR; f = 440 * 2 ** ((n - 69) / 12)
        s = (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt * 6)) * np.exp(-tt * 4.5) * (1 - np.exp(-tt * 800))
        o = int(k * .11 * SR); e = min(len(J), o + L); J[o:e] += s[:e - o]
    return J / np.max(np.abs(J))

def audio(si, total, pv, path):
    pops, vo = pv
    N = int(total * SR); vid = f'fumetto{si+1}'; h = int(hashlib.sha256(vid.encode()).hexdigest(), 16)
    mu = MG.render(GEN[si], total + .05, seed=h % 2**31, key=(h % 7) - 3, drop_at=.45)[:N]
    if len(mu) < N: mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))
    mu = mu / (np.max(np.abs(mu)) + 1e-9) * .42
    env = np.ones(N)
    for st, x in vo:
        o = int(st * SR); e = min(N, o + len(x)); a = max(0, o - int(.15 * SR)); z = min(N, e + int(.25 * SR)); env[a:z] = .3
    env = np.convolve(env, np.ones(2205) / 2205, mode='same'); mu *= env[:, None]
    for st, x in vo:
        o = int(st * SR); e = min(N, o + len(x)); mu[o:e] += (x[:e - o] * .9)[:, None]
    P = sfx_pop()
    for p in pops:
        o = int(p * SR); e = min(N, o + len(P)); mu[o:e] += (P[:e - o] * .35)[:, None]
    J = jingle(); js = N - len(J) - int(.2 * SR)
    mu[js:] *= np.linspace(1, .3, N - js)[:, None]; mu[js:js + len(J)] += (J * .55)[:, None]
    mu[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; mu[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]
    mu /= max(1.0, np.max(np.abs(mu)) / .95)
    sf.write(path, mu, SR)

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
    pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body></body></html>')
    for si in range(len(RAW)):
        if ONLY and si + 1 not in ONLY: continue
        scenes, total, pops = timeline(si)
        wav = OUT / f'fumetto_{si+1:02d}.wav'; audio(si, total, pops, wav)
        mp4 = OUT / f'yt_fumetto_{si+1:02d}.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
                               '-i', str(wav), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '20',
                               '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(mp4)], stdin=subprocess.PIPE)
        for fi in range(int(total * FPS)):
            pg.evaluate('h => document.body.innerHTML = h', frame_html(si, fi / FPS, scenes))
            ff.stdin.write(pg.screenshot(type='jpeg', quality=88))
        ff.stdin.close(); ff.wait(); wav.unlink()
        print(mp4, f'{total:.1f}s', GEN[si], flush=True)
    b.close()
