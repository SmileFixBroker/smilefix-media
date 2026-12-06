# -*- coding: utf-8 -*-
"""Settimana 7-13 dicembre 2026 (w50). PIANO CONTENUTI DA W50: 2 temi al giorno lun-ven (post + reel), sabato carosello
"Il futuro dell'auto", TikTok/YouTube 3 video al giorno (sab libero), storie 7 giorni, social professionali come da piano.
Dati verificati il 05/12/2026.
FONTI
 Aste (GoBid, lotti con offerte già presenti, chiudono ven 11/12 ore 16:00): Mazda CX-5 diesel 2023 (prezzo attuale 12.795 € + IVA),
   Mazda3 ibrida 2023 (8.447 € + IVA), Seat Ibiza 1.0 2023 (4.598 € + IVA). Valori di mercato da annunci AutoScout24 del 05/12/2026
   (CX-5 2023 diesel ~29.000 €, Mazda3 2022-24 ibrida ~23.500 €, Ibiza 1.0 2023-24 ~14.500 €). Stime chiavi in mano col metodo SmileFix
   (aggiudicazione stimata + IVA + diritti 12% + oneri + passaggio + trasporto + rimessa + servizio). Mai luogo o casa d'asta.
 Difetti: Stellantis "special coverage" serbatoio AdBlue diesel Euro 6 SCR Peugeot/Citroën (SicurAuto 9/12/2024; Antitrust ~7 mln, fino a
   210.000 km secondo HDmotori); richiamo 1.5 BlueHDi catena albero a camme, motori ottobre 2017-gennaio 2023 (SicurAuto 7/7/2025).
 Consigli: gomme invernali/catene 15 novembre 2026 - 15 aprile 2027 dove c'è ordinanza, battistrada minimo legale 1,6 mm anche per le
   invernali (Motor1, Quattroruote, Il Sole 24 Ore).
 Futuro dell'auto: Euro 7 (Reg. UE 2024/1257: nuove omologazioni dal 29/11/2026, tutte le immatricolazioni dal 29/11/2027; ACI);
   passaporto batteria (Reg. UE 2023/1542, dal 18/02/2027; Commissione UE); IEA Global EV Outlook 2026 (23 milioni di auto elettriche
   nel 2026, ~28% delle vendite mondiali); Peugeot Polygon concept (comunicato Stellantis: sterzo Hypersquare e steer-by-wire dal 2027).
 Mercato (LinkedIn): UNRAE novembre 2026 (130.661 immatricolazioni, +5,2%; 11 mesi 1.531.678, +8,0%; ancora -13,8% sul 2019);
   ACI Auto-Trend ottobre 2026 (292.138 passaggi auto, -6,3%; 190 usate ogni 100 nuove nei 10 mesi, 212 a ottobre) via Missionline;
   AUTO1 Group Price Index ottobre 2026 (132,0, -0,9%).
"""
AMZ = {1: "https://www.amazon.it/dp/B0HQYC883Z", 2: "https://www.amazon.it/dp/B0HQYCPW11", 3: "https://www.amazon.it/dp/B0HSFHS1JD", 4: "https://www.amazon.it/dp/B0HQHSP681", 5: "https://www.amazon.it/dp/B0HV2B5Y9L"}
LINK = "smilefixbroker.com"
DAYS = ["2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11"]
RUB = {"C": "Consiglio pratico", "D": "Difetto comune", "L": "Guide da tasca", "A": "Dall'asta"}
OFFER = "Non cerchi proprio questa? Dimmi tu che auto, moto o furgone vuoi e il budget: la troviamo noi. Garanzia legale, prezzo finale tutto incluso, nessun obbligo di finanziamento. Richiesta gratuita."
OFFER_S = "Dimmi cosa cerchi e il budget: lo troviamo noi. Prezzo finale tutto incluso, garanzia legale."
NOTE_A = "Prezzo stimato chiavi in mano, servizio incluso. L'esito dell'asta non è garantito."

S_SF = "SmileFix · metodo pre-acquisto"
S_BK = "Guide da tasca SmileFix · su Amazon"
S_AS = "Stima chiavi in mano. Esito dell'asta non garantito."
S_AD = "Fonti: Stellantis special coverage, SicurAuto, HDmotori"
S_CH = "Fonte: richiamo Stellantis 1.5 BlueHDi (SicurAuto)"
S_GO = "Fonti: MIT via Motor1, Quattroruote"

