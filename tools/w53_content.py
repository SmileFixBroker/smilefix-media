# -*- coding: utf-8 -*-
"""Settimana 28 dicembre 2026 - 3 gennaio 2027 (w53). GRAFICA NUOVA PER OGNI SOCIAL (Enea 26/12): IG editoriale crema,
FB polaroid quadrata, TikTok sticker veloce, YouTube documentario, storie banda diagonale, Stato WA chat.
FONTI (verificate 26/12/2026)
 Aste (in corso, chiusura lun 4/1 mattina; ultimo giorno per partecipare dom 3/1):
   VW Sharan 2.0 TDI 150 CV 7 posti 04/2019: prezzo finale stimato 14.900 € - AutoScout24 IT 26/12: piu basso 16.990 € (2018 DSG 139.000 km).
   VW T6 California Beach 2.0 TDI 205 CV 02/2016: 25.900 € - AutoScout24 IT 26/12: piu basso 33.500 € (11/2015).
 DOT: ultime 4 cifre = settimana e anno di produzione (Pirelli FAQ; ACI L'Automobile 14/08/2024). Gomme invecchiano anche ferme (manuale Kia).
 Dotazioni invernali: 15/11/2026 - 15/04/2027 sulle strade con ordinanza (MIT; Motor1; ACI).
 Batteria: a 0 gradi la capacita disponibile si riduce di un quinto (Sky TG24 23/12/2025); a -18 gradi 40% di potenza (Exide, techprincess).
 Carburanti: MIMIT 23/12/2026 self benzina 1,865 €/l, gasolio 2,124 €/l (ANSA/L'Adige).
 2035: Consiglio UE 21/12/2026 nessun accordo sulla revisione, rinvio al 2027 (Automoto.it 22/12, Milano Finanza 21/12, Quotidiano Motori 22/12).
 Alcol: limite 0,5 g/l, neopatentati (primi 3 anni) 0 g/l; oltre 0,5 multa 543-2.170 € + sospensione (art. 186 CdS; ACI; Gambero Rosso 23/12/2024).
 Moto: due ruote elettriche gen-nov 2026 11.071 (+35,59%), novembre 1.208 su 17.971 (MIT/UNRAE per ANCMA, Moto.it); 90 mln € incentivi 2027-2030 (DPCM Automotive, ANCMA);
   immatricolazioni gen-ott 2026 gia oltre il totale 2025 (ANCMA, MotorBox).
"""
AMZ = {1: "https://www.amazon.it/dp/B0HQYC883Z", 2: "https://www.amazon.it/dp/B0HQYCPW11", 3: "https://www.amazon.it/dp/B0HSFHS1JD", 4: "https://www.amazon.it/dp/B0HQHSP681", 5: "https://www.amazon.it/dp/B0HV2B5Y9L"}
LINK = "smilefixbroker.com"
POD = "https://open.spotify.com/show/3Zp4FYMVJ07JOhOLZk0Uh4"
POD_A = "https://podcasts.apple.com/it/podcast/id6844772537"
OFFER = "Non cerchi proprio questa? Dimmi tu che auto, moto o furgone vuoi e il budget: la troviamo noi. Garanzia legale, prezzo finale tutto incluso, nessun obbligo di finanziamento. Richiesta gratuita."
OFFER_S = "Dimmi cosa cerchi e il budget: lo troviamo noi. Prezzo finale tutto incluso, garanzia legale."
SLOGAN = "Prima di comprare, controlla. Oppure fallo fare a noi."
NOTE_A = "Prezzo finale stimato tutto incluso. L'esito dell'asta non è garantito."
ASTE_PRO = "Cerchiamo anche nelle aste professionali tra operatori del settore, dove concessionari e commercianti rivendono le auto di permuta e quelle rimaste invendute."
CONTROLLI = "Prima di proportela controlliamo perizia e foto, storico dei km, richiami con il numero di telaio e tutti i costi fino alla consegna."
LAST = "📅 Ultimo giorno per partecipare: domenica 03/01."

