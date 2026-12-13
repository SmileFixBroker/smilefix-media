import sys, pathlib, importlib.util
sys.argv = ['x', '/home/claude/smilefix-media/w51']
s = importlib.util.spec_from_file_location('F', pathlib.Path(__file__).parent / 'make_fumetti_pin.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
p = F.panel; Y, B, R, G = F.Y, F.B, F.R, F.G
F.STRIPS = [("Mai preso<br>un colpo?", "EPISODIO 2", [
   p([('auto', 'cool', 'up')], "Guardate che splendore! Mai preso un colpo in vita mia 💅", 0, Y),
   p([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "Mai? E allora perché la tua portiera è più gialla del resto?", 0, B),
   p([('auto', 'worried', 'down')], "Ehm… è il mio lato migliore! 😅", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Lato migliore… e stucco migliore! 😂", 0, G)],
  "Guarda il riflesso lungo la fiancata e le fughe tra i pannelli: una carrozzeria rifatta lascia sempre dei segni.")]
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
    t, k, pans, tip = F.STRIPS[0]; pg.set_content(F.strip(t, k, pans, tip)); pg.wait_for_timeout(150)
    pg.screenshot(path='/home/claude/smilefix-media/w51/pin_fumetto_ep02.jpg', type='jpeg', quality=90); b.close()
F.export_carousels('/tmp/fum_ep2')
import shutil
for j in range(1, 6): shutil.copy(f'/tmp/fum_ep2/ig_fumetto_01_{j}.jpg', f'/home/claude/smilefix-media/w51/ig_fumetto_ep02_{j}.jpg')
print('ok')
