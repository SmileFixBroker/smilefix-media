# -*- coding: utf-8 -*-
"""Settimana 14-20 dicembre 2026 (w51). REGOLE W51: 3 temi al giorno lun-ven su IG e FB (IG solo reel e caroselli),
TikTok/YouTube 3 video al giorno su 3 temi diversi (senza voce), niente domande finali/sondaggi, aste senza "potremmo".
FONTI
 Aste: asta europea (vendita giovedì 17/12), stime + mercato italiano AutoScout24 13/12/2026, metodo README WhatsApp
   (spese d'asta + pratica + trasporto stimato + immatricolazione in Italia + compenso). Mai luogo o casa d'asta.
 Takata: campagna "stop drive" Citroën C3 (2009-2019) e DS3 per airbag Takata (Stellantis, giugno 2025; Quattroruote/Motor1).
 Doppia frizione, batteria in inverno, visura, revisione: consigli generali.
"""
AMZ = {1: "https://www.amazon.it/dp/B0HQYC883Z", 2: "https://www.amazon.it/dp/B0HQYCPW11", 3: "https://www.amazon.it/dp/B0HSFHS1JD", 4: "https://www.amazon.it/dp/B0HQHSP681", 5: "https://www.amazon.it/dp/B0HV2B5Y9L"}
LINK = "smilefixbroker.com"
DAYS = ["2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18"]
OFFER = "Cerchi un altro modello? Dimmi auto, moto o furgone e il budget: lo troviamo noi. Garanzia legale e prezzo finale tutto incluso."
OFFER_S = "Dimmi cosa cerchi e il budget: lo troviamo noi."
NOTE_A = "Stima chiavi in mano, servizio incluso. L'esito dell'asta non è garantito."
POD = "https://open.spotify.com/show/3Zp4FYMVJ07JOhOLZk0Uh4"
POD_A = "https://podcasts.apple.com/it/podcast/id6844772537"

S_SF = "SmileFix · metodo pre-acquisto"
S_BK = "Guide da tasca SmileFix · su Amazon"
S_AS = "Stima chiavi in mano. Esito dell'asta non garantito."
S_TK = "Fonte: campagna Stellantis airbag Takata (giugno 2025)"

# (nome, sottotitolo, chiavi in mano, mercato, riga finale)
NIRO = ("Kia Niro plug-in", "SUV ibrido · 2023", "18.600 €", "20.500 €", "Restano a te 1.900 €")
BERL = ("Citroën Berlingo Van", "Furgone · 2021", "8.100 €", "9.500 €", "Restano a te 1.400 €")
KONA = ("Hyundai Kona Hybrid", "SUV compatto · 2023", "15.800 €", "17.000 €", "Restano a te 1.200 €")

def lot_ig(name, year, price, market, save, emoji="🚙"):
    return (f"🔨 Dall'asta europea di questa settimana: {name}, {year}.\n\n"
            f"{emoji} Te la portiamo a casa a {price}, prezzo finale stimato tutto incluso.\n📊 In Italia la stessa vale {market}.\n💰 Sono {save} che restano a te.\n\n"
            f"Seguiamo noi asta, trasporto e immatricolazione: tu ritiri le chiavi, con garanzia legale.\n\n{OFFER}\n✍️ Scrivici ASTA e la seguiamo per te.\n\n{NOTE_A}")
def lot_fb(name, year, price, market, save):
    return (f"Dall'asta europea di questa settimana: {name}, {year}.\n\nTe la portiamo a casa a {price}: è il prezzo finale stimato, con dentro asta, trasporto, immatricolazione in Italia e il nostro lavoro. "
            f"Sul mercato italiano lo stesso modello costa {market}, quindi {save} restano nelle tue tasche.\n\n"
            f"Tu scegli, noi facciamo il resto. Garanzia legale su tutte le nostre auto.\n\n{OFFER} Scrivici ASTA in privato.\n\n{NOTE_A}")

