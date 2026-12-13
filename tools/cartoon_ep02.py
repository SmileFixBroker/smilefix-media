# Garage dei Sorrisi ep.2 (w51) SENZA VOCE: fumetti a schermo + musica/effetti; bocche animate su inviluppo sintetico.
import sys, pathlib, importlib.util, numpy as np
T = pathlib.Path(__file__).parent
s_ = importlib.util.spec_from_file_location('c3', T / 'cartoon3d.py'); C3 = importlib.util.module_from_spec(s_); s_.loader.exec_module(C3)
CG = C3.CG; SR = CG.SR
CG.LINES = [
    ('auto', '', "Guardate che splendore! Mai preso un colpo in vita mia 💅"),
    ('furgone', '', "Mai? E allora perché la tua portiera è più gialla del resto?"),
    ('auto', '', "Ehm… è il mio lato migliore! 😅"),
    ('moto', '', "Lato migliore… e stucco migliore! 😂"),
]
CG.EP_TITLE = 'Episodio 2 · Mai preso un colpo?'
CG.TIP = "Guarda il riflesso lungo la fiancata e le fughe tra i pannelli: una carrozzeria rifatta lascia sempre dei segni."
C3.OUT = pathlib.Path('/home/claude/smilefix-media/w51v/garage_ep02_3d.mp4')
def fake(sec, seed):
    n = int(sec * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    syl = np.clip(np.sin(2 * np.pi * (4.2 + r.random()) * t), 0, 1) ** 2
    return (syl * 0.11 * np.sin(2 * np.pi * 180 * t)).astype(float)
V = [fake(max(2.4, len(txt) / 13), k) for k, (_, _, txt) in enumerate(CG.LINES)] + [fake(len(CG.TIP) / 15 + 1, 9), fake(2.4, 10)]
CG.cartoon_voice = lambda f, w: None
orig_build = C3.build_audio
def build_audio(Vx, tl, total):  # musica ed effetti senza voci
    return orig_build([np.zeros_like(x) for x in Vx], tl, total)
C3.build_audio = build_audio
def main():
    import types
    src = C3.main.__code__
    # sostituisce la creazione di V dentro main con quella sintetica
    C3.CG.cartoon_voice = lambda f, w: None
    globals_ = C3.__dict__
    def patched():
        tl, total = CG.build_timeline(V)
        only = [float(x) for x in sys.argv[1:]]
        import http.server, threading, functools, subprocess, time
        from playwright.sync_api import sync_playwright
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8765), functools.partial(http.server.SimpleHTTPRequestHandler, directory='/home/claude/three3d'))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        wav = None if only else C3.build_audio(V, tl, total)
        with sync_playwright() as p:
            b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
            pg = b.new_page(viewport={'width': C3.W, 'height': C3.H}); pg.on('pageerror', lambda e: print('PE', e))
            pg.goto('http://127.0.0.1:8765/scene.html'); pg.wait_for_function('window.ready === true', timeout=60000); pg.wait_for_timeout(500)
            if only:
                for x in only:
                    pg.evaluate('s => setState(s)', C3.state(x, tl, V)); open(f'/tmp/c3_{x:.1f}.jpg', 'wb').write(pg.screenshot(type='jpeg', quality=88))
            else:
                ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(C3.FPS), '-i', '-', '-i', str(wav),
                                       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-shortest',
                                       '-movflags', '+faststart', str(C3.OUT)], stdin=subprocess.PIPE)
                t0 = time.time(); n = int(total * C3.FPS)
                for fi in range(n):
                    pg.evaluate('s => setState(s)', C3.state(fi / C3.FPS, tl, V)); ff.stdin.write(pg.screenshot(type='jpeg', quality=85))
                    if fi % 120 == 0: print(fi, n, f'{time.time()-t0:.0f}s', flush=True)
                ff.stdin.close(); ff.wait(); wav.unlink()
            b.close()
        srv.shutdown(); print(C3.OUT, f'{total:.1f}s')
    patched()
main()
