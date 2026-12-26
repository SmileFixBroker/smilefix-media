import importlib.util, pathlib, subprocess
s = importlib.util.spec_from_file_location('e4', '/home/claude/smilefix-media/tools/cartoon_ep04.py'); E = importlib.util.module_from_spec(s); s.loader.exec_module(E)
V = [E.CG.cartoon_voice(fl, w) for w, fl, _ in E.LINES] + [E.CG.cartoon_voice('end.wav', 'auto')]
tl, total = E.timeline(V)
orig = E.CG.MG.render
D = pathlib.Path('/home/claude/smilefix-media/w53v'); SRC = D / 'garage_ep04_3d.mp4'
for name, genre, key in (('yt', 'synthwave', 4), ('ig', 'dembow', -1), ('fb', 'acustico', 1)):
    E.CG.MG.render = lambda g, sec, seed=0, key_=key, drop_at=.35, **kw: orig(genre, sec, seed=seed + len(name), key=key_, drop_at=drop_at)
    E.OUT = D / f'garage_ep04_{name}.mp4'
    wav = E.build_audio(V, tl, total)
    vf = ['-vf', 'crop=1080:1350:0:285'] if name == 'fb' else []
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(SRC), '-i', str(wav), '-map', '0:v', '-map', '1:a', *vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(E.OUT)], check=True)
    wav.unlink(); print(E.OUT)
