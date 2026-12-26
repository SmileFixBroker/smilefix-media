# Video SENZA VOCE (dal w49): fotogrammi + movimento lento (Ken Burns) + dissolvenze + musica originale 110-124 BPM
# con "drop" sul gancio e jingle di chiusura di 1 s sempre uguale (ancora sonora del brand).
# Uso: python3 build_w49_videos.py w49 [id ...]
import subprocess, sys, json, pathlib, importlib.util, numpy as np, soundfile as sf
from scipy import signal
WK = sys.argv[1]
spec = importlib.util.spec_from_file_location("c", f"/home/claude/smilefix-media/tools/{WK}_content.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
D = pathlib.Path(f'/home/claude/smilefix-media/{WK}v'); FR = D / 'frames'; TMP = D / '_tmp'; TMP.mkdir(exist_ok=True); CL = pathlib.Path('/home/claude/smilefix-media/clips')
MAN = json.load(open(D / 'manifest.json')); SR = 44100; FPS = 30; XF = 0.35; CTA = 3.0
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)

import hashlib
# MUSICA PERSONALIZZATA (Enea 29/11): ogni video ha una traccia unica, derivata dal suo id, con il carattere della rubrica.
#  C consigli = amichevole/maggiore, ritmo pop · D difetti = tensione/minore, basso pulsante · L libri = caldo/maggiore7, campanelle
#  A aste = energico/minore epico, cassa dritta e build. Sempre: riser + "drop" sul gancio (0,45 s), alzata prima della CTA, jingle uguale (ancora del brand).
MOOD = {'C': dict(bpm=(110, 118), modes=['maj', 'mix'], kicks=['four', 'pop'], leads=['pluck', 'bell']),
        'D': dict(bpm=(112, 120), modes=['min', 'phr'], kicks=['half', 'four'], leads=['saw', 'square']),
        'L': dict(bpm=(108, 116), modes=['maj7', 'dor'], kicks=['pop', 'half'], leads=['bell', 'pluck']),
        'A': dict(bpm=(118, 126), modes=['min', 'dor'], kicks=['four', 'trap'], leads=['saw', 'square'])}
SCALES = {'maj': [0, 2, 4, 5, 7, 9, 11], 'mix': [0, 2, 4, 5, 7, 9, 10], 'min': [0, 2, 3, 5, 7, 8, 10], 'phr': [0, 1, 3, 5, 7, 8, 10],
          'maj7': [0, 2, 4, 5, 7, 9, 11], 'dor': [0, 2, 3, 5, 7, 9, 10]}
PROGS = [[0, 4, 5, 3], [0, 5, 3, 4], [5, 3, 0, 4], [0, 3, 4, 4], [0, 5, 1, 4], [0, 2, 5, 4], [5, 4, 3, 4], [0, 6, 5, 4]]

def track_params(vid, rub):
    h = int(hashlib.sha256(vid.encode()).hexdigest(), 16); rng = np.random.default_rng(h % 2**32)
    m = MOOD.get(rub, MOOD['C'])
    return dict(rng=rng, bpm=int(rng.integers(m['bpm'][0], m['bpm'][1] + 1)), key=48 + int(rng.integers(0, 12)), mode=m['modes'][int(rng.integers(0, 2))],
                prog=PROGS[int(rng.integers(0, len(PROGS)))], kick=m['kicks'][int(rng.integers(0, 2))], lead=m['leads'][int(rng.integers(0, 2))],
                motif=[int(x) for x in rng.integers(0, 7, 8)], rhythm=[int(x) for x in rng.integers(0, 2, 8)], swing=float(rng.uniform(0, .08)))

