import sys, pathlib, importlib.util
sys.argv = ['x', '/home/claude/smilefix-media/w51']
s = importlib.util.spec_from_file_location('F', pathlib.Path(__file__).parent / 'make_fumetti_pin.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
p = F.panel; Y, B, R, G = F.Y, F.B, F.R, F.G
S = [
 ("Airbag Takata?<br>Prima il telaio!", "W51 · 1", [
   p([('auto', 'cool', 'up')], "Guarda che bella C3! Costa pochissimo 😍", 0, Y),
   p([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "Hai controllato il richiamo dell'airbag?", 0, B),
   p([('auto', 'worried', 'down')], "Richiamo? Pensavo fosse il clacson! 📯", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Telaio sul sito Citroën: due minuti e dormi tranquilla! 😂", 0, G)],
  "Su Citroën C3 (2009-2019) e DS3 verifica con il telaio che l'airbag Takata sia stato sostituito: in rete l'intervento è gratuito."),
 ("Cambio automatico?<br>Provalo da freddo!", "W51 · 2", [
   p([('moto', 'cool', 'up')], "Il venditore l'ha scaldata per mezz'ora, che gentile! 😎", 0, Y),
   p([('furgone', 'wow', 'down'), ('moto', 'smile', 'down')], "Gentile? Il cambio a freddo è quello che parla!", 0, B),
   p([('auto', 'worried', 'down')], "Io a freddo faccio strappi solo la mattina… 😅", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Appunto: provala in salita e nel traffico! 😂", 0, G)],
  "Sui cambi a doppia frizione cerca strappi in partenza, esitazioni in retro e cambiate lente a motore freddo."),
 ("Batteria stanca?<br>Si vede a freddo", "W51 · 3", [
   p([('auto', 'worried', 'down')], "Brrr… stamattina non mi sveglio proprio 🥶", 0, Y),
   p([('furgone', 'wow', 'down'), ('auto', 'worried', 'down')], "Non è sonno: è la batteria del 2017!", 0, B),
   p([('moto', 'laugh', 'point')], "Pure lei vuole il caffè prima di partire! ☕", 0, R),
   p([('furgone', 'smile', 'up'), ('auto', 'smile', 'up')], "Guarda la data sulla batteria e mettila nel prezzo! 😉", 0, G)],
  "Prova l'avviamento a motore freddo, accendi luci e ventola e guarda la data stampata sulla batteria."),
 ("Prima del bonifico<br>la visura!", "W51 · 4", [
   p([('auto', 'cool', 'up')], "Ho trovato l'affare: pago subito con un bonifico! 💸", 0, Y),
   p([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "A chi? Il nome sulla visura è lo stesso?", 0, B),
   p([('auto', 'worried', 'down')], "Ehm… si chiama \"Cugino di un amico\" 😅", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Allora la visura la facciamo prima, non dopo! 😂", 0, G)],
  "Visura PRA con la targa: intestatario, fermi e ipoteche. Il bonifico parte solo al passaggio di proprietà."),
]
F.STRIPS = S
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
    for i, (t, k, pans, tip) in enumerate(S, 1):
        pg.set_content(F.strip(t, k, pans, tip)); pg.wait_for_timeout(150)
        pg.screenshot(path=f'/home/claude/smilefix-media/w51/pin_fumetto_w51_{i}.jpg', type='jpeg', quality=90)
    b.close()
print('ok')