# (nome, sottotitolo, chiavi in mano, mercato, riga finale)
CX5 = ("Mazda CX-5 diesel", "SUV · 2023", "24.800 €", "29.000 €", "Risparmio stimato: circa 4.200 €")
M3 = ("Mazda3 ibrida", "Berlina compatta · 2023", "20.300 €", "23.500 €", "Risparmio stimato: circa 3.200 €")
IBZ = ("Seat Ibiza 1.0", "Utilitaria · 2023", "12.800 €", "14.500 €", "Risparmio stimato: circa 1.700 €")

def lot_caption(name, year, price, market, save, emoji="🚙"):
    return (f"🔨 Dall'asta di questa settimana: {name}, {year}.\n\n"
            f"💶 Potremmo portartela a casa a circa {price} chiavi in mano\n📊 Valore di mercato: circa {market}\n✅ Risparmio stimato: circa {save}\n\n"
            f"Facciamo noi i conti, seguiamo l'asta e te la consegniamo pronta, con garanzia legale.\n\n"
            f"{OFFER}\n\n✍️ Scrivi ASTA in DM.\n\n{NOTE_A}")

# ---------- INSTAGRAM (1080x1350): 2 post al giorno lun-ven (10:00 tema 1, 18:00 tema 2) ----------
# (rubrica, kind, kick, titolo, data, fonte, caption, tags)   (None = slot speciale gestito a parte)
IG = [
 # LUN 7/12: Asta 1 | Metodo SmileFix
 ("A", "lot", "Dall'asta", "Mazda CX-5<br><em>diesel 2023</em>", CX5, S_AS,
  lot_caption("Mazda CX-5 diesel", "SUV del 2023", "24.800 €", "29.000 €", "4.200 €"), "#asteauto #mazda #cx5 #suv"),
 ("C", "list", "Come funziona", "Dimmi cosa cerchi.<br><em>Al resto pensiamo noi</em>", ["Scrivi modello, budget, km, tempi", "Cerchiamo tra concessionari e aste", "Controlliamo storia e difetti noti", "Prezzo finale, tutto incluso"], S_SF,
  "Non abbiamo un piazzale da svuotare: cerchiamo quello che serve a te. 🔎\n\nCome funziona, passo per passo:\n1) Ci scrivi in DM modello (o tipo di auto, moto o furgone), budget, chilometri massimi e entro quando ti serve\n2) Cerchiamo tra concessionari, operatori e aste in Italia e in Europa\n3) Controlliamo storia, chilometri e difetti noti del modello\n4) Ti proponiamo un prezzo finale, tutto incluso: decidi tu, senza impegno\n\nGaranzia legale su tutte le nostre auto e nessun obbligo di finanziamento o assicurazione.\n\n✍️ Scrivi \"CERCO\" in DM con quello che ti serve. La richiesta è gratuita.", "#autousata #brokerauto #consigliauto"),
 # MAR 8/12: Barzelletta (carosello fumetto, slot speciale) | Difetto AdBlue
 None,
 ("D", "defect", "Diesel Euro 6", "Serbatoio <em>AdBlue</em><br>Peugeot e Citroën", ("Diesel Euro 6 con SCR (BlueHDi)", "Spia antinquinamento e serbatoio urea da cambiare", "Stellantis ha esteso la copertura: chiedi se rientra"), S_AD,
  "Stai guardando una Peugeot o una Citroën diesel recente? Guarda la spia antinquinamento 🔍\n\nSui diesel Euro 6 con AdBlue (tecnologia SCR) è noto un problema al serbatoio dell'urea. Stellantis ha avviato un programma di estensione della copertura (\"special coverage\"), legato all'età e ai chilometri dell'auto.\n\nPrima di comprare: chiedi se il serbatoio è già stato sostituito e fai verificare con il telaio se l'auto rientra nel programma.\n\nLo sapevi?", "#adblue #peugeot #citroen"),
 # MER 9/12: Asta 2 | Consiglio di stagione
 ("A", "lot", "Dall'asta", "Mazda3<br><em>ibrida 2023</em>", M3, S_AS,
  lot_caption("Mazda3 ibrida", "berlina compatta del 2023", "20.300 €", "23.500 €", "3.200 €"), "#asteauto #mazda #mazda3"),
 ("C", "list", "Inverno", "Gomme invernali:<br><em>cosa dice la legge</em>", ["Obbligo dal 15/11 al 15/4 dove c'è il cartello", "In alternativa: catene a bordo", "Battistrada minimo: 1,6 mm", "Meglio sostituirle prima: tienine conto"], S_GO,
  "Stai comprando un'auto usata in pieno inverno? Guarda le gomme prima del prezzo ❄️\n\nDal 15 novembre al 15 aprile, sulle strade con ordinanza, servono gomme invernali (o 4 stagioni M+S) oppure catene a bordo. Per legge il battistrada non deve scendere sotto 1,6 mm, anche sulle invernali.\n\nSe l'auto ha gomme estive o consumate, è una spesa da mettere nella trattativa.\n\n📌 Salva il post per la prossima visita.", "#gommeinvernali #inverno #autousata"),
 # GIO 10/12: KDP | Asta 3
 ("L", "book", "Nuovo · Vol. 5", "Dopo l'acquisto:<br><em>eBook gratis</em>", (5, ["Gratis da giovedì 10 a sabato 12", "Documenti, controlli, tutele di legge", "La collana ora ha 5 volumi"]), S_BK,
  "📚 Le Guide da tasca SmileFix ora sono quattro.\n\nVol. 1 «Prima di andare a vederla», Vol. 2 «Il giro dell'auto», Vol. 3 «Decidere e firmare» e il nuovo Vol. 4 «Comprare all'asta»: costi veri, perizia, cauzione e ritiro.\n\nSi leggono in un caffè, in Kindle e cartaceo, inclusi in Kindle Unlimited. Un regalo utile per chi a gennaio cambia auto 🎁\n\n🔎 Link in bio.", "#libri #kindle #autousata #regalidinatale"),
 ("A", "lot", "Dall'asta", "Seat Ibiza 1.0<br><em>2023</em>", IBZ, S_AS,
  lot_caption("Seat Ibiza 1.0", "utilitaria del 2023", "12.800 €", "14.500 €", "1.700 €", "🚗"), "#asteauto #seat #ibiza"),
 # VEN 11/12: Difetto | Esiti (slot speciale creato venerdì dopo le 16:00)
 ("D", "defect", "Diesel 1.5", "1.5 BlueHDi:<br><em>la catena</em>", ("Peugeot · Citroën · DS · Opel · Fiat Professional", "Usura precoce della catena dell'albero a camme", "Motori ottobre 2017 - gennaio 2023: richiamo"), S_CH,
  "Il diesel 1.5 BlueHDi è su tantissime 208, 308, 2008, C3, C4 e Corsa usate. ⚙️\n\nStellantis ha avviato un richiamo per un'usura precoce della catena dell'albero a camme sui motori costruiti tra ottobre 2017 e gennaio 2023.\n\nSe ne guardi una: fai verificare con il telaio se il richiamo è stato fatto e chiedi le fatture dei tagliandi.\n\nTi era capitato di sentirne parlare?", "#bluehdi #peugeot #richiamo"),
 None,
]