# THEME: id, rubrica, kicker, titolo (gancio), punti (3-5), proof (numero, etichetta), fonte, foto, foto2
TH = {
 'a1': ('A', "Dall'asta", "VW Sharan 7 posti del 2019", ["Prezzo finale tutto incluso 14.900 €", "In Italia da 16.990 €", "Ti restano 2.090 €", "Garanzia legale inclusa"], ('2.090 €', 'restano a te'), NOTE_A, 'w53_sharan', 'w53_sharan_boot'),
 'c1': ('C', "Cosa facciamo e come", "Cosa succede dopo il tuo messaggio", ["Ci dici cosa cerchi e il budget", "Cerchiamo in Italia e alle aste", "Controlliamo storia, km e richiami", "Ti proponiamo il prezzo finale tutto incluso", "Pensiamo a pratiche e consegna"], ('5', 'passi, zero pensieri'), "SmileFix · come lavoriamo", 'keys_tag', 'handshake'),
 'c2': ('C', "Gomme", "Quanti anni hanno davvero le tue gomme?", ["Cerca la scritta DOT sul fianco", "Guarda le ultime 4 cifre", "Prime 2 = settimana, ultime 2 = anno", "0822 = 8ª settimana del 2022"], ('4', 'cifre che dicono tutto'), "Fonti: Pirelli, ACI", 'w53_tire_dot', 'frost'),
 'd1': ('D', "Inverno", "Batteria: il freddo le toglie forza", ["A 0 °C perde un quinto della capacità", "Sotto zero va anche peggio", "Prova l'avviamento a motore freddo", "Spie che sfarfallano? Fai testare la batteria"], ('1/5', 'di capacità in meno a 0 °C'), "Fonte: Sky TG24", 'w53_battery_frost', 'battery'),
 'c3': ('C', "Prima di comprare", "Il test del riscaldamento", ["Aria calda al massimo per 5 minuti", "Il parabrezza si sbrina?", "Lunotto termico e tergicristalli", "Odore dolciastro? Chiedi del radiatore"], ('5 min', 'per scoprire tanto'), "SmileFix · consigli", 'w53_defrost', 'steering'),
 'a2': ('A', "Dall'asta", "VW T6 California Beach del 2016", ["Prezzo finale tutto incluso 25.900 €", "In Italia da 33.500 €", "Ti restano 7.600 €", "Garanzia legale inclusa"], ('7.600 €', 'restano a te'), NOTE_A, 'w53_cali', 'w53_cali_boot'),
 'c4': ('C', "Carburanti", "Gasolio o benzina nel 2027?", ["Benzina self 1,865 €/l", "Gasolio self 2,124 €/l", "Il gasolio costa 26 centesimi in più", "Conta quanti km fai davvero"], ('26 cent', 'al litro di differenza'), "Fonte: MIMIT, 23/12/2026", 'gear', 'odometer'),
 'c5': ('C', "Europa", "Stop alle termiche 2035: rinviato al 2027", ["Il 21/12 i governi UE non hanno trovato l'accordo", "La revisione delle regole slitta al 2027", "Per chi compra oggi non cambia nulla", "Scegli l'auto per come la usi"], ('2027', 'nuova data per decidere'), "Fonti: Automoto.it, Milano Finanza, Quotidiano Motori", 'enginebay', 'turbo'),
 'k1': ('L', "Guide da tasca · Vol. 4", "Comprare all'asta senza sorprese", ["Leggere il lotto", "Calcolare il prezzo massimo", "Tutti i costi fino a casa", "Kindle e cartaceo"], ('Vol. 4', 'Kindle e cartaceo'), "Guide da tasca SmileFix · su Amazon", 'gavel_5', 'book_pocket_6'),
 'c6': ('C', "Aste", "Cosa controlliamo prima di proporti un'auto", ["Perizia e foto del lotto", "Storico dei km", "Richiami con il numero di telaio", "Costi veri fino alla consegna"], ('4', 'controlli su ogni lotto'), "SmileFix · come lavoriamo", 'docs', 'gavel_1.2'),
 'c7': ('C', "Capodanno", "Brindisi e volante: le regole", ["Limite 0,5 g/l", "Neopatentati: zero alcol", "Oltre 0,5: multa da 543 € e patente sospesa", "Il modo migliore? Chi guida non beve"], ('0,5', 'grammi per litro'), "Fonti: art. 186 CdS, ACI", 'keys_3.5', 'cafebook'),
 'p1': ('P', "Podcast", "Comprare un'auto usata in inverno", ["Nuovo episodio online", "Gomme, batteria, riscaldamento", "Spotify e Apple Podcasts"], ('4 min', 'per non sbagliare'), "Podcast «Auto usata senza sorprese»", 'cafebook', 'phone'),
 'c8': ('C', "Buoni propositi", "Le 4 scadenze dell'auto da segnare nel 2027", ["Revisione", "Bollo", "Assicurazione", "Tagliando"], ('4', 'date da segnare oggi'), "SmileFix · consigli", 'odometer', 'docs'),
 'c9': ('C', "Moto e scooter", "Il 2026 delle due ruote", ["Gen-ott già oltre tutto il 2025", "Scooter in testa", "Usato: chiedi sempre il libretto service"], ('2026', 'anno record per le due ruote'), "Fonte: Confindustria ANCMA", 'scooter_6', 'scooter_1'),
 'fm': ('C', "Il futuro della moto", "Moto elettriche: quanto contano davvero", ["11.071 due ruote elettriche gen-nov 2026", "+35,59% sul 2025", "A novembre 1.208 su 17.971", "90 milioni di incentivi 2027-2030"], ('+35,6%', 'due ruote elettriche'), "Fonte: MIT/UNRAE per Confindustria ANCMA", 'scooter_1', 'scooter_6'),
 'dm': ('C', "Dimmi cosa cerchi", "Che auto, moto o furgone vuoi nel 2027?", ["Modello o tipo", "Budget massimo", "Quando ti serve"], ('3', 'cose da scriverci'), "SmileFix Broker", 'handshake', 'keys_tag'),
}
DAYS = ["2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01"]
PLAN = {"2026-12-28": ['a1', 'c1', 'c2'], "2026-12-29": ['cartoon', 'd1', 'c3'], "2026-12-30": ['a2', 'c4', 'c5'],
        "2026-12-31": ['k1', 'c6', 'c7'], "2027-01-01": ['p1', 'c8', 'c9'], "2027-01-02": ['fm'], "2027-01-03": ['dm']}