def music(N, vid, rub, drop_at, cta_at):
    P = track_params(vid, rub); rng = P['rng']; bpm = P['bpm']; nb = int(60 / bpm * SR); bar = 4 * nb; m = np.zeros(N)
    sc = SCALES[P['mode']]
    def deg(d, octv=0): return P['key'] + sc[d % 7] + 12 * (d // 7) + 12 * octv
    def add(s, sig, g=1.0):
        if s >= N or s < 0: return
        e = min(N, s + len(sig)); m[s:e] += g * sig[:e - s]
    t = lambda L: np.arange(L) / SR
    L = int(.30 * SR); tt = t(L); KICK = np.sin(2 * np.pi * np.cumsum((120 + 40 * rng.random()) * np.exp(-tt * 22) + 46) / SR) * np.exp(-tt * 10)
    L = int(.05 * SR); HAT = signal.lfilter(*signal.butter(2, (7000 + 3000 * rng.random()) / (SR / 2), 'high'), rng.standard_normal(L)) * np.exp(-t(L) * 70)
    L = int(.18 * SR); CLAP = signal.lfilter(*signal.butter(2, [800 / (SR / 2), 4200 / (SR / 2)], 'band'), rng.standard_normal(L)) * np.exp(-t(L) * 20)
    def voice(f, L, kind):
        tt = t(L); env = np.exp(-tt * (6 if kind != 'bell' else 3.5)) * (1 - np.exp(-tt * 400))
        if kind == 'saw': w = signal.sawtooth(2 * np.pi * f * tt) * .6 + np.sin(2 * np.pi * f * 1.005 * tt) * .5
        elif kind == 'square': w = signal.square(2 * np.pi * f * tt) * .35 + np.sin(2 * np.pi * f * tt) * .5
        elif kind == 'bell': w = np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt * 5)
        else: w = signal.sawtooth(2 * np.pi * f * tt) * .5 + np.sin(2 * np.pi * f * tt)
        return w * env
    d0 = int(drop_at * SR); c0 = int(cta_at * SR)
    if d0 > 0:  # riser che porta al gancio
        r = rng.standard_normal(d0) * np.linspace(0, 1, d0) ** 2
        add(0, signal.lfilter(*signal.butter(2, 2500 / (SR / 2), 'high'), r), 0.25)
    sw = int(P['swing'] * nb)
    for b in range((N - d0) // bar + 1):
        st = d0 + b * bar; root = P['prog'][b % 4]; pre_cta = c0 - bar <= st < c0
        for i in range(4):
            if P['kick'] in ('four', 'pop', 'trap') or i in (0, 2): add(st + i * nb, KICK, 0.9)
            if P['kick'] == 'pop' and i == 3: add(st + i * nb + nb // 2, KICK, 0.6)
            if i in (1, 3): add(st + i * nb, CLAP, 0.35)
            hats = 4 if P['kick'] == 'trap' else 2
            for h in range(hats): add(st + i * nb + h * nb // hats + (sw if h % 2 else 0), HAT, 0.22 if h % 2 else 0.15)
        for k, pos in enumerate((0, 0.75, 1.5, 2.5, 3.0, 3.5)):  # basso
            L = int(.42 * nb); tt = t(L); f = mtof(deg(root, -1))
            add(st + int(pos * nb), np.sin(2 * np.pi * f * tt) * np.exp(-tt * 5) * (1 - np.exp(-tt * 300)), 0.55)
        for pos in (0, 1.5, 2.0, 3.0):  # accordi
            ch = sum(voice(mtof(deg(root + q, 1)), int(.8 * nb), 'pluck' if P['lead'] != 'bell' else 'bell') for q in (0, 2, 4, 6 if P['mode'] == 'maj7' else 4))
            add(st + int(pos * nb), ch / 4, 0.26)
        if b % 2 == 1 or pre_cta:  # motivo melodico (gancio che si ricorda), più presente prima della CTA
            for j, dgr in enumerate(P['motif']):
                if not P['rhythm'][j] and j % 2: continue
                add(st + j * nb // 2, voice(mtof(deg(root + dgr, 2)), int(.45 * nb), P['lead']), 0.20 if not pre_cta else 0.28)
    m = signal.lfilter(*signal.butter(2, 11000 / (SR / 2), 'low'), m)
    return m / (np.max(np.abs(m)) + 1e-9)

def jingle():
    # ancora sonora: 4 note di campanella (Do-Mi-Sol-Do), uguale in tutti i video, 1 s
    J = np.zeros(int(1.2 * SR))
    for k, n in enumerate((84, 88, 91, 96)):
        L = int(.9 * SR); tt = np.arange(L) / SR; f = mtof(n)
        s = (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt * 6)) * np.exp(-tt * 4.5) * (1 - np.exp(-tt * 800))
        o = int(k * .11 * SR); e = min(len(J), o + L); J[o:e] += s[:e - o]
    return J / np.max(np.abs(J))

def scene_clip(vid, si, frames):
    out = TMP / f'{vid}_{si}.mp4'; cine = frames[0][2]
    if cine:  # clip AI reale + overlay grafico trasparente
        name, start = cine.split(':'); p, dur, _ = frames[0]
        fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=contrast=1.06:saturation=1.08,"
              "vignette=PI/6[b];[1:v]format=rgba[o];[b][o]overlay=0:0,format=yuv420p[v]")
        subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-ss', start, '-t', f'{dur:.2f}', '-i', str(CL / f'{name}.mp4'), '-loop', '1', '-t', f'{dur:.2f}', '-i', p,
                        '-filter_complex', fc, '-map', '[v]', '-an', '-t', f'{dur:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-r', str(FPS), str(out)], check=True)
        return out, dur
    lst = TMP / f'{vid}_{si}.txt'
    with open(lst, 'w') as f:
        for p, d, _ in frames: f.write(f"file '{p}'\nduration {d}\n")
        f.write(f"file '{frames[-1][0]}'\n")
    dur = sum(d for _, d, _ in frames)
    rate, zmax = (0.0011, 1.12) if cine else (0.0005, 1.05)
    vf = (f"fps={FPS},scale=1080:1920,zoompan=z='min(zoom+{rate},{zmax})':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":s=1080x1920:fps={FPS}" + (",vignette=PI/5" if cine else "") + ",format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-vf', vf,
                    '-t', f'{dur:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', str(FPS), str(out)], check=True)
    return out, dur