# ---------- FACEBOOK: stessi temi, testi più lunghi ----------
FB = [
 ("A", "lot", "Dall'asta", "Mazda CX-5 diesel del 2023", CX5, S_AS,
  "Dall'asta di questa settimana: Mazda CX-5 diesel, SUV del 2023.\n\nPotremmo portarla a casa a circa 24.800 € chiavi in mano, contro un valore di mercato di circa 29.000 €: un risparmio stimato di circa 4.200 €.\n\nFacciamo noi i conti, seguiamo l'asta e la consegniamo pronta, con garanzia legale.\n\n" + OFFER + "\n\n" + NOTE_A + "\n🔎 smilefixbroker.com"),
 ("C", "list", "Come funziona", "Non vendiamo quello che abbiamo: cerchiamo quello che ti serve", ["Ci dici cosa cerchi", "Cerchiamo in Italia e in Europa", "Controlliamo prima di proporti", "Prezzo finale, tutto incluso"], S_SF,
  "Un concessionario ha delle auto da vendere. Noi no: partiamo da quello che serve a te.\n\nCi scrivi modello o tipo di veicolo, budget, chilometri e tempi. Noi cerchiamo tra concessionari, operatori e aste in Italia e in Europa, controlliamo storia, chilometri e difetti noti del modello, e ti proponiamo un prezzo finale, tutto incluso. Decidi tu, senza impegno.\n\nGaranzia legale su tutte le nostre auto, e nessun obbligo di finanziamento o assicurazione.\n\nLa richiesta è gratuita: scriveteci qui o su smilefixbroker.com."),
 None,
 ("D", "defect", "Difetti comuni", "Diesel Peugeot e Citroën: il serbatoio AdBlue", ("Diesel Euro 6 con SCR", "Serbatoio dell'urea difettoso", "Copertura estesa da Stellantis"), S_AD,
  "Sui diesel Euro 6 di Peugeot e Citroën che usano l'AdBlue è noto un problema al serbatoio dell'urea: si accende la spia del sistema antinquinamento e spesso va sostituito il gruppo serbatoio.\n\nStellantis ha introdotto un programma di copertura estesa (\"special coverage\"), legato all'età e al chilometraggio dell'auto. Chi compra usato fa bene a chiedere se il serbatoio è già stato sostituito e a verificare con il telaio, in un'officina della rete, se l'auto rientra nel programma.\n\nAvete avuto la spia AdBlue accesa?"),
 ("A", "lot", "Dall'asta", "Mazda3 ibrida del 2023", M3, S_AS,
  "Dall'asta di questa settimana: Mazda3 ibrida, berlina compatta del 2023.\n\nPotremmo portarla a casa a circa 20.300 € chiavi in mano, contro un valore di mercato di circa 23.500 €: un risparmio stimato di circa 3.200 €.\n\n" + OFFER + "\n\n" + NOTE_A + "\n🔎 smilefixbroker.com"),
 ("C", "list", "Consigli di stagione", "Gomme invernali: obbligo e battistrada minimo", ["15 novembre - 15 aprile dove c'è ordinanza", "Oppure catene a bordo", "Battistrada minimo 1,6 mm"], S_GO,
  "Dal 15 novembre al 15 aprile, sulle strade dove c'è l'ordinanza, bisogna avere gomme invernali (o 4 stagioni con marcatura M+S) oppure catene a bordo. Molti non sanno che per legge il limite del battistrada è lo stesso delle estive: 1,6 mm.\n\nSe state comprando un'auto usata in questi mesi, guardate le gomme: un treno da cambiare è un argomento concreto per la trattativa."),
 ("L", "book", "Nuovo · Vol. 5", "Dopo l'acquisto: eBook gratis fino a sabato", (5, ["Gratis 10-12 dicembre", "I primi 30 giorni con l'auto", "Collana di 5 volumi"]), S_BK,
  "Con il Vol. 4 «Comprare all'asta» la collana delle Guide da tasca SmileFix copre tutto il percorso: da casa, sul posto, alla firma, e all'asta.\n\nTascabili, in Kindle e cartaceo, inclusi in Kindle Unlimited. Un pensiero utile per chi a gennaio cambia auto.\n\n📚 Vol. 1 " + AMZ[1] + "\n📚 Vol. 4 " + AMZ[4]),
 ("A", "lot", "Dall'asta", "Seat Ibiza 1.0 del 2023", IBZ, S_AS,
  "Dall'asta di questa settimana: Seat Ibiza 1.0, utilitaria del 2023.\n\nPotremmo portarla a casa a circa 12.800 € chiavi in mano, contro un valore di mercato di circa 14.500 €: un risparmio stimato di circa 1.700 €.\n\n" + OFFER + "\n\n" + NOTE_A + "\n🔎 smilefixbroker.com"),
 ("D", "defect", "Difetti comuni", "1.5 BlueHDi: il richiamo sulla catena", ("Peugeot · Citroën · DS · Opel", "Usura della catena dell'albero a camme", "Motori ottobre 2017 - gennaio 2023"), S_CH,
  "Il diesel 1.5 BlueHDi è montato su moltissime auto del gruppo Stellantis. Per i motori costruiti tra ottobre 2017 e gennaio 2023 è stato avviato un richiamo per un'usura precoce della catena dell'albero a camme.\n\nSu un'usata con questo motore, la prima cosa è far verificare con il telaio se il richiamo è stato eseguito. Le fatture dei tagliandi fanno il resto."),
 None,
]