IG_REEL = {'a1', 'a2', 'k1', 'p1', 'cartoon'}   # su IG reel; gli altri caroselli
HASH_IG = {
 'a1': "#asteauto #volkswagen #sharan #monovolume #7posti #autousata #brokerauto #famiglia #risparmio",
 'c1': "#brokerauto #autousata #comprareauto #garanzia #consigliauto #autoperfamiglia #bergamo #lombardia",
 'c2': "#gomme #pneumatici #gommeinvernali #dot #sicurezzastradale #consigliauto #autousata #inverno",
 'd1': "#batteria #inverno #freddo #avviamento #consigliauto #autousata #manutenzioneauto #officina",
 'c3': "#riscaldamento #parabrezza #inverno #autousata #consigliauto #comprareauto #controlli #officina",
 'a2': "#asteauto #california #camper #vanlife #volkswagen #autousata #brokerauto #viaggi #risparmio",
 'c4': "#carburanti #benzina #diesel #prezzi #autousata #consigliauto #risparmio #2027",
 'c5': "#auto2035 #ue #motoritermici #mercatoauto #autousata #futuroauto #europa #notizieauto",
 'k1': "#guidedatasca #kindle #asteauto #libri #autousata #comprareauto #ebook #smilefix",
 'c6': "#asteauto #brokerauto #richiami #autousata #comprareauto #garanzia #controlli #trasparenza",
 'c7': "#capodanno #alcol #codicedellastrada #sicurezzastradale #neopatentati #guidasicura #multe #2027",
 'p1': "#podcast #autousata #inverno #spotify #consigliauto #comprareauto #ascolta #smilefix",
 'c8': "#buonipropositi #2027 #revisione #bollo #assicurazione #tagliando #autousata #scadenze",
 'c9': "#moto #scooter #mercatomoto #ancma #dueruote #motousata #motociclisti #2026",
}
# testi per social: (IG caption, FB testo, TT titolo, TT descr, YT titolo, YT descr)
TX = {}
TX['a1'] = (
 "🔨 Dall'asta: VW Sharan 2.0 TDI del 2019, 7 posti veri.\n\n💶 Te la portiamo a casa a 14.900 €, prezzo finale stimato tutto incluso.\n📊 In Italia la stessa versione parte da 16.990 €.\n💰 Sono 2.090 € che restano a te.\n\nUn solo proprietario, nessun incidente dichiarato. " + CONTROLLI + "\n\n" + LAST + "\nGaranzia legale inclusa.\n\n" + OFFER + "\n✍️ Scrivici ASTA.\n\n" + NOTE_A + "\n\n" + HASH_IG['a1'],
 "Per chi ha famiglia e bagagli: dall'asta di questa settimana una VW Sharan 2.0 TDI del 2019 con 7 posti.\n\nTe la portiamo a casa a 14.900 €, prezzo finale stimato con dentro asta, trasporto, immatricolazione e il nostro lavoro. In Italia la stessa versione parte da 16.990 €: 2.090 € restano a te.\n\n" + ASTE_PRO + " " + LAST + " Garanzia legale inclusa.\n\n" + OFFER + " Scrivici ASTA in privato.\n\n" + NOTE_A + "\n\n#asteauto #monovolume",
 "Sharan 7 posti a 14.900 € tutto incluso 🔨", "VW Sharan 2.0 TDI 2019 dall'asta: 14.900 € prezzo finale stimato tutto incluso, in Italia da 16.990 €. " + LAST + " " + NOTE_A + " Scrivici ASTA.",
 "VW Sharan 2019 7 posti dall'asta: 2.090 € in meno", "Monovolume 7 posti dall'asta: prezzo finale stimato 14.900 € tutto incluso contro 16.990 € in Italia. Come controlliamo il lotto: perizia, km, richiami, costi fino alla consegna. " + LAST + " " + NOTE_A)
