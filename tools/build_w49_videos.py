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

def music(N, seed, bpm, drop_at):
    rng = np.random.default_rng(seed); nb = int(60 / bpm * SR); bar = 4 * nb; m = np.zeros(N)
    progs = [[57, 53, 60, 55], [50, 58, 53, 57], [52, 48, 55, 50], [55, 52, 48, 50]]
    roots = progs[seed % 4]; qual = [[0, 3, 7, 10], [0, 4, 7, 11], [0, 3, 7, 10], [0, 4, 7, 9]]
    def add(s, sig, g=1.0):
        if s >= N: return
        e = min(N, s + len(sig)); m[s:e] += g * sig[:e - s]
    t = lambda L: np.arange(L) / SR
    L = int(.30 * SR); tt = t(L); KICK = np.sin(2 * np.pi * np.cumsum(140 * np.exp(-tt * 22) + 48) / SR) * np.exp(-tt * 10)
    L = int(.05 * SR); HAT = signal.lfilter(*signal.butter(2, 8000 / (SR / 2), 'high'), rng.standard_normal(L)) * np.exp(-t(L) * 70)
    L = int(.18 * SR); CLAP = signal.lfilter(*signal.butter(2, [900 / (SR / 2), 4000 / (SR / 2)], 'band'), rng.standard_normal(L)) * np.exp(-t(L) * 22)
    def pluck(f, L):
        tt = t(L); return (signal.sawtooth(2 * np.pi * f * tt) * 0.5 + np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 7) * (1 - np.exp(-tt * 400))
    d0 = int(drop_at * SR)
    # riser prima del drop (rumore filtrato che sale) -> il gancio dei primi 2 s "esplode" sul ritmo
    if d0 > 0:
        r = rng.standard_normal(d0) * np.linspace(0, 1, d0) ** 2
        add(0, signal.lfilter(*signal.butter(2, 3000 / (SR / 2), 'high'), r), 0.25)
    for b in range((N - d0) // bar + 1):
        st = d0 + b * bar; root = roots[b % 4]
        for i in range(4):
            add(st + i * nb, KICK, 0.9)
            add(st + i * nb + nb // 2, HAT, 0.25)
            if i in (1, 3): add(st + i * nb, CLAP, 0.35)
        for pos in (0, 0.75, 1.5, 2.5, 3.0, 3.5):  # basso sincopato
            L = int(.42 * nb); tt = t(L); f = mtof(root - 12)
            add(st + int(pos * nb), np.sin(2 * np.pi * f * tt) * np.exp(-tt * 5) * (1 - np.exp(-tt * 300)), 0.55)
        for k, pos in enumerate((0, 1.5, 2.0, 3.0)):  # accordi "pluck"
            ch = sum(pluck(mtof(root + 12 + q), int(.8 * nb)) for q in qual[seed % 4])
            add(st + int(pos * nb), ch / 4, 0.32)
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
    clips.append(scene_clip(vid, 99, [(str(FR / 'cta.jpg'), CTA, '')]))
    # lunghezza totale con dissolvenze
    durs = [d for _, d in clips]; total = sum(durs) - XF * (len(durs) - 1)
    N = int(total * SR); bpm = [112, 116, 120, 124][k % 4]
    mu = music(N, k, bpm, drop_at=0.45) * 0.55
    J = jingle(); js = N - len(J) - int(.15 * SR)
    mu[js:] *= np.linspace(1, 0.25, N - js)               # la musica si apre al jingle
    mix = mu.copy(); mix[js:js + len(J)] += J * 0.6
    mix[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR)); mix[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))
    mix /= max(1.0, np.max(np.abs(mix)) / 0.95)
    wav = TMP / f'{vid}.wav'; sf.write(wav, np.stack([mix, mix], 1), SR)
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

only = sys.argv[2:]
for k, v in enumerate(C.TT + C.YT):
    if only and v[0] not in only: continue
    print(v[0], build(v[0], k), flush=True)