# ---------- VIDEO (senza voce): 8 temi completi + 8 versioni brevi (~15 s) ----------
# scene: hook(kick,title) list(title,items) big(kick,num,text) defect(engine,models,problem,check) book(vol,title,items)
#        lot(name,sub,price,market,close) cine(img,kick,title) -> chiusura fissa automatica
V = [
 ("v1", "A", [("cine", "glc", "Dall'asta", "Mazda CX-5 2023"), ("lot",) + CX5, ("clip", "keys", "Immagina", "di ritirarla<br><em>sotto casa</em>")],
  "Mazda CX-5 dall'asta: quanto costa chiavi in mano? 🔨", "Mazda CX-5 diesel 2023: circa 24.800 € chiavi in mano stimati, valore di mercato circa 29.000 €. " + NOTE_A),
 ("v2", "C", [("hook", "Come funziona", "Dimmi <em>cosa cerchi</em>"), ("list", "In 4 passi", ["Scrivi modello e budget", "Cerchiamo in Italia e in Europa", "Controlliamo prima", "Prezzo finale, tutto incluso"]), ("big", "Garanzia legale", "✓", "su tutte le nostre auto")],
  "Non vendiamo quello che abbiamo: cerchiamo quello che ti serve 🔎", OFFER),
 ("v3", "D", [("hook", "Diesel Peugeot e Citroën", "La spia <em>AdBlue</em>"), ("defect", "Serbatoio AdBlue", "Diesel Euro 6 SCR · Peugeot · Citroën", "Serbatoio dell'urea difettoso", "Chiedi se rientra nella copertura estesa")],
  "Serbatoio AdBlue Peugeot e Citroën: cosa sapere ⚠️", "Stellantis ha esteso la copertura sul serbatoio AdBlue dei diesel Euro 6 SCR Peugeot e Citroën, in base a età e km (fonti: SicurAuto, HDmotori)."),
 ("v4", "A", [("cine", "glc", "Dall'asta", "Mazda3 ibrida 2023"), ("lot",) + M3],
  "Mazda3 ibrida 2023 dall'asta 🔨", "Mazda3 ibrida 2023: circa 20.300 € chiavi in mano stimati, valore di mercato circa 23.500 €. " + NOTE_A),
 ("v5", "C", [("hook", "Inverno", "Gomme: <em>cosa dice la legge</em>"), ("list", "Da sapere", ["Obbligo 15/11 - 15/4 con ordinanza", "Oppure catene a bordo", "Battistrada minimo 1,6 mm"]), ("big", "Limite legale", "1,6 mm", "anche sulle invernali")],
  "Gomme invernali: obbligo e battistrada minimo ❄️", "Obbligo dal 15 novembre al 15 aprile sulle strade con ordinanza; limite del battistrada 1,6 mm anche per le invernali."),
 ("v6", "L", [("hook", "Guide da tasca SmileFix · Vol. 5", "Dopo l'acquisto: <em>eBook gratis</em>"), ("book", 5, "Da giovedì 10 a sabato 12", ["I primi 30 giorni con l'auto usata", "Documenti e controlli", "Tutele di legge e lettera al venditore"])],
  "Vol. 5 «Dopo l'acquisto»: eBook gratis fino a sabato 📚", "eBook gratis su Amazon da giovedì 10 a sabato 12 dicembre: " + AMZ[5]),
 ("v7", "A", [("cine", "glc", "Dall'asta", "Seat Ibiza 2023"), ("lot",) + IBZ],
  "Seat Ibiza 2023 dall'asta 🔨", "Seat Ibiza 1.0 2023: circa 12.800 € chiavi in mano stimati, valore di mercato circa 14.500 €. " + NOTE_A),
 ("v8", "D", [("hook", "Diesel 1.5 BlueHDi", "Il richiamo <em>sulla catena</em>"), ("defect", "1.5 BlueHDi", "Peugeot · Citroën · DS · Opel · Fiat Prof.", "Usura catena albero a camme", "Motori 10/2017 - 01/2023: verifica il richiamo")],
  "1.5 BlueHDi: il richiamo sulla catena ⚙️", "Richiamo Stellantis per usura della catena dell'albero a camme sui 1.5 BlueHDi costruiti tra ottobre 2017 e gennaio 2023 (fonte: SicurAuto)."),
]
# versioni brevi: solo la prima e la seconda scena
VS = [(v[0] + "s", v[1], v[2][:2], v[3].split(":")[0].split("?")[0].rstrip(" 🔨⚙️❄️📚🔎⚠️") + " (in breve) #shorts", v[4]) for v in V]
TT = V + VS
YT = []
TT_TAGS = "#auto #motori #autotok #imparacontiktok #automobili"
YT_TAGS = "#auto #autousate #motori"
CARTOON = "w50v/garage_ep01.mp4"
# piano TikTok/YouTube: 3 al giorno, sabato libero
TV_PLAN = {"2026-12-07": ["v1", "v2", "v1s"], "2026-12-08": ["cartoon", "v3", "v2s"], "2026-12-09": ["v4", "v5", "v3s"],
           "2026-12-10": ["v6", "v7", "v4s"], "2026-12-11": ["v8", "v5s", "v7s"], "2026-12-13": ["v6s", "v8s", "cartoon"]}