TX['c1'] = (
 "Cosa succede dopo che ci scrivi? 5 passi, e tu pensi solo a ritirare le chiavi 🔑\n\n1️⃣ Ci dici cosa cerchi e il budget (richiesta gratuita)\n2️⃣ Cerchiamo in Italia e alle aste tra operatori del settore\n3️⃣ Verifichiamo storia, km e richiami\n4️⃣ Ti proponiamo il prezzo finale tutto incluso, con garanzia legale\n5️⃣ Pensiamo a pratiche, trasporto e consegna\n\nNon vendiamo quello che abbiamo in piazzale: cerchiamo quello che vuoi tu.\n\n✍️ " + SLOGAN + "\n\n" + HASH_IG['c1'],
 "Ci scrivete spesso: «ma poi cosa succede?». Ecco il percorso, senza segreti.\n\nPrima ci raccontate cosa cercate e il budget, e la richiesta è gratuita. Poi cerchiamo in Italia e nelle aste tra operatori del settore. Prima di proporvi qualcosa verifichiamo storia, km e richiami, e vi diamo un prezzo finale tutto incluso, con garanzia legale. Infine pensiamo noi a pratiche, trasporto e consegna.\n\nNessun obbligo di finanziamento. " + OFFER + "\n\n#brokerauto #autousata",
 "Cosa succede dopo il tuo messaggio? 5 passi ✍️", "Ci scrivi cosa cerchi e il budget, noi cerchiamo in Italia e alle aste, controlliamo storia km e richiami, prezzo finale tutto incluso e consegna. " + OFFER_S,
 "Come troviamo la tua auto: i 5 passi dopo il tuo messaggio", "Il percorso SmileFix spiegato in 5 passi: richiesta gratuita, ricerca in Italia e nelle aste tra operatori, verifica di storia, km e richiami, prezzo finale tutto incluso con garanzia legale, pratiche e consegna. " + OFFER_S)
TX['c2'] = (
 "Le gomme sembrano nuove… ma quanti anni hanno davvero? 🛞\n\nSul fianco cerca la scritta DOT: le ultime 4 cifre sono la data di produzione.\n▪️ Prime 2 = settimana\n▪️ Ultime 2 = anno\n▪️ Esempio: 0822 = ottava settimana del 2022\n\nLa gomma invecchia anche ferma in garage. Quando guardi un'usata, controlla tutte e quattro le ruote (e la scorta).\n\n📌 Salva il post.\n\n" + HASH_IG['c2'],
 "Un trucco che pochi conoscono: sul fianco di ogni gomma c'è la scritta DOT seguita da lettere e numeri. Le ultime quattro cifre dicono quando è stata prodotta: le prime due sono la settimana, le ultime due l'anno. 0822, per esempio, vuol dire ottava settimana del 2022.\n\nUna gomma con il battistrada alto può avere comunque diversi inverni sulle spalle. Quando guardate un'usata, leggetele tutte e quattro.\n\n#gomme #consigliauto",
 "Le tue gomme quanti anni hanno? Leggi il DOT 🛞", "Ultime 4 cifre del codice DOT: settimana e anno di produzione. 0822 = 8ª settimana 2022. Fonti: Pirelli, ACI.",
 "Come leggere la data delle gomme (codice DOT) prima di comprare un'auto usata", "Le ultime quattro cifre del codice DOT indicano settimana e anno di produzione della gomma: esempio 0822 = ottava settimana del 2022. La gomma invecchia anche se non viene usata. Fonti: Pirelli FAQ, ACI L'Automobile.")
TX['d1'] = (
 "Stamattina l'auto ha fatto fatica a partire? Non è (solo) colpa tua 🥶🔋\n\nCon il freddo le reazioni chimiche nella batteria rallentano:\n▪️ a 0 °C la capacità disponibile cala di un quinto\n▪️ sotto zero va anche peggio\n\nSe stai comprando un'usata: chiedi di trovarla a motore freddo, ascolta l'avviamento e guarda se le spie sfarfallano. Nel dubbio, un test della batteria si fa in pochi minuti.\n\nFonte: Sky TG24.\n📌 Salva il post.\n\n" + HASH_IG['d1'],
 "Con il gelo la batteria è il primo punto debole: le reazioni chimiche al suo interno rallentano e a zero gradi la capacità disponibile scende di un quinto (fonte Sky TG24). Sotto zero il calo è ancora più forte.\n\nPer chi guarda un'usata in questi giorni: fatevi trovare l'auto a motore freddo, non già scaldata. Un avviamento faticoso o le spie che sfarfallano sono il segnale per un test della batteria.\n\n#batteria #inverno",
 "Batteria e gelo: perché l'auto non parte 🥶", "A 0 °C la capacità disponibile della batteria cala di un quinto (Sky TG24). Prova l'avviamento a motore freddo prima di comprare.",
 "Batteria auto e freddo: cosa controllare su un'usata d'inverno", "A zero gradi la capacità disponibile della batteria si riduce di un quinto, sotto zero di più (Sky TG24; Exide: a -18 °C resta il 40% della potenza). Il test da fare: avviamento a motore freddo e controllo spie.")
