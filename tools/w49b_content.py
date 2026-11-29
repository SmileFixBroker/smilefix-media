# Video TikTok aggiuntivi per giovedì 3/12 (richiesta di Enea del 29/11): riusa testi/costanti del w49.
import importlib.util
_s = importlib.util.spec_from_file_location("w49", "/home/claude/smilefix-media/tools/w49_content.py"); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('_')})
IG = FB = PIN = TG = ST = []
YT = []
TT = [
 ("t21", "C", [("hook", "Prima di pagare", "La visura <em>PRA</em>"),
               ("list", "Con la sola targa vedi", ["Intestatario", "Fermi amministrativi", "Ipoteche", "Passaggi precedenti"]),
               ("big", "Se c'è un fermo", "Stop", "prima si risolve, poi si paga")],
  "Visura PRA: il controllo prima di pagare 🧾"),
 ("t22", "D", [("hook", "Mini Cooper S o Peugeot?", "1.6 THP: <em>serie 2006-2012</em>"),
               ("defect", "1.6 THP", "Mini Cooper S · Peugeot · Citroën", "Tenditore catena e consumo olio", "Dal 2013 tenditore aggiornato"),
               ("list", "Prima di comprare", ["Avvio a freddo: rumori?", "Livello dell'olio", "Fatture della distribuzione"])],
  "1.6 THP usato: cosa controllare 🔍 Fonti: BusinessOnline, Autoblog"),
 ("t23", "L", [("cine", "v4", "Nuovo · Guide da tasca", "Comprare<br><em>all'asta</em>"),
               ("book", 4, "Comprare all'asta", ["Leggere il lotto", "Calcolare il prezzo massimo", "Niente costi a sorpresa"]),
               ("big", "Vol. 4", "Nuovo", "Kindle e cartaceo · link in bio")],
  "📕 Vol. 4: Comprare all'asta. Link in bio"),
 ("t24", "A", [("hook", "3 occasioni dall'asta", "Tre età, <em>tre prezzi</em>"),
               ("list", "Potremmo portartela a casa con", ["Duster 2023 · circa 12.000 €", "Sandero 2021 · circa 8.100 €", "i10 2017 · circa 8.000 €"]),
               ("big", "Chiavi in mano", "Servizio incluso", "L'esito dell'asta non è garantito")],
  "3 occasioni dall'asta, 3 età diverse 🔨 Quale sceglieresti?"),
]