TT_TIMES = ["07:30", "13:00", "19:30"]
YT_TIMES = ["12:00", "16:30", "20:30"]
IG_TIMES = ["10:00", "12:30", "18:00", "21:00"]

# ---------- PINTEREST = fumetti (già pronti in w50/pin_fumetto_01..05.jpg) ----------
PIN = [
 ("2026-12-07", "Km scalati? Ti scopriamo in 2 minuti", "Con la sola targa, sul Portale dell'Automobilista vedi i km registrati a ogni revisione. Il Garage dei Sorrisi, episodio 1. #autousata #kmscalati #fumetti"),
 ("2026-12-08", "Motore già caldo? Sospetto!", "Chiedi di trovare il motore freddo: i primi secondi dicono molto. Il Garage dei Sorrisi. #autousata #motore #fumetti"),
 ("2026-12-09", "Prova su strada: spegni la radio", "In prova spegni la radio e ascolta frizione, cambio, freni e sospensioni. Il Garage dei Sorrisi. #provasustrada #autousata #fumetti"),
 ("2026-12-10", "Prezzo base d'asta: non è il prezzo finale", "Diritti, spese, passaggio e ritiro: il conto vero di un'asta. Il Garage dei Sorrisi. #asteauto #autousata #fumetti"),
 ("2026-12-11", "L'acconto per bloccarla? Piano!", "Mai acconti prima di aver visto auto e documenti: prima la visura, poi i soldi. Il Garage dei Sorrisi. #truffe #autousata #fumetti"),
]