TX['c3'] = (
 "Stai provando un'usata? Accendi il riscaldamento. Tutto. Al massimo. 🔥\n\nIn 5 minuti scopri tanto:\n▪️ il parabrezza si sbrina o resta appannato?\n▪️ lunotto termico e tergicristalli funzionano?\n▪️ l'aria esce calda da tutte le bocchette?\n▪️ senti odore dolciastro? Chiedi del radiatore\n\nD'inverno è il test più facile, e il più sincero.\n\n📌 Salva il post.\n\n" + HASH_IG['c3'],
 "Il controllo più semplice da fare d'inverno su un'auto usata: riscaldamento al massimo per cinque minuti.\n\nSe il parabrezza non si sbrina, se l'aria resta tiepida o se si sente un odore dolciastro nell'abitacolo, ci sono domande da fare prima di firmare. Già che ci siete provate anche lunotto termico e tergicristalli.\n\n#consigliauto #inverno",
 "Il test del riscaldamento prima di comprare 🔥", "5 minuti di aria calda al massimo: parabrezza, lunotto, tergicristalli e odori. Il controllo d'inverno su un'auto usata.",
 "Auto usata d'inverno: il test del riscaldamento in 5 minuti", "Riscaldamento al massimo per 5 minuti durante la prova: sbrinamento del parabrezza, lunotto termico, tergicristalli e odori nell'abitacolo. Cosa osservare e quali domande fare al venditore.")
TX['a2'] = (
 "🔨 Dall'asta: VW T6 California Beach 2.0 TDI 205 CV del 2016.\n\n💶 Te la portiamo a casa a 25.900 €, prezzo finale stimato tutto incluso.\n📊 In Italia la stessa parte da 33.500 €.\n💰 Sono 7.600 € che restano a te.\n\nIl camper compatto che usi anche tutti i giorni. " + CONTROLLI + "\n\n" + LAST + "\nGaranzia legale inclusa.\n\n" + OFFER + "\n✍️ Scrivici ASTA.\n\n" + NOTE_A + "\n\n" + HASH_IG['a2'],
 "Sognate i viaggi del 2027? Dall'asta di questa settimana un VW T6 California Beach 2.0 TDI del 2016, il camper compatto che entra anche in un parcheggio normale.\n\nVe lo portiamo a casa a 25.900 €, prezzo finale stimato tutto incluso. In Italia lo stesso parte da 33.500 €: 7.600 € restano a voi.\n\n" + ASTE_PRO + " " + LAST + " Garanzia legale inclusa.\n\n" + OFFER + " Scrivici ASTA in privato.\n\n" + NOTE_A + "\n\n#camper #asteauto",
 "California Beach a 25.900 € tutto incluso 🚐", "VW T6 California Beach 2016 dall'asta: 25.900 € prezzo finale stimato tutto incluso, in Italia da 33.500 €. " + LAST + " " + NOTE_A,
 "VW T6 California Beach dall'asta: 7.600 € in meno", "Camper compatto VW T6 California Beach 2016: prezzo finale stimato 25.900 € tutto incluso contro 33.500 € in Italia. " + LAST + " " + NOTE_A)
TX['c4'] = (
 "Auto nuova (usata) nel 2027: gasolio o benzina? ⛽\n\nI prezzi medi self del 23 dicembre (MIMIT):\n▪️ Benzina 1,865 €/l\n▪️ Gasolio 2,124 €/l\n▪️ Il gasolio costa 26 centesimi in più al litro\n\nIl diesel consuma meno, ma la differenza di prezzo pesa. Prima di scegliere, conta quanti km fai davvero in un anno e quanti in città.\n\n📌 Salva il post.\n\n" + HASH_IG['c4'],
 "A fine anno il gasolio costa più della benzina: secondo l'Osservatorio del MIMIT il 23 dicembre la benzina self era a 1,865 euro al litro e il gasolio a 2,124, cioè 26 centesimi in più.\n\nChi sta scegliendo un'usata per il 2027 fa bene a rifare i conti: il diesel consuma meno, ma conviene solo se i chilometri sono tanti e fuori città.\n\n#carburanti #consigliauto",
 "Gasolio più caro della benzina: 26 cent ⛽", "MIMIT 23/12/2026: benzina self 1,865 €/l, gasolio self 2,124 €/l. Prima di scegliere l'usata conta i tuoi km.",
 "Diesel o benzina usata nel 2027? Il conto con i prezzi MIMIT", "Prezzi medi self MIMIT del 23/12/2026: benzina 1,865 €/l, gasolio 2,124 €/l (26 centesimi di differenza). Come ragionare su km annui e uso in città prima di scegliere l'alimentazione.")