def build(vid, k):
    seq = MAN[vid]; scenes = {}
    for si, p, d, cine in seq: scenes.setdefault(si, []).append((p, d, cine))
    clips = [scene_clip(vid, si, fr) for si, fr in sorted(scenes.items())]
    clips.append(scene_clip(vid, 99, [(str(FR / f'cta_{vid[0]}.jpg'), CTA, '')]))
    # lunghezza totale con dissolvenze
    durs = [d for _, d in clips]; total = sum(durs) - XF * (len(durs) - 1)
    N = int(total * SR)
    mu = genre_music(N, vid, cta_at=total - CTA) * 0.55
    J = jingle(); js = N - len(J) - int(.15 * SR)
    mu[js:] *= np.linspace(1, 0.25, N - js)[:, None]       # la musica si apre al jingle
    mix = mu.copy(); mix[js:js + len(J)] += (J * 0.6)[:, None]
    mix[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; mix[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]
    mix /= max(1.0, np.max(np.abs(mix)) / 0.95)
    wav = TMP / f'{vid}.wav'; sf.write(wav, mix, SR)
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error']
    for c, _ in clips: cmd += ['-i', str(c)]
    cmd += ['-i', str(wav)]; filt = []; last = '[0:v]'; off = 0
    for i in range(1, len(clips)):
        off += durs[i - 1] - XF; lab = f'[v{i}]'
        filt.append(f'{last}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.2f}{lab}'); last = lab
    filt.append(f'{last}format=yuv420p[vout]')
    cmd += ['-filter_complex', ';'.join(filt), '-map', '[vout]', '-map', f'{len(clips)}:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
            '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-t', f'{total:.2f}', '-movflags', '+faststart', str(D / f'{vid}.mp4')]
    subprocess.run(cmd, check=True)
    return round(total, 1)

RUB = {v[0]: v[1] for v in C.TT + C.YT}

# GENERI MUSICALI (Enea 29/11): pop, rock, metal, funk, epico, lo-fi, reggaeton, synthwave, acustico, trap, tropical,
# scelti in base a rubrica e pubblico del social; mai lo stesso genere due volte di fila sullo stesso social.
import sys as _sys; _sys.path.insert(0, '/home/claude/smilefix-media/tools'); import music_genres as MG
GEN_TT = {'A': ['epico', 'rock', 'funk', 'synthwave', 'trap'], 'D': ['metal', 'rock', 'trap', 'epico', 'synthwave'],
          'L': ['pop', 'tropical', 'acustico', 'funk', 'dembow'], 'C': ['pop', 'dembow', 'funk', 'tropical', 'trap', 'synthwave']}
GEN_YT = {'A': ['epico', 'rock', 'synthwave', 'funk'], 'D': ['rock', 'epico', 'metal', 'lofi'],
          'L': ['acustico', 'pop', 'lofi', 'tropical'], 'C': ['pop', 'acustico', 'lofi', 'funk', 'rock']}
def assign_genres(videos):
    out, used, last = {}, {}, {}
    for v in sorted(videos, key=lambda x: (x[0][0], int(''.join(ch for ch in x[0][1:] if ch.isdigit()) or 0), x[0])):
        vid, rub = v[0], v[1]; plat = vid[0]; pool = (GEN_TT if plat == 't' else GEN_YT).get(rub, GEN_TT['C'])
        cand = [g for g in pool if g != last.get(plat)] or pool
        h = int(hashlib.sha256(vid.encode()).hexdigest(), 16)
        g = min(cand, key=lambda g: (used.get((plat, g), 0), (h >> (pool.index(g) * 3)) % 7))
        out[vid] = g; used[(plat, g)] = used.get((plat, g), 0) + 1; last[plat] = g
    return out
def genre_music(N, vid, cta_at):
    g = GENRE[vid]; h = int(hashlib.sha256(vid.encode()).hexdigest(), 16)
    x = MG.render(g, N / SR + 0.05, seed=h % 2**31, key=(h % 7) - 3, drop_at=0.45)[:N]   # stereo, colonna sonora
    if len(x) < N: x = np.pad(x, ((0, N - len(x)), (0, 0)))
    return x / (np.max(np.abs(x)) + 1e-9)
def hp_rise(rng, L):
    r = rng.standard_normal(L) * np.linspace(0, 1, L) ** 2
    return signal.lfilter(*signal.butter(2, 2500 / (SR / 2), 'high'), r)
GENRE = assign_genres(C.TT + C.YT)
print('generi:', GENRE, flush=True)
only = sys.argv[2:]
for k, v in enumerate(C.TT + C.YT):
    if only and v[0] not in only: continue
    print(v[0], build(v[0], k), flush=True)