# ---------- TELEGRAM (1 a settimana, domenica 18:00) ----------
TG = [("2026-12-13", "A", "🔨 Le aste della settimana", ["Mazda CX-5 diesel 2023 · stima 24.800 € chiavi in mano", "Mazda3 ibrida 2023 · stima 20.300 €", "Seat Ibiza 1.0 2023 · stima 12.800 €", "Esiti pubblicati venerdì su Instagram e Facebook", OFFER_S], "smilefixbroker.com")]

# ---------- STORIE 1080x1920 (7 giorni, niente sondaggi) ----------
# (data, rubrica, kicker, titolo, righe, piede)
ST = [
 ("2026-12-07", "A", "Asta della settimana", "Mazda CX-5 diesel 2023", ["Circa 24.800 € chiavi in mano", "Mercato circa 29.000 €", "Scrivi ASTA in DM"], "Stima. Esito non garantito"),
 ("2026-12-08", "D", "Difetto comune", "Spia AdBlue accesa?", ["Diesel Euro 6 Peugeot e Citroën", "Serbatoio urea noto", "Chiedi della copertura estesa"], "Fonti: Stellantis, SicurAuto"),
 ("2026-12-09", "A", "Asta della settimana", "Mazda3 ibrida 2023", ["Circa 20.300 € chiavi in mano", "Mercato circa 23.500 €", "Scrivi ASTA in DM"], "Stima. Esito non garantito"),
 ("2026-12-10", "L", "Nuovo Vol. 5", "eBook gratis fino a sabato", ["Dopo l'acquisto", "I primi 30 giorni con l'auto", "Link in bio"], "Kindle · 10-12 dicembre"),
 ("2026-12-11", "A", "Asta della settimana", "Seat Ibiza 1.0 2023", ["Circa 12.800 € chiavi in mano", "Mercato circa 14.500 €", "Esiti oggi alle 18"], "Stima. Esito non garantito"),
 ("2026-12-12", "C", "Consiglio di stagione", "Gomme invernali", ["Obbligo 15/11 - 15/4 con ordinanza", "Oppure catene a bordo", "Battistrada minimo 1,6 mm"], "Fonti: MIT, Quattroruote"),
 None,  # domenica 13/12: esiti delle 3 aste (creata venerdì dopo la chiusura)
]

# ---------- THREADS (Metricool, quota dicembre: 2 a settimana) ----------
TH = [
 ("2026-12-08T13:00:00", "D", "Hai una Peugeot o una Citroën diesel e ti si è accesa la spia AdBlue? Prima di pagare il serbatoio, chiedi se l'auto rientra nella copertura estesa di Stellantis: dipende da età e chilometri.\n\nA te è successo?"),
 ("2026-12-10T13:00:00", "A", "Prezzo base d'asta e prezzo che paghi sono due cose diverse: IVA (se dovuta), diritti, spese, passaggio, trasporto.\n\nNoi diamo sempre un prezzo finale, tutto incluso. Tu quale voce dimenticheresti?"),
]