TX['c5'] = (
 "Stop alle auto benzina e diesel nel 2035: cosa è successo davvero? 🇪🇺\n\n▪️ Il 21 dicembre i governi UE non hanno trovato l'accordo sulla revisione delle regole\n▪️ Tutto rinviato al 2027\n▪️ Le regole restano quelle di oggi\n\nPer chi compra un'usata adesso non cambia nulla: scegli l'auto per come la usi, non per le notizie del giorno.\n\nFonti: Automoto.it, Milano Finanza, Quotidiano Motori.\n\n" + HASH_IG['c5'],
 "Molti ci chiedono se conviene aspettare per via delle regole sul 2035. Il 21 dicembre i governi dell'Unione europea non hanno trovato l'accordo sulla revisione dello stop ai motori termici e tutto è stato rinviato al 2027: per ora le regole restano quelle di oggi.\n\nPer chi compra un'usata adesso non cambia nulla nella vita di tutti i giorni. Meglio scegliere in base ai km, all'uso e al budget.\n\n#auto2035 #mercatoauto",
 "Stop termiche 2035: rinviato tutto al 2027 🇪🇺", "Il 21/12/2026 nessun accordo UE sulla revisione delle regole CO2: se ne riparla nel 2027. Per chi compra un'usata oggi non cambia nulla.",
 "Stop motori termici 2035: l'UE rinvia al 2027. Cosa cambia per chi compra", "Il Consiglio UE del 21 dicembre 2026 non ha trovato l'accordo sulla revisione: tutto rinviato al 2027 (Automoto.it, Milano Finanza, Quotidiano Motori). Cosa significa per chi compra un'auto usata oggi.")
TX['k1'] = (
 "📚 Ti piacciono le occasioni dall'asta ma hai paura delle sorprese? Il Vol. 4 delle Guide da tasca SmileFix, «Comprare all'asta», ti spiega come leggere il lotto, come calcolare il prezzo massimo e quali costi mettere in conto fino a casa.\n\nSi legge dal telefono in una pausa caffè. Kindle e cartaceo su Amazon, link in bio.\n\n" + HASH_IG['k1'],
 "«Comprare all'asta», il Vol. 4 delle Guide da tasca SmileFix: come si legge un lotto, come si calcola il prezzo massimo da offrire e quali costi arrivano dopo l'aggiudicazione. Breve e pratico.\n\nKindle e cartaceo: " + AMZ[4] + "\n\n#guidedatasca #asteauto",
 "Comprare all'asta senza sorprese 📚", "Vol. 4 delle Guide da tasca SmileFix su Amazon: leggere il lotto, prezzo massimo, costi fino a casa. " + AMZ[4],
 "Comprare un'auto all'asta: la guida da tasca SmileFix Vol. 4", "Leggere il lotto, calcolare il prezzo massimo, tutti i costi fino a casa. Kindle e cartaceo su Amazon: " + AMZ[4])
TX['c6'] = (
 "Ogni lotto che ti proponiamo passa da 4 controlli 🔎\n\n1️⃣ Perizia e foto del lotto\n2️⃣ Storico dei km\n3️⃣ Richiami con il numero di telaio\n4️⃣ Costi veri fino alla consegna\n\nPoi ti diamo un prezzo finale tutto incluso, con garanzia legale. " + ASTE_PRO + "\n\n✍️ " + SLOGAN + "\n\n" + HASH_IG['c6'],
 "Come scegliamo un'auto da un'asta? Prima di proporvela guardiamo perizia e foto del lotto, lo storico dei chilometri, i richiami con il numero di telaio e facciamo i conti di tutti i costi fino alla consegna.\n\nSolo dopo arriva il prezzo finale tutto incluso, con garanzia legale. " + ASTE_PRO + "\n\n" + OFFER + "\n\n#asteauto #brokerauto",
 "I 4 controlli su ogni auto dall'asta 🔎", "Perizia e foto, storico km, richiami con il telaio, costi fino alla consegna. Poi prezzo finale tutto incluso. " + OFFER_S,
 "Auto dall'asta: i 4 controlli che facciamo prima di proportela", "Perizia e foto del lotto, storico dei km, richiami con il numero di telaio, costi veri fino alla consegna: come lavoriamo sulle aste tra operatori del settore. " + OFFER_S)