# ---------- TEMI DELLA SETTIMANA (3 al giorno). Ogni tema: video (reel IG + TikTok + YouTube) e card FB ----------
# (id, rubrica, fb_kind, fb_kick, fb_title, fb_data, fonte, caption_IG(reel), caption_FB, scene video, titolo video, descr video)
T = [
 # LUN 14/12
 ("v1", "A", "lot", "Dall'asta europea", "Kia Niro plug-in del 2023", NIRO, S_AS,
  lot_ig("Kia Niro plug-in hybrid", "SUV del 2023", "18.600 €", "20.500 €", "1.900 €") + "\n\n#asteauto #kia #niro #ibrida #plugin",
  lot_fb("Kia Niro plug-in hybrid", "SUV del 2023", "18.600 €", "20.500 €", "1.900 €"),
  [("cine", "glc", "Asta europea", "Kia Niro<br><em>plug-in 2023</em>"), ("lot",) + NIRO, ("clip", "keys", "Tu ritiri", "solo <em>le chiavi</em>")],
  "Kia Niro plug-in 2023 dall'asta: 18.600 € tutto incluso 🔨", "Kia Niro plug-in hybrid 2023: 18.600 € chiavi in mano (prezzo finale stimato), mercato italiano 20.500 €. " + NOTE_A),
 ("v2", "C", "list", "Come lavoriamo", "Quattro dati e partiamo", ["Modello o tipo di veicolo", "Budget massimo, tutto incluso", "Chilometri e anno che accetti", "Entro quando ti serve"], S_SF,
  "Per trovarti il veicolo giusto ci bastano 4 dati ✍️\n\n1️⃣ Modello, o anche solo il tipo (SUV, utilitaria, furgone, scooter)\n2️⃣ Budget massimo, tutto incluso\n3️⃣ Chilometri e anno che accetti\n4️⃣ Entro quando ti serve\n\nCon questi cerchiamo in Italia e alle aste europee, controlliamo storia e difetti noti e ti diamo un prezzo finale tutto incluso. Decidi tu, senza impegno.\n\n✍️ Mandaci i 4 dati in DM con la parola CERCO.\n\n#brokerauto #autousata #consigliauto",
  "Molti ci scrivono \"cerco una macchina\". Per partire davvero ci servono quattro informazioni: il modello o il tipo di veicolo, il budget massimo tutto incluso, i chilometri e l'anno che accetti, e i tempi.\n\nDa lì lavoriamo noi: ricerca in Italia e alle aste europee, controllo di storia e difetti noti, prezzo finale tutto incluso. La richiesta è gratuita e senza impegno, e su tutte le nostre auto c'è la garanzia legale.\n\nScriveteci qui in privato o su smilefixbroker.com.",
  [("hook", "Come lavoriamo", "Bastano <em>4 dati</em>"), ("list", "Mandaci", ["Modello o tipo", "Budget tutto incluso", "Km e anno", "Entro quando"]), ("big", "Al resto pensiamo noi", "✓", "prezzo finale tutto incluso")],
  "Cerchi un'auto? Ci bastano 4 dati ✍️", OFFER),
 ("v3", "D", "defect", "Airbag Takata", "Citroën C3 e DS3: controlla il richiamo", ("Citroën C3 2009-2019 · DS3", "Airbag Takata: campagna \"stop drive\"", "Verifica con il telaio se è stato sostituito"), S_TK,
  "Stai guardando una Citroën C3 o una DS3 usata? Prima del prezzo, controlla l'airbag ⚠️\n\nStellantis ha avviato una campagna \"stop drive\" per gli airbag Takata su C3 (2009-2019) e DS3: finché l'intervento non è fatto, l'auto non andrebbe usata.\n\nCosa fare: chiedi al venditore la prova della sostituzione e verifica con il numero di telaio sul sito Citroën o in un'officina della rete. L'intervento in rete è gratuito.\n\n📌 Salva il post se cerchi una utilitaria.\n\n#citroen #c3 #ds3 #takata #richiamo #autousata",
  "Se state valutando una Citroën C3 (2009-2019) o una DS3 usata, c'è un controllo da fare prima di tutto: l'airbag.\n\nStellantis ha avviato per questi modelli una campagna \"stop drive\" legata agli airbag Takata. Significa che, finché l'airbag non viene sostituito, l'auto non dovrebbe circolare. L'intervento in rete è gratuito.\n\nChiedete al venditore la prova dell'intervento e verificate con il numero di telaio sul sito Citroën o in officina autorizzata. Un'auto con il richiamo aperto vale meno, e va detto in trattativa.",
  [("hook", "Citroën C3 e DS3", "Airbag <em>Takata</em>"), ("defect", "Richiamo airbag", "C3 2009-2019 · DS3", "Campagna \"stop drive\"", "Verifica con il telaio prima di comprare")],
  "Citroën C3 e DS3 usate: controlla il richiamo airbag ⚠️", "Campagna \"stop drive\" Stellantis per airbag Takata su Citroën C3 2009-2019 e DS3: verifica con il telaio prima di comprare."),
 # MAR 15/12 (slot 1 = Gag da garage ep. 2: carosello IG + cartone)
 None,
 ("v4", "D", "defect", "Cambio automatico", "Doppia frizione: cosa provare", ("Cambi doppia frizione (DSG, EDC, DCT…)", "Strappi in partenza o in retromarcia", "Prova in salita e nel traffico, a freddo"), S_SF,
  "Cambio automatico a doppia frizione: in prova cerca 3 segnali 🔧\n\n1️⃣ Strappi o vibrazioni quando parti piano\n2️⃣ Esitazione in retromarcia o in manovra\n3️⃣ Cambiate lente o rumorose a motore freddo\n\nFai la prova in salita e nel traffico, non solo in rettilineo, e chiedi le fatture degli eventuali tagliandi al cambio.\n\n📌 Salva per la prossima prova su strada.\n\n#dsg #cambioautomatico #provasustrada #autousata",
  "I cambi automatici a doppia frizione (DSG, EDC, DCT e simili) sono ormai su tante usate. In prova su strada vale la pena cercare tre segnali: strappi o vibrazioni nelle partenze lente, esitazioni in retromarcia e in manovra, cambiate lente o rumorose a motore freddo.\n\nMeglio provare l'auto in salita e nel traffico, non solo in rettilineo, e chiedere le fatture di eventuali interventi o tagliandi al cambio.",
  [("hook", "Cambio doppia frizione", "Cosa provare <em>su strada</em>"), ("list", "3 segnali", ["Strappi in partenza", "Esitazione in retro", "Cambiate lente a freddo"]), ("big", "Prova in salita", "🔧", "e nel traffico, a motore freddo")],
  "Cambio doppia frizione: 3 segnali in prova 🔧", "Strappi in partenza, esitazioni in retromarcia, cambiate lente a freddo: cosa controllare in prova su un cambio a doppia frizione."),
 ("v5", "L", "book", "Guide da tasca SmileFix", "Cinque guide per comprare senza sorprese", (0, ["Da casa, sul posto, alla firma", "All'asta e dopo l'acquisto", "Kindle e cartaceo"]), S_BK,
  "📚 Un regalo utile per chi a gennaio cambia auto: le Guide da tasca SmileFix.\n\nVol. 1 Prima di andare a vederla · Vol. 2 Il giro dell'auto · Vol. 3 Decidere e firmare · Vol. 4 Comprare all'asta · Vol. 5 Dopo l'acquisto.\n\nSi leggono nel tempo di un caffè, dal telefono, in Kindle e cartaceo, incluse in Kindle Unlimited.\n\n🔎 Link in bio.\n\n#libri #kindle #regalidinatale #autousata",
  "Cinque guide tascabili per comprare un'auto usata senza sorprese: da casa, sul posto, alla firma, all'asta e dopo l'acquisto. In Kindle e cartaceo, incluse in Kindle Unlimited. Un regalo pratico per chi a gennaio cambia auto.\n\n📚 Vol. 1 " + AMZ[1] + "\n📚 Vol. 5 " + AMZ[5],
  [("hook", "Regalo di Natale utile", "5 guide <em>da tasca</em>"), ("book", 0, "Comprare usato senza sorprese", ["Da casa, sul posto, alla firma", "All'asta e dopo l'acquisto", "Kindle e cartaceo"])],
  "5 guide da tasca per comprare usato senza sorprese 📚", "Guide da tasca SmileFix, Vol. 1-5 su Amazon: " + AMZ[1]),
 # MER 16/12
 ("v6", "A", "lot", "Dall'asta europea", "Citroën Berlingo Van del 2021", BERL, S_AS,
  lot_ig("Citroën Berlingo Van", "furgone del 2021", "8.100 €", "9.500 €", "1.400 €", "🚐") + "\n\n#asteauto #furgone #berlingo #citroen #artigiani",
  lot_fb("Citroën Berlingo Van", "furgone del 2021", "8.100 €", "9.500 €", "1.400 €"),
  [("cine", "glc", "Asta europea", "Berlingo Van<br><em>2021</em>"), ("lot",) + BERL],
  "Furgone Citroën Berlingo 2021 dall'asta: 8.100 € tutto incluso 🚐", "Citroën Berlingo Van 2021: 8.100 € chiavi in mano (prezzo finale stimato), mercato italiano 9.500 €. " + NOTE_A),
 ("v7", "A", "lot", "Dall'asta europea", "Hyundai Kona Hybrid del 2023", KONA, S_AS,
  lot_ig("Hyundai Kona Hybrid", "SUV compatto del 2023", "15.800 €", "17.000 €", "1.200 €") + "\n\n#asteauto #hyundai #kona #ibrida #suv",
  lot_fb("Hyundai Kona Hybrid", "SUV compatto del 2023", "15.800 €", "17.000 €", "1.200 €"),
  [("cine", "glc", "Asta europea", "Hyundai Kona<br><em>Hybrid 2023</em>"), ("lot",) + KONA, ("clip", "keys", "Prezzo finale", "<em>tutto incluso</em>")],
  "Hyundai Kona Hybrid 2023 dall'asta: 15.800 € tutto incluso 🔨", "Hyundai Kona Hybrid 2023: 15.800 € chiavi in mano (prezzo finale stimato), mercato italiano 17.000 €. " + NOTE_A),
 ("v8", "C", "list", "Inverno", "La batteria si prova a freddo", ["Chiedi di trovare il motore freddo", "Avviamento pronto, senza esitazioni", "Luci e ventola accese: il minimo regge", "Guarda la data sulla batteria"], S_SF,
  "Con il freddo la batteria debole si scopre subito, se sai come guardare 🔋\n\n▪️ Chiedi di trovare l'auto a motore freddo\n▪️ L'avviamento deve essere pronto, senza esitazioni\n▪️ Con luci e ventola accese il minimo deve restare regolare\n▪️ Guarda la data stampata sulla batteria\n\nSe è da cambiare, è una voce concreta in trattativa.\n\n📌 Salva il post per la prossima visita.\n\n#batteria #inverno #autousata #consigliauto",
  "D'inverno una batteria stanca si fa sentire. Quando andate a vedere un'usata chiedete di trovarla a motore freddo: l'avviamento deve essere pronto, senza esitazioni. Accendete luci e ventola e guardate che il minimo resti regolare, poi cercate la data stampata sulla batteria.\n\nUna batteria da sostituire non è un dramma, ma è una spesa da mettere nella trattativa.",
  [("hook", "Inverno", "La batteria <em>a freddo</em>"), ("list", "In 4 mosse", ["Motore freddo", "Avviamento pronto", "Luci e ventola accese", "Data sulla batteria"])],
  "Batteria dell'auto usata: come provarla d'inverno 🔋", "Motore freddo, avviamento, luci e ventola accese, data sulla batteria: il controllo da fare prima di comprare."),
 # GIO 17/12
 ("v9", "P", "list", "Podcast", "Auto usata senza sorprese", ["Un episodio nuovo ogni domenica", "Pochi minuti, consigli pratici", "Spotify, Apple, Amazon e altre app"], "Podcast SmileFix",
  "🎧 Il nostro podcast «Auto usata senza sorprese» ha un nuovo episodio ogni domenica.\n\nPochi minuti, consigli pratici per chi compra un'auto usata: chilometri, prove, documenti, aste.\n\nLo trovi su Spotify, Apple Podcasts, Amazon Music e nelle altre app. 🔎 Link in bio.\n\n#podcast #autousata #motori #podcastitaliani",
  "Abbiamo un podcast: «Auto usata senza sorprese». Ogni domenica un episodio breve, con un consiglio pratico per chi compra un'auto usata.\n\n🎧 Spotify: " + POD + "\n🎧 Apple Podcasts: " + POD_A + "\n\nSi ascolta in macchina, in pausa caffè o mentre si va a vedere un'auto.",
  [("hook", "Podcast", "Auto usata <em>senza sorprese</em>"), ("list", "Ogni domenica", ["Episodi brevi", "Consigli pratici", "Spotify · Apple · Amazon"]), ("big", "Nuovo episodio", "🎧", "ogni domenica alle 18")],
  "Il podcast «Auto usata senza sorprese» 🎧", "Ogni domenica un nuovo episodio su Spotify, Apple Podcasts e Amazon Music: " + POD),
 ("v10", "C", "list", "Prima del bonifico", "Visura e intestatario", ["Visura PRA: chi è il proprietario", "Il nome deve essere quello del venditore", "Niente fermi o ipoteche", "Bonifico solo al passaggio"], S_SF,
  "Prima di pagare un'auto usata tra privati, 3 minuti di controlli 🧾\n\n▪️ Fai la visura PRA con la targa\n▪️ L'intestatario deve essere chi te la vende\n▪️ Controlla che non ci siano fermi amministrativi o ipoteche\n▪️ Il bonifico parte solo al momento del passaggio di proprietà\n\n📌 Salva il post: ti servirà alla firma.\n\n#visura #passaggiodiproprieta #autousata #truffe",
  "Prima di fare il bonifico per un'auto usata tra privati c'è un controllo che costa poco e salva da molti guai: la visura PRA. Dice chi è l'intestatario, che deve essere la persona che vi vende l'auto, e se ci sono fermi amministrativi o ipoteche.\n\nIl pagamento parte solo quando si firma il passaggio di proprietà, con bonifico tracciabile sul conto intestato al venditore.",
  [("hook", "Prima del bonifico", "La <em>visura PRA</em>"), ("list", "Controlla", ["Chi è l'intestatario", "Che sia il venditore", "Fermi o ipoteche", "Paga al passaggio"])],
  "Prima del bonifico: la visura PRA 🧾", "Visura PRA, intestatario, fermi e ipoteche: i controlli prima di pagare un'auto usata tra privati."),
 ("v11", "L", "book", "Guide da tasca · Vol. 4", "Comprare all'asta senza sorprese", (4, ["Costi veri oltre la base", "Perizia, cauzione, ritiro", "Kindle e cartaceo"]), S_BK,
  "🔨 Ti incuriosiscono le aste di auto ma non sai da dove partire?\n\nIl Vol. 4 delle Guide da tasca SmileFix, «Comprare all'asta», spiega i costi veri oltre la base, come leggere la perizia, la cauzione e il ritiro.\n\nSi legge in un caffè, in Kindle e cartaceo. 🔎 Link in bio.\n\n#asteauto #libri #kindle #autousata",
  "«Comprare all'asta», il Vol. 4 delle Guide da tasca SmileFix: costi veri oltre la base d'asta, come leggere la perizia, cauzione e ritiro. Una lettura breve prima di fare la prima offerta.\n\n📚 " + AMZ[4],
  [("hook", "Guide da tasca · Vol. 4", "Comprare <em>all'asta</em>"), ("book", 4, "Prima della prima offerta", ["Costi veri oltre la base", "Perizia e cauzione", "Ritiro e documenti"])],
  "Comprare all'asta: la guida da tasca 📚", "Vol. 4 «Comprare all'asta» su Amazon: " + AMZ[4]),
 # VEN 18/12 (slot 1 = esiti aste, creato venerdì)
 None,
 ("v12", "C", "list", "Documenti", "La revisione sul libretto", ["Cerca la data dell'ultima revisione", "Scaduta: l'auto non può circolare", "Km a ogni revisione: confrontali", "Chiedi l'ultimo certificato"], S_SF,
  "Sul libretto c'è un dato che molti saltano: la revisione 🗓️\n\n▪️ Controlla la data dell'ultima revisione\n▪️ Se è scaduta l'auto non può circolare, nemmeno per la prova\n▪️ I km registrati a ogni revisione si confrontano con il contachilometri\n▪️ Chiedi il certificato dell'ultima\n\n📌 Salva il post per la prossima visita.\n\n#revisione #libretto #autousata #kmscalati",
  "Quando guardate i documenti di un'auto usata, cercate la data dell'ultima revisione. Se è scaduta l'auto non può circolare, nemmeno per la prova su strada. I chilometri registrati a ogni revisione sono anche un ottimo modo per verificare il contachilometri: devono crescere in modo coerente.\n\nChiedete il certificato dell'ultima revisione e confrontate i numeri.",
  [("hook", "Documenti", "La revisione <em>sul libretto</em>"), ("list", "Controlla", ["Data ultima revisione", "Scaduta = non circola", "Km a ogni revisione"])],
  "Auto usata: controlla la revisione sul libretto 🗓️", "Data dell'ultima revisione e km registrati: il controllo documentale da fare prima di comprare."),
 ("v13", "C", "list", "Le nostre auto", "Garanzia legale su tutte", ["Garanzia di conformità del Codice del Consumo", "Anche sulle auto dall'asta", "Prezzo finale tutto incluso", "Nessun obbligo di finanziamento"], S_SF,
  "Una cosa che ci chiedono spesso: \"e se è dall'asta, la garanzia?\" ✅\n\nSu tutte le nostre auto c'è la garanzia legale di conformità prevista dal Codice del Consumo, comprese quelle che prendiamo alle aste. Prezzo finale tutto incluso e nessun obbligo di finanziamento o assicurazione.\n\n✍️ Dimmi cosa cerchi e il budget: lo troviamo noi.\n\n#garanzia #autousata #brokerauto #asteauto",
  "Su tutte le auto che vendiamo, comprese quelle acquistate alle aste, c'è la garanzia legale di conformità prevista dal Codice del Consumo. Il prezzo che vi diamo è finale, tutto incluso, e non c'è nessun obbligo di finanziamento o assicurazione.\n\n" + OFFER,
  [("hook", "Le nostre auto", "Garanzia legale <em>su tutte</em>"), ("list", "Sempre", ["Anche dall'asta", "Prezzo tutto incluso", "Nessun finanziamento obbligatorio"]), ("big", "Garanzia legale", "✓", "di conformità, Codice del Consumo")],
  "Auto dall'asta e garanzia: come funziona con noi ✅", OFFER),
 ("v14", "C", "list", "Inverno", "Gomme: guarda il DOT", ["Il DOT dice settimana e anno", "Oltre 5-6 anni la mescola indurisce", "Battistrada: almeno 4 mm d'inverno", "Usura storta = assetto da controllare"], S_SF,
  "Le gomme di un'auto usata raccontano più di quanto pensi 🛞\n\n▪️ Il codice DOT sul fianco dice settimana e anno di produzione (es. 3221 = settimana 32 del 2021)\n▪️ Oltre i 5-6 anni la mescola indurisce, anche se il battistrada sembra buono\n▪️ D'inverno meglio almeno 4 mm di battistrada\n▪️ Usura diversa tra interno ed esterno = assetto da controllare\n\nQuattro gomme nuove sono una voce importante: mettila nella trattativa.\n\n📌 Salva il post per la prossima visita.\n\n#pneumatici #gommeinvernali #autousata #consigliauto",
  "Quando andate a vedere un'auto usata, abbassatevi a guardare le gomme. Sul fianco c'è il codice DOT: le ultime quattro cifre indicano settimana e anno di produzione (3221 = settimana 32 del 2021). Oltre i 5-6 anni la mescola si indurisce, anche se il battistrada sembra ancora buono.\n\nD'inverno è meglio avere almeno 4 mm di battistrada, e se l'usura è diversa tra interno ed esterno vale la pena far controllare l'assetto. Quattro gomme nuove sono una cifra che va messa nella trattativa.",
  [("hook", "Inverno", "Gomme: guarda <em>il DOT</em>"), ("list", "Controlla", ["Anno sul fianco (DOT)", "Oltre 5-6 anni: dure", "Almeno 4 mm d'inverno", "Usura storta: assetto"])],
  "Gomme dell'auto usata: come leggere il DOT 🛞", "Codice DOT, età della mescola, battistrada e usura irregolare: il controllo gomme prima di comprare un'auto usata."),
]
V = [t for t in T if t]
def scenes(t): return t[9]
TT = [(t[0], t[1], t[9], t[10], t[11]) for t in V]
YT = []
TT_TAGS = "#auto #motori #autotok #imparacontiktok #automobili"
YT_TAGS = "#auto #autousate #motori"
# piano TikTok/YouTube: 3 al giorno lun-ven (orari migliori Metricool: 10, 12, 18)
TV_PLAN = {"2026-12-14": ["v1", "v2", "v3"], "2026-12-15": ["cartoon", "v4", "v5"], "2026-12-16": ["v6", "v7", "v8"],
           "2026-12-17": ["v9", "v10", "v11"], "2026-12-18": ["esiti", "v12", "v13"]}
