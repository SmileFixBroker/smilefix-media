import json, datetime as dt
def utc(d, hm): return (dt.datetime.fromisoformat(f"{d}T{hm}:00") - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
G = "https://smilefixbroker.com/guide/"
F = '<p><em>SmileFix Broker · guide pratiche per comprare auto, moto e furgoni usati. Tutte le guide: <a href="https://smilefixbroker.com/guide/">smilefixbroker.com/guide</a></em></p>'
P = [
 ("tumblr", "2026-12-21", "Richiami auto: cosa cambia con l'Archivio 24 Mesi",
  "<p>Dal 14 dicembre 2026 è operativo l'<b>Archivio 24 Mesi</b> della Motorizzazione, previsto dall'art. 80-bis del Codice della Strada (circolare MIT 37683 del 2 dicembre 2026).</p>"
  "<p>Dentro finiscono i veicoli con un richiamo di sicurezza grave non eseguito dopo 24 mesi dall'avvio della campagna: per ora le campagne avviate dal 14 dicembre 2024. Chi circola con un veicolo in elenco rischia una multa da 173 a 694 euro e la sospensione dalla circolazione. La riparazione è gratuita, a carico del costruttore.</p>"
  "<p><b>Come verificare:</b> prendi il numero di telaio dal libretto (campo E) e controllalo con la marca sul sito richiami della casa o in officina autorizzata.</p>"
  f'<p>La guida completa: <a href="{G}richiami-auto-archivio-24-mesi.html">Richiami auto e Archivio 24 Mesi</a></p>' + F,
  "richiami auto,codice della strada,auto usate,sicurezza stradale,consigli auto"),
 ("tumblr", "2026-12-23", "Auto incidentata: come riconoscerla prima di firmare",
  "<p>Un'auto riparata bene non è un problema. Il problema è non saperlo prima di pagarla.</p>"
  "<p>Cinque controlli che chiunque può fare: il riflesso della luce lungo la fiancata, le fughe tra i pannelli (devono essere uguali a destra e a sinistra), le differenze di tinta tra parti vicine, le tracce di vernice su guarnizioni e plastiche, e le saldature o le viti rovinate sotto il cofano e nel bagagliaio.</p>"
  "<p>Se qualcosa non torna, la domanda giusta al venditore è semplice: che intervento è stato fatto, e c'è la fattura?</p>"
  f'<p>La guida passo per passo: <a href="{G}auto-incidentata-come-riconoscerla.html">Auto incidentata usata: 5 controlli</a></p>' + F,
  "auto usate,carrozzeria,auto incidentata,consigli auto,acquisto auto"),
 ("tumblr", "2026-12-25", "Elettrica usata: la batteria si misura, non si indovina",
  "<p>Su un'auto elettrica usata il dato che conta non è sul contachilometri: è lo <b>stato di salute della batteria (SoH)</b>, la percentuale di capacità rimasta rispetto a nuova.</p>"
  "<p>Età e chilometri da soli non bastano. Su un campione di elettriche usate nel Regno Unito il SoH medio misurato è del 95% (alVolante, 27/02/2026), e le auto giovani molto usate spesso stanno meglio di quelle vecchie con pochi km.</p>"
  "<p>Il consiglio: chiedi un certificato SoH recente, da rete ufficiale o centro specializzato, e controlla la garanzia residua della batteria. Dal 18 febbraio 2027 arriverà anche il passaporto digitale della batteria previsto dal Regolamento UE 2023/1542.</p>"
  f'<p>Altri controlli prima di comprare: <a href="{G}controlli-auto-usata-checklist.html">la checklist in 5 zone</a></p>' + F,
  "auto elettrica,batteria,auto usate,mobilità elettrica,consigli auto"),
 ("blogger", "2026-12-22", "Richiami auto e Archivio 24 Mesi: cosa rischia chi li ignora e come verificare",
  "<p>Dal 14 dicembre 2026 ignorare un richiamo di sicurezza grave può costare caro. È operativo l'<b>Archivio 24 Mesi</b> della Motorizzazione Civile, previsto dall'articolo 80-bis del Codice della Strada (legge 177/2024) e avviato dalla circolare MIT 37683 del 2 dicembre 2026.</p>"
  "<h3>Chi finisce nell'archivio</h3><p>I costruttori segnalano i numeri di telaio dei veicoli che, 24 mesi dopo l'avvio di una campagna di richiamo per gravi motivi di sicurezza, non sono stati riparati. Nella prima fase ci sono le campagne avviate dal 14 dicembre 2024; le successive si aggiungono quando compiono 24 mesi.</p>"
  "<h3>Cosa si rischia</h3><p>Chi viene fermato con un veicolo presente nell'archivio rischia una multa da 173 a 694 euro e la sospensione dalla circolazione fino alla messa in sicurezza. La riparazione resta gratuita, a carico della casa.</p>"
  "<h3>Come verificare in due minuti</h3><ol><li>Prendi il numero di telaio dal libretto (campo E).</li><li>Inseriscilo con la marca sul sito richiami della casa o sul portale UNRAE (per le marche aderenti).</li><li>Per Fiat, Alfa Romeo e Lancia chiedi alla rete ufficiale.</li><li>Se c'è un intervento aperto, prenota in officina autorizzata.</li></ol>"
  "<h3>Se stai comprando un'usata</h3><p>Chiedi al venditore se ci sono richiami aperti e la prova degli interventi fatti, e verifica il telaio prima di firmare.</p>"
  f'<p>La guida completa sul sito: <a href="{G}richiami-auto-archivio-24-mesi.html">Richiami auto: come verificare se la tua auto è nell\'Archivio 24 Mesi</a></p>' + F,
  "Richiami,Codice della Strada,Auto usate"),
 ("blogger", "2026-12-24", "Garanzia legale sull'auto usata: quanto dura e cosa copre",
  "<p>Quando compri un'auto usata da un professionista hai sempre la <b>garanzia legale di conformità</b> prevista dal Codice del Consumo. Non è un optional e non si paga a parte.</p>"
  "<p>In sintesi: copre i difetti di conformità che esistevano al momento della consegna, va fatta valere entro i termini di legge, e il venditore deve riparare o sostituire, oppure ridurre il prezzo o risolvere il contratto se la riparazione non è possibile.</p>"
  "<p>Tra privati la garanzia legale di conformità non si applica: restano le regole generali sui vizi della cosa venduta. Per questo, comprando da un privato, i controlli prima della firma contano ancora di più.</p>"
  f'<p>Durata, esclusioni e cosa fare in caso di problemi: <a href="{G}garanzia-legale-auto-usata.html">la guida completa sulla garanzia legale</a></p>' + F,
  "Garanzia,Auto usate,Diritti del consumatore"),
]
R = [{"key": f"{c}-{d}T09", "data": {"data": utc(d, "08:55"), "canale": c, "titolo": t, "testo": b, "descrizione": tags, "link": G, "inviato": False, "pin_inviato": True}} for c, d, t, b, tags in P]
json.dump(R, open("import/records.json", "w"), ensure_ascii=False, indent=1); print(len(R))