# ---------- FUTURO DELL'AUTO (X, Mastodon, Bluesky + carosello IG/FB sabato) ----------
# card 1200x675: (id, kicker, titolo, dato grande, sotto, fonte)
FUT = [
 ("f1", "Norme", "Euro 7: due date da segnare", "29/11/2027", "Dal 29/11/2026 vale per i nuovi modelli omologati; dal 29/11/2027 per tutte le auto nuove immatricolate", "Fonte: Regolamento (UE) 2024/1257 · ACI, 26/11/2026"),
 ("f2", "Batterie", "Arriva il passaporto della batteria", "18/02/2027", "Ogni batteria di auto elettrica immessa sul mercato UE avrà un passaporto digitale con QR code", "Fonte: Regolamento (UE) 2023/1542 · Commissione europea"),
 ("f3", "Previsioni", "Auto elettriche nel mondo, 2026", "23 milioni", "Secondo lo scenario IEA, circa il 28% delle auto vendute nel mondo nel 2026", "Fonte: IEA, Global EV Outlook 2026"),
 ("f4", "Stranezze del futuro", "Volante quadrato, niente piantone", "2027", "Peugeot annuncia lo sterzo Hypersquare con steer-by-wire: nessun collegamento meccanico tra volante e ruote", "Fonte: comunicato Stellantis, concept Peugeot Polygon"),
]
XP = [
 ("2026-12-07T12:00:00+01:00", "f1", "Euro 7, due date:\n📅 29/11/2026 nuovi modelli omologati\n📅 29/11/2027 tutte le auto nuove immatricolate\n\nFino ad allora si possono ancora immatricolare modelli Euro 6 già omologati.\n\nFonte: Reg. UE 2024/1257"),
 ("2026-12-09T12:00:00+01:00", "f3", "Secondo l'IEA (Global EV Outlook 2026) nel 2026 si venderanno 23 milioni di auto elettriche nel mondo: circa il 28% del mercato.\n\nIn Italia, a ottobre, le elettriche pure erano al 6,1% (UNRAE). Quanto durerà il divario?"),
 ("2026-12-11T12:00:00+01:00", "f4", "Stranezze del futuro 🤔 Peugeot porterà dal 2027 lo sterzo Hypersquare con steer-by-wire: nessun legame meccanico tra volante e ruote.\n\nVi fidereste?\n\nFonte: comunicato Stellantis (Polygon concept)"),
]
MA = [
 ("2026-12-08T10:00:00+01:00", "f2", "Dal 18 febbraio 2027 ogni batteria per auto elettriche immessa sul mercato UE dovrà avere un passaporto digitale, accessibile con un QR code: origine, composizione, prestazioni e durata.\n\nPer l'usato elettrico può diventare il documento più importante dopo il libretto.\n\nFonte: Regolamento (UE) 2023/1542, Commissione europea. #auto #mobilità #EV"),
 ("2026-12-10T10:00:00+01:00", "f1", "Euro 7 è partita il 29 novembre 2026, ma solo per i nuovi tipi omologati. Dal 29 novembre 2027 varrà per tutte le auto e i furgoni nuovi immatricolati. Per la prima volta contano anche freni, pneumatici e durata delle batterie.\n\nFonte: Regolamento (UE) 2024/1257 (ACI, 26/11/2026). #auto #mobilità"),
 ("2026-12-12T10:00:00+01:00", "f3", "Scenario IEA (Global EV Outlook 2026): 23 milioni di auto elettriche vendute nel mondo nel 2026, circa il 28% del totale, nonostante il calo del primo trimestre in Cina e Stati Uniti.\n\nL'Europa seguirà la curva o resterà indietro? #EV #mobilità"),
]
BS = [
 ("2026-12-07", "f2", "Dal 18/02/2027 ogni batteria per auto elettrica venduta nell'UE avrà un passaporto digitale con QR code (Reg. UE 2023/1542). Per chi compra un'elettrica usata cambia molto: storia e salute della batteria in chiaro."),
 ("2026-12-09", "f4", "Stranezze del futuro: Peugeot annuncia dal 2027 lo sterzo Hypersquare con steer-by-wire, senza legame meccanico tra volante e ruote (comunicato Stellantis, Polygon concept). Voi lo provereste?"),
 ("2026-12-11", "f1", "Euro 7: dal 29/11/2026 per i nuovi modelli, dal 29/11/2027 per tutte le auto nuove immatricolate (Reg. UE 2024/1257). Nel frattempo si possono ancora immatricolare Euro 6 già omologate."),
]
# carosello IG/FB sabato 12/12 12:30 (slide 1080x1350): copertina + f1..f4 + chiusura con fonti
FUT_IG_CAPTION = ("🚀 Il futuro dell'auto della settimana, in 4 slide:\n\n1) Euro 7: dal 29/11/2027 per tutte le auto nuove\n2) Passaporto della batteria dal 18/02/2027\n3) 23 milioni di auto elettriche nel mondo nel 2026 (scenario IEA)\n4) Stranezza: il volante quadrato senza piantone 🤔\n\n"
                  "Quale ti incuriosisce di più?\n\nFonti: Reg. UE 2024/1257 e 2023/1542, IEA Global EV Outlook 2026, comunicato Stellantis.")