TX['c7'] = (
 "Capodanno in auto: le regole sul brindisi 🥂🚗\n\n▪️ Limite 0,5 grammi per litro\n▪️ Neopatentati (primi 3 anni): zero alcol\n▪️ Oltre 0,5: multa da 543 a 2.170 € e patente sospesa\n\nLa soluzione più semplice: si decide prima chi guida, e chi guida non beve. Buon anno e buon rientro! 🎆\n\nFonti: art. 186 Codice della Strada, ACI.\n\n" + HASH_IG['c7'],
 "Stasera si festeggia: un ripasso veloce delle regole. Il limite resta 0,5 grammi di alcol per litro di sangue, mentre per i neopatentati nei primi tre anni è zero. Chi supera lo 0,5 rischia una multa da 543 a 2.170 euro e la sospensione della patente (art. 186 del Codice della Strada).\n\nIl consiglio di sempre: decidete prima chi guida. Buon anno a tutti! 🎆\n\n#capodanno #sicurezzastradale",
 "Capodanno: quanto si può bere e guidare? 🥂", "Limite 0,5 g/l, neopatentati 0, oltre 0,5 multa da 543 € e sospensione (art. 186 CdS). Chi guida non beve. Buon anno!",
 "Alcol e guida a Capodanno: limiti e multe del Codice della Strada", "Limite 0,5 g/l, zero per i neopatentati nei primi tre anni, oltre 0,5 multa da 543 a 2.170 € e sospensione della patente (art. 186 CdS, ACI).")
TX['p1'] = (
 "🎧 Buon anno! Nel podcast «Auto usata senza sorprese» è online l'episodio sull'inverno: gomme e codice DOT, batteria al freddo, test del riscaldamento, rumori e ruggine.\n\n4 minuti, parole semplici. Su Spotify e Apple Podcasts, link in bio.\n\n" + HASH_IG['p1'],
 "Buon anno! È online la nuova puntata del podcast «Auto usata senza sorprese»: come comprare un'usata in pieno inverno, dalle gomme (il trucco del codice DOT) alla batteria, dal riscaldamento ai rumori.\n\n🎧 Spotify: " + POD + "\n🎧 Apple: " + POD_A + "\n\n#podcast #autousata",
 "Podcast: comprare un'usata in inverno 🎧", "Nuovo episodio di «Auto usata senza sorprese»: gomme, batteria, riscaldamento. " + POD,
 "Podcast «Auto usata senza sorprese»: comprare un'usata in inverno", "Gomme e codice DOT, batteria al freddo, test del riscaldamento, rumori e ruggine. Spotify: " + POD + " · Apple: " + POD_A)
TX['c8'] = (
 "Buoni propositi 2027 per la tua auto: segna oggi queste 4 date 📅\n\n1️⃣ Revisione\n2️⃣ Bollo\n3️⃣ Assicurazione\n4️⃣ Tagliando\n\nBastano 5 minuti con il libretto e il telefono: un promemoria per ognuna e non ci pensi più. E se compri un'usata, chiedi subito quando scadono.\n\n📌 Salva il post.\n\n" + HASH_IG['c8'],
 "Il primo buon proposito del 2027 costa zero: prendete libretto e telefono e segnate in calendario le quattro scadenze dell'auto. Revisione, bollo, assicurazione e tagliando.\n\nSe state comprando un'usata, chiedete subito al venditore quando scadono: è un'informazione che vale soldi.\n\n#buonipropositi #autousata",
 "4 scadenze dell'auto da segnare nel 2027 📅", "Revisione, bollo, assicurazione, tagliando: 5 minuti con libretto e telefono per non dimenticarle.",
 "Le 4 scadenze dell'auto da segnare a inizio 2027", "Revisione, bollo, assicurazione e tagliando: come segnarle in 5 minuti e cosa chiedere al venditore se compri un'auto usata.")
TX['c9'] = (
 "Il 2026 è stato l'anno delle due ruote 🏍️\n\nSecondo Confindustria ANCMA, da gennaio a ottobre le immatricolazioni di moto e scooter hanno già superato tutto il 2025, con gli scooter in testa.\n\nCerchi una moto o uno scooter usato? Chiedi sempre il libretto service e guarda gomme e catena.\n\n" + HASH_IG['c9'],
 "Moto e scooter: nei primi dieci mesi del 2026 le immatricolazioni hanno già superato l'intero 2025, secondo Confindustria ANCMA. A tirare sono soprattutto gli scooter.\n\nPer chi cerca una due ruote usata il consiglio è semplice: libretto service, gomme e catena prima di tutto.\n\n#moto #scooter",
 "Moto e scooter: il 2026 batte il 2025 🏍️", "Gen-ott 2026 già oltre tutto il 2025 (ANCMA). Usato: chiedi il libretto service.",
 "Mercato moto e scooter 2026: già superato il 2025", "Nei primi dieci mesi del 2026 le immatricolazioni di moto e scooter hanno superato il totale 2025 (Confindustria ANCMA). Cosa controllare su una due ruote usata.")
