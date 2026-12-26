import sys, pathlib, importlib.util
sys.argv = ['x', '/home/claude/smilefix-media/w53']
s = importlib.util.spec_from_file_location('F', pathlib.Path(__file__).parent / 'make_fumetti_pin.py'); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
p = F.panel
# w53: palette pannelli nuova (menta, pesca, lavanda, cielo) e sfondo a righe al posto dei pois (grafica diversa dalla w52)
M, PE, L, SK = '#CDF3E4', '#FFDCC2', '#E5DBFF', '#D2E8FF'
S = [
 ("Gomme quasi nuove?<br>Leggi il DOT!", "W53 · 1", [
   p([('auto', 'cool', 'up')], "Gomme invernali con il battistrada alto: come nuove! 😎", 0, M),
   p([('furgone', 'wow', 'down'), ('auto', 'smile', 'down')], "Hai letto le ultime 4 cifre dopo DOT?", 0, SK),
   p([('auto', 'worried', 'down')], "0318… è il mio numero fortunato? 🍀", 0, PE),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "È l'anno: gomme del 2018! 😂", 0, L)],
  "Le ultime 4 cifre del codice DOT sono settimana e anno di produzione: 0318 = terza settimana del 2018."),
 ("Batteria al freddo?<br>Prova a motore freddo", "W53 · 2", [
   p([('moto', 'cool', 'up')], "Vado a vedere un'usata: il venditore me l'ha già scaldata, che gentile! 🔥", 0, SK),
   p([('furgone', 'wow', 'down'), ('moto', 'smile', 'down')], "Gentile… o furbo? Chiedi di trovarla a motore freddo!", 0, M),
   p([('auto', 'wow', 'down')], "A zero gradi la batteria perde un quinto della capacità ❄️", 0, L),
   p([('moto', 'laugh', 'point'), ('furgone', 'smile', 'up')], "Allora la prossima volta la sveglio io! 😂", 0, PE)],
  "D'inverno la batteria perde capacità: prova sempre l'avviamento a motore freddo prima di comprare."),
 ("Riscaldamento?<br>Al massimo!", "W53 · 3", [
   p([('auto', 'cool', 'up')], "Prova su strada con la radio a tutto volume! 🎶", 0, PE),
   p([('furgone', 'smile', 'down'), ('auto', 'smile', 'down')], "Meglio il riscaldamento al massimo per 5 minuti.", 0, M),
   p([('auto', 'worried', 'down')], "Il vetro non si sbrina… e c'è odore dolciastro 🤔", 0, SK),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Domanda sul radiatore in arrivo! 😂", 0, L)],
  "Riscaldamento al massimo durante la prova: sbrinamento, lunotto, tergicristalli e odori dicono molto."),
 ("Capodanno?<br>Chi guida non beve", "W53 · 4", [
   p([('moto', 'cool', 'up')], "Un brindisi e poi guido io! 🥂", 0, L),
   p([('furgone', 'wow', 'down'), ('moto', 'smile', 'down')], "Limite 0,5 g/l, e per i neopatentati zero!", 0, PE),
   p([('auto', 'smile', 'down')], "Io ho deciso: stasera faccio l'autista 🚗", 0, M),
   p([('moto', 'laugh', 'point'), ('auto', 'smile', 'up')], "Allora a te il brindisi analcolico! 😂", 0, SK)],
  "Limite 0,5 g/l, zero alcol per i neopatentati nei primi tre anni (art. 186 CdS). Decidete prima chi guida."),
 ("2027 nuovo?<br>Segna le scadenze!", "W53 · 5", [
   p([('auto', 'cool', 'up')], "Anno nuovo, propositi nuovi: palestra! 💪", 0, M),
   p([('furgone', 'smile', 'down'), ('auto', 'smile', 'down')], "E revisione, bollo, assicurazione e tagliando?", 0, L),
   p([('auto', 'worried', 'down')], "Ehm… quelle erano nei propositi dell'anno scorso 😅", 0, SK),
   p([('moto', 'laugh', 'point'), ('auto', 'worried', 'down')], "Quattro promemoria sul telefono e via! 😂", 0, PE)],
  "Inizio anno: segna in calendario revisione, bollo, assicurazione e tagliando. Cinque minuti col libretto."),
]
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
    for i, (t, k, pans, tip) in enumerate(S, 1):
        h = F.strip(t, k, pans, tip).replace('background-image:radial-gradient(rgba(22,40,58,.12) 1.6px,transparent 1.6px);background-size:24px 24px',
                                              'background-image:repeating-linear-gradient(135deg,rgba(22,40,58,.07) 0 14px,transparent 14px 28px)').replace('#FFF6DC', '#EAF6FF')
        pg.set_content(h); pg.wait_for_timeout(150)
        pg.screenshot(path=f'/home/claude/smilefix-media/w53/pin_fumetto_w53_{i}.jpg', type='jpeg', quality=90)
    b.close()
print('ok')
