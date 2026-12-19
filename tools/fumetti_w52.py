import sys, pathlib, importlib.util
sys.argv = ['x', '/home/claude/smilefix-media/w52']
s = importlib.util.spec_from_file_location('F', pathlib.Path(__file__).parent / 'make_fumetti_pin.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
p = F.panel; Y, B, R, G = F.Y, F.B, F.R, F.G
S = [
 ("Richiamo ignorato?<br>Occhio allo stop!", "W52 · 1", [
   p([('auto', 'cool', 'up')], "Il richiamo? Ci penso l'anno prossimo 😎", 0, Y),
   p([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "Dal 14 dicembre dopo 24 mesi scatta la multa!", 0, B),
   p([('auto', 'worried', 'down')], "Multa? Ma io sono solo un po' distratta… 😅", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Distratta e pure ferma in garage! 😂", 0, G)],
  "Con marca e numero di telaio verifichi gratis se c'è un richiamo aperto: la riparazione è a carico della casa."),
 ("Telaio sul libretto?<br>Campo E!", "W52 · 2", [
   p([('moto', 'cool', 'up')], "Per controllare i richiami serve la targa, no? 🏍️", 0, Y),
   p([('furgone', 'smile', 'down'), ('moto', 'wow', 'down')], "Serve il telaio: è sul libretto, campo E.", 0, B),
   p([('auto', 'wow', 'down')], "Io pensavo che E stesse per Eleganza! 💅", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "E per Evitare la multa! 😂", 0, G)],
  "Il numero di telaio è nel campo E del libretto: con quello e la marca controlli i richiami in due minuti."),
 ("Si parte per le feste?<br>Prima i controlli", "W52 · 3", [
   p([('auto', 'cool', 'up')], "Valigie, regali, panettone: pronta per il viaggio! 🎄", 0, Y),
   p([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "E le gomme? Le hai controllate a freddo?", 0, B),
   p([('auto', 'worried', 'down')], "A freddo? Io a freddo non mi controllo nemmeno lo specchietto! 🥶", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Allora porta anche le catene, Specchietta! 😂", 0, G)],
  "Prima del viaggio: pressione gomme a freddo, lavavetri antigelo, spazzole, luci e catene a bordo."),
 ("Parabrezza ghiacciato?<br>Niente acqua calda!", "W52 · 4", [
   p([('moto', 'cool', 'up')], "Ghiaccio sul vetro? Un secchio d'acqua bollente e via! 🔥", 0, Y),
   p([('furgone', 'wow', 'down'), ('moto', 'smile', 'down')], "Fermo! Così il vetro si crepa!", 0, B),
   p([('auto', 'wow', 'down')], "Meglio aria calda e un po' di pazienza ☕", 0, R),
   p([('moto', 'laugh', 'point'), ('furgone', 'smile', 'up')], "Pazienza? Non so neanche dove si compra! 😂", 0, G)],
  "Mai acqua calda sul parabrezza ghiacciato: raschietto di plastica e aria calda sul vetro."),
 ("Elettrica usata?<br>Chiedi il SoH!", "W52 · 5", [
   p([('auto', 'cool', 'up')], "Elettrica usata con pochi km: batteria perfetta! ⚡", 0, Y),
   p([('furgone', 'smile', 'down'), ('auto', 'smile', 'down')], "Pochi km non vuol dire batteria sana. Chiedi il SoH!", 0, B),
   p([('auto', 'worried', 'down')], "SoH? Sembra il nome di un cagnolino 🐶", 0, R),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "È lo stato di salute della batteria: va misurato! 😂", 0, G)],
  "Su un'elettrica usata chiedi il certificato SoH (stato di salute della batteria): età e km da soli non bastano."),
]
F.STRIPS = S
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
    for i, (t, k, pans, tip) in enumerate(S, 1):
        pg.set_content(F.strip(t, k, pans, tip)); pg.wait_for_timeout(150)
        pg.screenshot(path=f'/home/claude/smilefix-media/w52/pin_fumetto_w52_{i}.jpg', type='jpeg', quality=90)
    b.close()
print('ok')