TX['fm'] = (
 "🔮 Il futuro della moto · Le due ruote elettriche in 4 numeri\n\n1) 11.071 immatricolate da gennaio a novembre 2026\n2) +35,59% rispetto al 2025\n3) A novembre 1.208 su 17.971: ancora una nicchia\n4) 90 milioni di incentivi per il 2027-2030\n\nCrescono, ma contano ancora poco. Chi compra una moto elettrica usata deve guardare soprattutto lo stato della batteria e la garanzia residua.\n\nE tu, ci saliresti su una moto elettrica?\n\nFonte: MIT/UNRAE per Confindustria ANCMA.\n\n#moto #motoelettrica #futuro #mobilità #dueruote #ancma #scooter #2027",
 "Il futuro della moto: le due ruote elettriche crescono (11.071 immatricolate da gennaio a novembre 2026, +35,59%), ma a novembre erano 1.208 su 17.971, poco più di una su quindici. Per il 2027-2030 sono previsti 90 milioni di incentivi.\n\nSecondo voi è la volta buona o resteranno una nicchia?\n\nFonte: MIT/UNRAE per Confindustria ANCMA.\n\n#moto #futuro",
 "Moto elettriche: crescono o no? 🔮", "11.071 due ruote elettriche gen-nov 2026 (+35,59%), a novembre 1.208 su 17.971 (ANCMA).",
 "Il futuro della moto: le due ruote elettriche in 4 numeri", "Gen-nov 2026: 11.071 due ruote elettriche immatricolate (+35,59%), a novembre 1.208 su 17.971; 90 milioni di incentivi 2027-2030. Fonte: MIT/UNRAE per Confindustria ANCMA.")
TX['dm'] = (
 "✍️ Dimmi cosa cerchi per il 2027\n\nAuto, moto o furgone? Scrivici 3 cose:\n1️⃣ modello o anche solo il tipo\n2️⃣ budget massimo\n3️⃣ quando ti serve\n\nQuesta settimana abbiamo seguito due aste: una VW Sharan 7 posti e un VW California Beach.\n\n" + OFFER + "\n\n✍️ " + SLOGAN + "\n\n#brokerauto #autousata #dimmicosacerchi #2027 #comprareauto #bergamo #lombardia #garanzia",
 "Il 2027 è appena iniziato: avete in mente un'auto, una moto o un furgone? Scriveteci tre cose: modello (o anche solo il tipo), budget massimo e quando vi serve.\n\nQuesta settimana abbiamo seguito due aste, una VW Sharan 7 posti e un VW California Beach. " + OFFER + "\n\n#brokerauto",
 "Che auto vuoi nel 2027? Dimmi cosa cerchi ✍️", "Modello o tipo, budget, quando ti serve: cerchiamo in Italia e alle aste, prezzo finale tutto incluso, garanzia legale. Richiesta gratuita.",
 "Dimmi cosa cerchi: auto, moto o furgone per il 2027", "Scrivici modello o tipo, budget massimo e quando ti serve: cerchiamo in Italia e nelle aste tra operatori del settore, prezzo finale tutto incluso e garanzia legale. Richiesta gratuita.")

# VIDEO: un file diverso per ogni social (t = TikTok, y = YouTube, i = reel IG, f = reel FB)
TT = [('t' + k, TH[k][0]) for k in TH]                     # TikTok
YT = [('y' + k, TH[k][0]) for k in TH] + [('i' + k, TH[k][0]) for k in ('a1', 'a2', 'k1', 'p1')]
TT_TAGS = "#auto #motori #autotok #imparacontiktok #automobili #autousata"
YT_TAGS = "#auto #autousate #motori #consigliauto"
# orari w53 (diversi da w52: TT 10/12/18 e YT +30): minuti non tondi, diversi ogni giorno
TT_TIMES = {"2026-12-28": ["08:47", "13:22", "19:36"], "2026-12-29": ["09:14", "12:41", "20:07"], "2026-12-30": ["08:33", "13:58", "19:12"],
            "2026-12-31": ["09:41", "12:17", "16:53"], "2027-01-01": ["11:26", "15:08", "19:49"], "2027-01-02": ["11:38"], "2027-01-03": ["10:19"]}
YT_TIMES = {"2026-12-28": ["09:32", "14:11", "20:24"], "2026-12-29": ["10:03", "13:29", "20:52"], "2026-12-30": ["09:18", "14:46", "19:57"],
            "2026-12-31": ["10:26", "13:04", "17:39"], "2027-01-01": ["12:13", "15:54", "20:31"], "2027-01-02": ["12:22"], "2027-01-03": ["11:04"]}