TT_TIMES = ["10:00", "12:00", "18:00"]
YT_TIMES = ["10:30", "12:30", "18:30"]
# IG/FB: 3 finestre Make al giorno (IG picco 12-13 e 16-17; FB picco 10 e 12)
MK_TIMES = ["10:00", "12:00", "17:00"]
IG = None; FB = None

# ---------- STORIE 1080x1920 (Enea le programma in Business Suite; niente sondaggi) ----------
ST = [
 ("2026-12-14", "A", "Asta europea", "Kia Niro plug-in 2023", ["18.600 € tutto incluso", "Mercato 20.500 €", "Scrivici ASTA"], "Stima. Esito non garantito"),
 ("2026-12-15", "D", "Difetto comune", "C3 e DS3: airbag", ["Campagna stop drive Takata", "Verifica con il telaio", "Intervento gratuito in rete"], "Fonte: Stellantis"),
 ("2026-12-16", "A", "Asta europea", "Berlingo Van 2021", ["8.100 € tutto incluso", "Mercato 9.500 €", "Scrivici ASTA"], "Stima. Esito non garantito"),
 ("2026-12-17", "L", "Guide da tasca", "5 guide, un regalo utile", ["Da casa, sul posto, alla firma", "All'asta e dopo l'acquisto", "Link in bio"], "Kindle e cartaceo"),
 ("2026-12-18", "A", "Asta europea", "Kona Hybrid 2023", ["15.800 € tutto incluso", "Mercato 17.000 €", "Esiti domenica"], "Stima. Esito non garantito"),
 ("2026-12-19", "C", "Consiglio di stagione", "Batteria a freddo", ["Motore freddo", "Avviamento pronto", "Data sulla batteria"], "SmileFix · metodo pre-acquisto"),
]