# ---------- LINKEDIN (analisi di mercato, mar/mer/gio 08:45) ----------
LI = [
 ("2026-12-08T08:45:00+01:00",
  "Novembre 2026: il mercato italiano dell'auto nuova cresce per il dodicesimo mese, ma resta sotto il 2019.\n\nSecondo i dati MIT elaborati da UNRAE, a novembre sono state immatricolate 130.661 auto (+5,2%) e 1.531.678 nei primi undici mesi (+8,0%). Rispetto al 2019 mancano ancora circa il 13,8% dei volumi. Parte della crescita del mese viene da una giornata lavorativa in più e dal noleggio a breve.\n\nLa mia lettura: ripresa reale ma fragile, e molto legata ai canali non privati. Per chi lavora sull'usato significa che l'offerta di auto giovani continuerà ad arrivare soprattutto da noleggio e flotte.\n\nVoi state vedendo più usato recente da noleggio?\n\n#automotive #mercatoauto #usato"),
 ("2026-12-09T08:45:00+01:00",
  "Usato: a ottobre i passaggi di proprietà frenano.\n\nSecondo il bollettino ACI Auto-Trend (via Missionline), a ottobre 2026 i passaggi di proprietà di auto sono stati 292.138, il 6,3% in meno di un anno prima. Nei primi dieci mesi il calo è dell'1,2%, con 190 usate ogni 100 nuove (212 nel solo ottobre).\n\nIntanto l'AUTO1 Group Price Index segna 132,0 punti a ottobre, -0,9% su settembre: i prezzi all'ingrosso in Europa continuano a scendere lentamente.\n\nVolumi in leggero calo e prezzi in lenta correzione: un mercato che si sta raffreddando senza crollare.\n\n#automotive #usato #remarketing"),
 ("2026-12-10T08:45:00+01:00",
  "Euro 7 è partita, ma la data che conta per il mercato è un'altra.\n\nIl Regolamento (UE) 2024/1257 si applica dal 29 novembre 2026 ai nuovi tipi di auto e veicoli commerciali leggeri. Dal 29 novembre 2027 varrà per tutte le nuove immatricolazioni: fino ad allora i modelli Euro 6 già omologati restano vendibili.\n\nTre effetti da tenere d'occhio nel 2027:\n• possibili immatricolazioni anticipate di modelli Euro 6 prima della scadenza, con km zero sul mercato\n• listini in movimento per i modelli da aggiornare\n• nuovi requisiti su freni, pneumatici e durata delle batterie\n\nFonte: Regolamento (UE) 2024/1257; ACI, 26/11/2026.\n\n#automotive #euro7 #mercatoauto"),
]

# ---------- REDDIT (Enea pubblica, 19:30 lun/mer/ven) ----------
RD = [
 ("2026-12-07", "r/Automobili", "Novembre: +5,2% di auto nuove, ma siamo ancora il 13,8% sotto il 2019. Ripresa vera?",
  "Dati MIT elaborati da UNRAE: a novembre 2026 immatricolate 130.661 auto (+5,2%), nei primi 11 mesi 1.531.678 (+8,0%). Però rispetto al 2019 mancano ancora circa il 13,8% dei volumi, e parte della crescita del mese viene da un giorno lavorativo in più e dal noleggio a breve.\n\nSecondo voi è una ripresa vera o il mercato resta \"tenuto su\" da noleggi e flotte?"),
 ("2026-12-09", "r/Automobili", "Euro 7: dal 29/11/2027 tutte le auto nuove. Vi aspettate una corsa ai km zero Euro 6?",
  "Il Regolamento UE 2024/1257: dal 29/11/2026 Euro 7 vale per i nuovi modelli omologati, dal 29/11/2027 per tutte le nuove immatricolazioni. Fino ad allora i modelli Euro 6 già omologati si possono ancora immatricolare.\n\nSecondo voi nel 2027 vedremo tante auto immatricolate in anticipo e poi vendute come km zero?"),
 ("2026-12-11", "r/Automobili", "Passaporto della batteria dal 2027: cambierà il mercato delle elettriche usate?",
  "Dal 18/02/2027 (Reg. UE 2023/1542) ogni batteria per auto elettrica immessa sul mercato UE avrà un passaporto digitale con QR code: origine, composizione, prestazioni e durata.\n\nOggi la paura numero uno su un'elettrica usata è lo stato della batteria. Pensate che questo documento la ridurrà, o servirà soprattutto ai costruttori?"),
]
