# -*- coding: utf-8 -*-
"""Settimana 30 novembre - 5 dicembre 2026 (w49). NUOVA LINEA EDITORIALE: 4 rubriche sui social visivi,
video senza voce + musica, social professionali solo analisi di mercato. Dati verificati il 28/11/2026.
FONTI
 Difetti: Stellantis media (estensione garanzia PureTech 10 anni/180.000 km, consumo olio e cinghia a bagno d'olio);
          alVolante (EcoBoost 1.0 a cinghia fino al 2018; 1.2 TCe H5F consumo olio -> catena; DSG DQ200 a secco),
          HDmotori/Autoblog/Everyeye (1.2 TCe 2012-2019, BMW N47, 1.6 THP Prince), BusinessOnline (THP 2006-2012).
 Mercato (social professionali): ACEA via L'Automobile ACI 22/10/2026 (UE set 971.048 +9,3%, 9 mesi 8.517.059 +5,7%),
          Motor1 (ibride 36,2% UE 9 mesi), Affaritaliani/Soldionline (BEV 22,7%), Osservatorio AutoScout24 2/10/2026
          (passaggi gen-ago 2.092.204 -0,5%, prezzo medio 21.540 € -2,8%, Lombardia 22.620 € -2,7%, usato 64,7% del mercato),
          AUTO1 Group Price Index ottobre 2026 (132,0, -0,9%) via Missionline, AutoScout24 Europa Report (prezzi usato +39,8% 2019-2025),
          ACI via Autoblog 10/11/2026 (188 usate ogni 100 nuove gen-set 2026).
 Aste: GLC 220d (chiude ven 4/12, scrivere entro mer 2/12) 26.900 € chiavi in mano / mercato 33.000 €;
       Kymco AK 550 (chiude 18/12) 3.500 € / 6.000 €. Mai luogo o casa d'asta.
Regole: niente prezzi di riparazione/servizio, niente luogo d'asta, niente nome/indirizzo/telefono.
"""
AMZ = {1: "https://www.amazon.it/dp/B0HQYC883Z", 2: "https://www.amazon.it/dp/B0HQYCPW11", 3: "https://www.amazon.it/dp/B0HSFHS1JD"}
LINK = "smilefixbroker.com"
DAYS = ["2026-11-30", "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04"]
RUB = {"C": "Consiglio pratico", "D": "Difetto comune", "L": "Guide da tasca", "A": "Dall'asta"}
CLOSE = "🔎 Quando sceglierai il tuo prossimo veicolo, fallo con metodo."

S_PT = "Fonte: Stellantis, estensione garanzia PureTech"
S_EB = "Fonte: alVolante, motori Ford EcoBoost 1.0"
S_TCE = "Fonti: alVolante, HDmotori"
S_N47 = "Fonti: alVolante, Everyeye Auto"
S_DSG = "Fonte: alVolante, report cambio DSG"
S_THP = "Fonti: BusinessOnline, Autoblog"
S_SF = "SmileFix · metodo pre-acquisto"
S_BK = "Guide da tasca SmileFix · su Amazon"
S_AS = "Stima chiavi in mano se aggiudicata alla base. Esito non garantito."

# ---------- blocchi riutilizzabili (dati delle card) ----------
GLC = ("Mercedes GLC 220d 4Matic", "SUV · 2021 · Premium Plus", "26.900 €", "33.000 €", "Chiude venerdì 4 dicembre")
KYM = ("Kymco AK 550", "Maxiscooter · 2021 · ABS", "3.500 €", "6.000 €", "Chiude venerdì 18 dicembre")

# ---------- INSTAGRAM (1080x1350) ----------
# (rubrica, kind, kick, titolo, data, fonte, caption, tags)
IG = [
 # LUN 30/11  C D L A C
 ("C", "list", "Prima di partire", "I 4 documenti<br>da chiedere <em>al telefono</em>", ["Libretto e carta di circolazione", "Fatture dei tagliandi", "Ultima revisione", "Visura PRA: fermi o ipoteche"], S_SF,
  "Hai trovato l'annuncio giusto e vorresti già partire a vederla? 🚗\n\nPrima, al telefono, chiedi queste 4 cose. Se il venditore te le manda senza problemi, ti suona già meglio. Se tentenna, hai risparmiato un viaggio.\n\n📌 Salva il post: ti servirà alla prossima telefonata.", "#autousata #documenti #consigliauto"),
 ("D", "defect", "Motore sotto la lente", "1.2 PureTech<br>con cinghia <em>a bagno d'olio</em>", ("Peugeot · Citroën · Opel · DS", "Cinghia che si degrada e consumo olio", "Garanzia estesa fino a 10 anni o 180.000 km: chiedi i tagliandi in rete"), S_PT,
  "Stai guardando una 208, una C3 o una Corsa usata con il 1.2 PureTech? 🔍\n\nIl problema noto è la cinghia di distribuzione a bagno d'olio che si degrada, insieme al consumo d'olio. Stellantis ha esteso la garanzia fino a 10 anni o 180.000 km, ma servono i tagliandi fatti come previsto.\n\nChiedi il libretto prima di tutto. Lo controllavi già?", "#puretech #peugeot #autousata"),
 ("L", "book", "Vol. 1", "Prima di andare<br><em>a vederla</em>", (1, ["Leggere un annuncio", "Targa e km sul portale", "La telefonata giusta"]), S_BK,
  "📘 Prima di muoverti da casa puoi già scartare metà degli annunci sbagliati.\n\nIl Vol. 1 delle Guide da tasca SmileFix, «Prima di andare a vederla», ti accompagna passo passo: come leggere un annuncio, come controllare targa e chilometri, cosa chiedere al telefono.\n\nPoche pagine, si legge in un caffè. Incluso in Kindle Unlimited.\n🔎 Link in bio.", "#libri #kindle #autousata"),
 ("A", "lot", "Ultima settimana", "Mercedes GLC<br><em>220d 4Matic</em>", GLC, S_AS,
  "🔨 Dall'asta di questa settimana: Mercedes GLC 220d 4Matic, 2021, Premium Plus.\n\n💶 Possiamo portartela a casa con 26.900 € chiavi in mano\n📊 Valore di mercato: 33.000 €\n\nL'asta chiude venerdì 4 dicembre. Per cauzione e documenti servono alcuni giorni: se ti interessa, scrivici entro mercoledì 2.\n\n✍️ Scrivi ASTA in DM.\n\nPrezzo stimato chiavi in mano, servizio incluso, se aggiudicata alla base d'asta. L'esito non è garantito.", "#asteauto #mercedes #glc"),
 ("C", "list", "Visura PRA", "Prima di pagare<br>controlla <em>fermi e ipoteche</em>", ["Si richiede con la targa", "Mostra proprietario e vincoli", "Un fermo blocca il passaggio"], S_SF,
  "Immagina di aver già pagato e di scoprire un fermo amministrativo sull'auto 😬\n\nLa visura PRA si chiede con la sola targa e ti dice chi è il proprietario e se ci sono fermi o ipoteche. Con un vincolo, il passaggio non si fa.\n\nÈ il controllo che tranquillizza di più. Tu l'hai mai fatto?", "#visurapra #passaggiodiproprieta #autousata"),
 # MAR 1/12  D A C L D
 ("D", "defect", "Motore sotto la lente", "Ford 1.0 EcoBoost<br><em>prima del 2018</em>", ("Fiesta · Focus · EcoSport · Kuga", "Cinghia a bagno d'olio nelle prime serie", "Chiedi anno, tagliandi e sostituzione cinghia documentata"), S_EB,
  "La Fiesta o la Focus 1.0 EcoBoost ti piace? Guarda l'anno 📅\n\nSecondo alVolante, gli EcoBoost 1.0 costruiti prima del 2018 hanno la distribuzione a cinghia a bagno d'olio; le versioni mild hybrid hanno la catena. Sull'EcoSport (2017-2024) è sempre a cinghia.\n\nPrima di innamorarti, chiedi i tagliandi e se la cinghia è già stata cambiata.", "#ford #ecoboost #fiesta"),
 ("A", "lot", "Dall'asta", "Kymco AK 550<br><em>maxiscooter</em>", KYM, S_AS,
  "🔨 Per chi va su due ruote: Kymco AK 550, 2021, con ABS.\n\n💶 Possiamo portartelo a casa con 3.500 € chiavi in mano\n📊 Valore di mercato: 6.000 €\n\nL'asta chiude venerdì 18 dicembre: c'è il tempo per valutarlo con calma.\n\n✍️ Scrivi ASTA in DM.\n\nPrezzo stimato chiavi in mano, servizio incluso, se aggiudicato alla base d'asta. L'esito non è garantito.", "#maxiscooter #kymco #asteauto"),
 ("C", "list", "Sul posto", "Avviala tu<br><em>a motore freddo</em>", ["Tocca il cofano: deve essere freddo", "Ascolta i primi 10 secondi", "Guarda il fumo dallo scarico", "Spie che si spengono tutte"], S_SF,
  "Arrivi e il motore è già caldo? 🤔 Tienilo a mente.\n\nMolti difetti si sentono solo a freddo: rumori metallici all'avvio, fumo, minimo irregolare. Chiedi al venditore di non accenderla prima che arrivi tu.\n\n📌 Salva e chiedilo alla prossima visita.", "#autousata #motore #consigliauto"),
 ("L", "book", "Vol. 2", "Il giro<br><em>dell'auto</em>", (2, ["Carrozzeria e ruggine", "Gomme e freni", "Motore e prova su strada"]), S_BK,
  "📗 Quando sei davanti all'auto, l'emozione corre. Il Vol. 2, «Il giro dell'auto», ti tiene con i piedi per terra.\n\n50 controlli in 5 zone: carrozzeria, gomme, freni, motore, prova su strada: una lista da seguire in ordine, con il semaforo verde, giallo e rosso.\n\nTienilo sul telefono mentre giri intorno all'auto. 🔎 Link in bio.", "#libri #checklist #autousata"),
 ("D", "defect", "Motore sotto la lente", "Renault 1.2 TCe<br><em>2012-2019</em>", ("Clio · Captur · Mégane · Qashqai · Juke", "Consumo d'olio, poi rischio sulla catena", "Controlla il livello olio e chiedi la storia dei rabbocchi"), S_TCE,
  "Captur o Qashqai 1.2 benzina tra il 2012 e il 2019? Occhio all'olio 🛢️\n\nIl 1.2 TCe (H5F) è noto per consumare olio; se il livello scende troppo, la catena di distribuzione ne soffre.\n\nTira fuori l'astina: livello e colore ti dicono già molto. Chiedi anche ogni quanto viene rabboccato.", "#renault #nissan #autousata"),
 # MER 2/12  L C D A L
 ("L", "book", "Vol. 3", "Decidere<br><em>e firmare</em>", (3, ["Il semaforo per decidere", "La trattativa", "Pagamento e passaggio"]), S_BK,
  "📙 L'auto ti piace, i controlli sono a posto. E adesso?\n\nIl Vol. 3 è l'ultimo passo: decidere con il semaforo, trattare con argomenti veri, pagare in modo sicuro e fare il passaggio di proprietà senza sorprese.\n\nImmagina di firmare sapendo già di aver pagato il giusto. 🔎 Link in bio.", "#libri #trattativa #autousata"),
 ("C", "list", "Prova su strada", "5 cose da sentire<br><em>in 15 minuti</em>", ["Frizione che stacca in alto?", "Cambio che gratta", "Sterzo dritto in rettilineo", "Freni senza vibrazioni", "Rumori sui dossi"], S_SF,
  "La prova su strada non è un giro per piacere 🛣️\n\nIn 15 minuti senti 5 cose: frizione, cambio, sterzo, freni, sospensioni. Spegni la radio e ascolta: l'auto ti racconta più del venditore.\n\nCosa controlli tu per primo?", "#provasustrada #autousata #consigliauto"),
 ("D", "defect", "Diesel sotto la lente", "BMW 2.0d<br><em>N47</em>", ("Serie 1 · Serie 3 · Serie 5 · X1 · X3", "Catena di distribuzione lato cambio", "Ascolta a freddo: un tintinnio metallico è un segnale"), S_N47,
  "BMW diesel di qualche anno fa? Prima di tutto, ascoltala a freddo 👂\n\nIl 2.0 diesel N47 è citato tra i motori da valutare con attenzione per la catena di distribuzione. Un rumore metallico all'avvio è il segnale da non ignorare.\n\nChiedi la storia dei tagliandi e se la catena è stata sostituita.", "#bmw #diesel #autousata"),
 ("A", "lot", "Scrivici entro oggi", "GLC 220d:<br><em>chiude venerdì</em>", GLC, S_AS,
  "⏰ Ultimo giorno utile per la Mercedes GLC 220d 4Matic del 2021.\n\nPer partecipare servono cauzione e documenti, quindi chi è interessato deve scriverci entro oggi, mercoledì 2 dicembre. L'asta chiude venerdì 4.\n\n💶 26.900 € chiavi in mano · 📊 mercato 33.000 €\n\n✍️ Scrivi ASTA in DM.\n\nStima se aggiudicata alla base d'asta. L'esito non è garantito.", "#asteauto #mercedes #suv"),
 ("L", "quiz", "Quiz", "Quanto ci vuole<br>a leggere un Vol.?", ("Guide da tasca SmileFix", ["2 ore", "Un pomeriggio", "Il tempo di un caffè"], 2), S_BK,
  "Quiz ☕ Quanto tempo serve per leggere una Guida da tasca SmileFix?\n\nRisposta: il tempo di un caffè. Sono pensate per stare sul telefono e aprirle quando servono: da casa (Vol. 1), sul posto (Vol. 2), al momento di firmare (Vol. 3).\n\nQuale ti serve adesso? 1, 2 o 3? 👇", "#quiz #libri #kindleunlimited"),
 # GIO 3/12  A D C L A
 ("A", "list", "Asta spiegata", "Cosa c'è dentro<br>il prezzo <em>chiavi in mano</em>", ["Prezzo di aggiudicazione", "Diritti e spese d'asta", "Passaggio di proprietà", "Ritiro e consegna", "Il nostro servizio"], S_SF,
  "Quando vedi «te la portiamo a casa con…», cosa c'è dentro? 🔑\n\nTutto: l'aggiudicazione, i diritti e le spese d'asta, il passaggio di proprietà, il ritiro e la consegna, e il nostro lavoro. Nessuna voce che spunta dopo.\n\nÈ il numero da confrontare con il valore di mercato. Chiaro così?", "#asteauto #chiaviinmano #autousata"),
 ("D", "defect", "Cambio sotto la lente", "DSG 7 marce<br><em>a secco (DQ200)</em>", ("Polo · Golf · A3 · Ibiza · Fabia", "Prime serie con problemi noti alla meccatronica e frizione", "In prova: partenze in salita e code a passo d'uomo"), S_DSG,
  "Ti piace il cambio automatico DSG? Chiediti quale 🤔\n\nIl 7 marce a frizione a secco (DQ200) ha avuto problemi noti nelle prime serie, con richiami ufficiali; le versioni a bagno d'olio sono considerate più robuste.\n\nIn prova, prova le partenze lente e in salita: strappi e vibrazioni sono il segnale.", "#dsg #volkswagen #cambioautomatico"),
 ("C", "list", "Chilometri", "Km scalati?<br>Il controllo <em>da 2 minuti</em>", ["Portale dell'Automobilista", "Inserisci la targa", "Leggi i km di ogni revisione", "Confronta con il cruscotto"], S_SF,
  "Il contachilometri dice 90.000. L'ultima revisione ne segnava 140.000? 🚩\n\nSul Portale dell'Automobilista, con la sola targa, vedi i km registrati a ogni revisione. Due minuti dal divano.\n\n📌 Salva e fallo prima di ogni visita.", "#kmscalati #revisione #autousata"),
 ("L", "book", "La collana", "3 volumi,<br><em>un metodo</em>", (0, ["Vol. 1 · da casa", "Vol. 2 · sul posto", "Vol. 3 · decidere e firmare"]), S_BK,
  "📚 Un metodo in tre tempi, come si compra davvero un'auto usata.\n\n1️⃣ da casa: annunci, targa, telefonata\n2️⃣ sul posto: carrozzeria, motore, prova\n3️⃣ alla firma: decisione, trattativa, passaggio\n\nGuide da tasca SmileFix, su Amazon in Kindle e cartaceo. 🔎 Link in bio.", "#libri #autousata #guide"),
 ("A", "list", "Asta, se fai da solo", "3 errori<br><em>da evitare</em>", ["Offrire senza leggere la perizia", "Dimenticare diritti e spese", "Non calcolare ritiro e passaggio"], S_SF,
  "All'asta il prezzo base è solo l'inizio 🔨\n\nI 3 errori più comuni di chi partecipa da solo: non leggere la perizia, dimenticare diritti e spese, non mettere nel conto ritiro e passaggio.\n\nSe ti interessa un lotto, scrivici ASTA: facciamo noi il conto completo.", "#asteauto #asta #consigli"),
 # VEN 4/12  C L A D C
 ("C", "list", "Inverno", "Batteria di un'auto<br>usata: <em>3 segnali</em>", ["Avviamento lento a freddo", "Luci che calano all'avvio", "Data sulla batteria"], S_SF,
  "Con il freddo la batteria debole si fa sentire per prima ❄️\n\nAvviamento lento, luci che calano, una batteria di molti anni: segnali da mettere nella trattativa, non da scoprire a gennaio.\n\nLa tua ti ha già dato qualche avviso?", "#batteria #inverno #autousata"),
 ("L", "book", "Idea regalo", "Per chi cerca<br><em>un'auto usata</em>", (3, ["Si legge in un caffè", "Kindle e cartaceo", "Incluso in Kindle Unlimited"]), S_BK,
  "🎁 Conosci qualcuno che a gennaio cambierà auto?\n\nLe Guide da tasca SmileFix sono un regalo piccolo ma utile: tascabili, pratiche, da tenere sul telefono o nel cruscotto.\n\nTagga chi sta cercando 👇 🔎 Link in bio.", "#idearegalo #natale #libri"),
 ("A", "lot", "Fino al 18 dicembre", "Kymco AK 550:<br><em>c'è ancora tempo</em>", KYM, S_AS,
  "🛵 Il Kymco AK 550 del 2021 resta in asta fino al 18 dicembre.\n\n💶 3.500 € chiavi in mano · 📊 mercato 6.000 €\n\nUn maxiscooter per l'anno nuovo, senza girare dieci concessionari. Scrivi ASTA in DM e ti diciamo tutto.\n\nStima se aggiudicato alla base d'asta. L'esito non è garantito.", "#kymco #maxiscooter #moto"),
 ("D", "defect", "Motore sotto la lente", "1.6 THP<br><em>serie 2006-2012</em>", ("Mini Cooper S · Peugeot · Citroën", "Tenditore catena e consumo d'olio", "Chiedi se il tenditore è stato aggiornato"), S_THP,
  "Mini Cooper S o Peugeot 1.6 THP dei primi anni? 🔍\n\nSulle serie 2006-2012 sono segnalati il tenditore della catena e il consumo d'olio. Le versioni dal 2013 hanno il tenditore aggiornato.\n\nChiedi le fatture: se l'intervento è stato fatto, è scritto lì.", "#mini #peugeot #thp"),
 ("C", "list", "Pagamento", "Pagare in modo<br><em>sicuro</em>", ["Bonifico tracciabile, mai acconti a scatola chiusa", "Intestatario = venditore", "Pagamento e passaggio insieme"], S_SF,
  "Il momento più delicato non è la prova, è il pagamento 💳\n\nBonifico tracciabile, conto intestato a chi vende, pagamento e passaggio di proprietà nello stesso momento. Diffida di chi chiede acconti per «bloccare» l'auto senza fartela vedere.\n\nSalva il post e giralo a chi sta comprando.", "#truffe #pagamento #autousata"),
]
IG_BASE = "#auto #motori #automobili #consigliauto #smilefixbroker"

# ---------- FACEBOOK (1080x1350, stile report chiaro) ----------
# (rubrica, kind, testata, titolo, data, fonte, testo)
FB = [
 # LUN  D C A L D
 ("D", "defect", "Difetti comuni", "1.2 PureTech: cosa sapere prima di comprare", ("Peugeot · Citroën · Opel · DS", "Cinghia a bagno d'olio e consumo d'olio", "Garanzia estesa fino a 10 anni o 180.000 km"), S_PT,
  "Il 1.2 PureTech è uno dei motori più diffusi sulle utilitarie usate: 208, 2008, C3, Corsa e molte altre.\n\nIl punto debole noto è la cinghia di distribuzione immersa nell'olio, che si può degradare, insieme a un consumo d'olio eccessivo. Stellantis ha esteso la garanzia fino a 10 anni o 180.000 km, a condizione che la manutenzione sia stata fatta come previsto.\n\nPer questo, su un'auto con questo motore il libretto dei tagliandi vale quasi quanto l'auto.\n\nAvete un PureTech? Com'è andata?"),
 ("C", "list", "Consigli pratici", "Quattro documenti da chiedere prima di muoversi", ["Libretto / carta di circolazione", "Fatture dei tagliandi", "Ultima revisione", "Visura PRA"], S_SF,
  "Prima di fare chilometri per vedere un'auto, chiedete al telefono quattro cose: carta di circolazione, fatture dei tagliandi, ultima revisione e, se possibile, la visura PRA.\n\nChi vende un'auto a posto di solito non ha problemi a mandarle. Se le risposte sono vaghe, meglio saperlo da casa.\n\nVoi cosa chiedete per primo?"),
 ("A", "lot", "Dall'asta", "Mercedes GLC 220d: l'ultima settimana", GLC, S_AS,
  "Mercedes GLC 220d 4Matic, 2021, allestimento Premium Plus.\n\nPossiamo portarla a casa con 26.900 € chiavi in mano, contro un valore di mercato di circa 33.000 €.\n\nL'asta chiude venerdì 4 dicembre. Servono alcuni giorni per cauzione e documenti: chi è interessato ci scriva entro mercoledì 2.\n\nPrezzo stimato chiavi in mano, servizio incluso, se aggiudicata alla base d'asta. L'esito non è garantito.\n🔎 smilefixbroker.com"),
 ("L", "book", "Libri", "Vol. 1: «Prima di andare a vederla»", (1, ["Leggere l'annuncio", "Targa e chilometri", "La telefonata"]), S_BK,
  "Metà degli acquisti sbagliati si possono evitare senza uscire di casa.\n\nIl Vol. 1 delle Guide da tasca SmileFix spiega come leggere un annuncio, come verificare targa e chilometri e cosa chiedere al venditore al telefono.\n\nÈ breve, pratico, e incluso in Kindle Unlimited.\n📚 " + AMZ[1]),
 ("D", "defect", "Difetti comuni", "Ford 1.0 EcoBoost: conta l'anno", ("Fiesta · Focus · EcoSport · Kuga", "Prime serie con cinghia a bagno d'olio", "Mild hybrid: distribuzione a catena"), S_EB,
  "Il 1.0 EcoBoost di Ford ha vinto premi ed è su tantissime Fiesta e Focus usate. Ma l'anno conta.\n\nSecondo alVolante, gli esemplari costruiti prima del 2018 hanno la cinghia a bagno d'olio, mentre le versioni mild hybrid hanno la catena. L'EcoSport (2017-2024) ha sempre la cinghia.\n\nSe ne guardate una, chiedete l'anno esatto e le fatture dei tagliandi."),
 # MAR  A L D C A
 ("A", "lot", "Dall'asta", "Kymco AK 550: maxiscooter del 2021", KYM, S_AS,
  "Per chi si muove su due ruote: Kymco AK 550, 2021, con ABS.\n\nPossiamo portarlo a casa con 3.500 € chiavi in mano, contro un valore di mercato di circa 6.000 €. L'asta chiude il 18 dicembre.\n\nPrezzo stimato chiavi in mano, servizio incluso, se aggiudicato alla base d'asta. L'esito non è garantito.\n🔎 smilefixbroker.com"),
 ("L", "book", "Libri", "Vol. 2: «Il giro dell'auto», 50 controlli", (2, ["Carrozzeria", "Gomme e freni", "Motore e prova"]), S_BK,
  "Davanti all'auto che ci piace, tendiamo a vedere quello che vogliamo vedere.\n\nIl Vol. 2 è una lista da seguire in ordine: carrozzeria e ruggine, gomme e freni, vano motore, prova su strada. Ogni punto con il suo semaforo.\n\n📚 " + AMZ[2]),
 ("D", "defect", "Difetti comuni", "Renault 1.2 TCe: occhio al livello dell'olio", ("Clio · Captur · Mégane · Qashqai · Juke", "Consumo d'olio", "Se l'olio scende, soffre la catena"), S_TCE,
  "Il 1.2 TCe benzina (sigla H5F), montato tra il 2012 e il 2019 su Clio, Captur, Mégane e sulle Nissan Qashqai e Juke, è noto per il consumo d'olio. Quando il livello scende troppo, a risentirne è la catena di distribuzione.\n\nIl controllo più semplice? L'astina dell'olio, e una domanda al venditore: ogni quanto rabbocca?"),
 ("C", "list", "Consigli pratici", "Perché provarla a motore freddo", ["Rumori all'avvio", "Fumo dallo scarico", "Minimo irregolare", "Spie"], S_SF,
  "Un motore caldo nasconde molto. Chiedete al venditore di non accendere l'auto prima del vostro arrivo, toccate il cofano e avviatela voi.\n\nI primi secondi dicono tanto: rumori metallici, fumo, minimo che balla, spie che restano accese.\n\nVi è mai capitato di trovare il motore già caldo?"),
 ("A", "list", "Aste", "Asta: cosa entra nel prezzo finale", ["Aggiudicazione", "Diritti e spese d'asta", "Passaggio", "Ritiro e consegna"], S_SF,
  "Il prezzo base di un'asta non è il prezzo che si paga. Ci sono i diritti d'asta, le spese, il passaggio di proprietà, il ritiro del veicolo e la consegna.\n\nPer questo noi indichiamo sempre un prezzo chiavi in mano, con tutto dentro, da confrontare con il valore di mercato.\n\nAvete mai partecipato a un'asta?"),
 # MER  C D L A C
 ("C", "list", "Consigli pratici", "Prova su strada: cinque cose da ascoltare", ["Frizione", "Cambio", "Sterzo", "Freni", "Sospensioni"], S_SF,
  "Spegnete la radio. In un quarto d'ora di prova su strada si sentono cinque cose: una frizione che stacca troppo in alto, un cambio che gratta, uno sterzo che tira, freni che vibrano, colpi sulle buche.\n\nNessuna è per forza un motivo per rinunciare: è un argomento per la trattativa."),
 ("D", "defect", "Difetti comuni", "BMW N47: il diesel da ascoltare a freddo", ("Serie 1 · Serie 3 · Serie 5 · X1 · X3", "Catena di distribuzione", "Tintinnio metallico all'avvio"), S_N47,
  "Il 2.0 diesel BMW N47 è spesso citato tra i motori da valutare con attenzione per la catena di distribuzione.\n\nIl segnale da cercare è un rumore metallico all'avvio a freddo. Chiedete la storia dei tagliandi e se la catena è già stata sostituita: è un'informazione che cambia il valore dell'auto."),
 ("L", "book", "Libri", "Vol. 3: decidere, trattare, firmare", (3, ["Il semaforo", "La trattativa", "Pagamento e passaggio"]), S_BK,
  "Il Vol. 3 chiude il metodo: come decidere senza farsi prendere dalla fretta, come trattare con argomenti concreti, come pagare in sicurezza e fare il passaggio di proprietà.\n\n📚 " + AMZ[3]),
 ("A", "lot", "Dall'asta", "GLC 220d: oggi l'ultimo giorno per scriverci", GLC, S_AS,
  "Chi è interessato alla Mercedes GLC 220d 4Matic del 2021 deve scriverci entro oggi: servono alcuni giorni per cauzione e documenti, e l'asta chiude venerdì 4 dicembre.\n\n26.900 € chiavi in mano, valore di mercato circa 33.000 €.\n\nStima se aggiudicata alla base d'asta. L'esito non è garantito.\n🔎 smilefixbroker.com"),
 ("C", "list", "Consigli pratici", "La visura PRA in tre righe", ["Si chiede con la targa", "Mostra proprietario e vincoli", "Con un fermo, niente passaggio"], S_SF,
  "La visura PRA si richiede con la sola targa e mostra intestatario, fermi amministrativi e ipoteche. Se c'è un fermo, il passaggio di proprietà non si può fare.\n\nMeglio saperlo prima di dare un euro."),
 # GIO  L A C D L
 ("L", "book", "Libri", "Tre volumi, un metodo", (0, ["Da casa", "Sul posto", "Alla firma"]), S_BK,
  "Le Guide da tasca SmileFix seguono l'ordine reale di un acquisto: da casa, sul posto, alla firma. Tre volumi brevi, in Kindle e cartaceo, inclusi in Kindle Unlimited.\n\n📚 Vol. 1 " + AMZ[1] + "\n📚 Vol. 2 " + AMZ[2] + "\n📚 Vol. 3 " + AMZ[3]),
 ("A", "list", "Aste", "Tre errori di chi va all'asta da solo", ["Non leggere la perizia", "Dimenticare le spese", "Non contare ritiro e passaggio"], S_SF,
  "All'asta si risparmia, ma solo se il conto è completo. Gli errori più frequenti: offrire senza aver letto la perizia, dimenticare diritti e spese, non calcolare ritiro e passaggio.\n\nSe vedete un lotto che vi interessa, scriveteci ASTA: vi diciamo il prezzo chiavi in mano."),
 ("C", "list", "Consigli pratici", "Chilometri: il controllo dal divano", ["Portale dell'Automobilista", "Targa", "Km a ogni revisione"], S_SF,
  "Sul Portale dell'Automobilista, inserendo la targa, si vedono i chilometri registrati a ogni revisione. Se il cruscotto segna meno dell'ultima revisione, c'è un problema.\n\nDue minuti, prima di ogni visita."),
 ("D", "defect", "Difetti comuni", "DSG a secco: quale cambio c'è sotto", ("Polo · Golf · A3 · Ibiza · Fabia", "DQ200 a frizione a secco", "Prime serie con richiami"), S_DSG,
  "Non tutti i DSG sono uguali. Il 7 marce a frizione a secco (DQ200), montato su molte compatte del gruppo Volkswagen, ha avuto problemi noti nelle prime serie, con richiami ufficiali. Le versioni a bagno d'olio sono considerate più robuste.\n\nIn prova: partenze lente, in salita e in coda. Strappi o vibrazioni sono il segnale."),
 ("L", "quiz", "Quiz", "Quale volume vi serve adesso?", ("Guide da tasca SmileFix", ["Vol. 1 · sto guardando annunci", "Vol. 2 · vado a vederla", "Vol. 3 · devo decidere"], -1), S_BK,
  "Domanda per chi sta cercando un'auto: a che punto siete?\n\n1️⃣ Sto guardando gli annunci\n2️⃣ Vado a vederla questa settimana\n3️⃣ Devo decidere e firmare\n\nRispondete con il numero: vi diciamo da dove partire."),
 # VEN  A C D L A
 ("A", "lot", "Dall'asta", "Kymco AK 550: in asta fino al 18 dicembre", KYM, S_AS,
  "Il Kymco AK 550 del 2021 resta in asta fino al 18 dicembre. 3.500 € chiavi in mano, valore di mercato circa 6.000 €.\n\nStima se aggiudicato alla base d'asta. L'esito non è garantito.\n🔎 smilefixbroker.com"),
 ("C", "list", "Consigli pratici", "Batteria: i segnali da cogliere d'inverno", ["Avviamento lento", "Luci che calano", "Data della batteria"], S_SF,
  "D'inverno una batteria stanca si scopre subito. Su un'auto usata guardate l'avviamento a freddo, le luci del cruscotto all'avvio e la data stampata sulla batteria.\n\nUna batteria da cambiare è una spesa da mettere nella trattativa."),
 ("D", "defect", "Difetti comuni", "1.6 THP: le serie da controllare", ("Mini Cooper S · Peugeot · Citroën", "Tenditore della catena", "Consumo d'olio"), S_THP,
  "Sul 1.6 THP delle serie 2006-2012, montato su Mini Cooper S e su diverse Peugeot e Citroën, sono segnalati problemi al tenditore della catena e consumo d'olio. Dal 2013 il tenditore è stato aggiornato.\n\nLe fatture dicono se l'intervento è stato fatto."),
 ("L", "book", "Libri", "Un regalo utile per chi cambia auto", (3, ["Tascabili", "Kindle e cartaceo", "Kindle Unlimited"]), S_BK,
  "Avete in famiglia qualcuno che a gennaio cambierà auto? Le Guide da tasca SmileFix sono un pensiero piccolo e concreto.\n\n📚 " + AMZ[1]),
 ("A", "list", "Aste", "Asta: chi può partecipare", ["Anche i privati", "Serve una cauzione", "Servono alcuni giorni"], S_SF,
  "Molti pensano che le aste di veicoli siano solo per i commercianti. Non è così: possono partecipare anche i privati, versando una cauzione e preparando i documenti in anticipo.\n\nIl tempo è la cosa che manca più spesso. Per questo, quando vedete un lotto, scriveteci subito."),
]

# ---------- TELEGRAM (09:00) ----------
TG = [
 ("2026-11-30", "D", "🔍 1.2 PureTech, cosa sapere", ["Cinghia di distribuzione a bagno d'olio", "Consumo d'olio segnalato", "Garanzia estesa: 10 anni o 180.000 km", "Condizione: tagliandi come previsto", "Prima cosa da chiedere: il libretto"], S_PT),
 ("2026-12-01", "C", "📞 La telefonata prima della visita", ["Carta di circolazione", "Fatture dei tagliandi", "Ultima revisione", "Visura PRA", "Perché vende?"], S_SF),
 ("2026-12-02", "A", "🔨 Asta: il conto completo", ["Aggiudicazione", "Diritti e spese d'asta", "Passaggio di proprietà", "Ritiro e consegna", "Confronto con il mercato"], S_SF),
 ("2026-12-03", "L", "📚 Guide da tasca SmileFix", ["Vol. 1: le verifiche da casa", "Vol. 2: i controlli sul posto", "Vol. 3: decidere e firmare", "Kindle e cartaceo", "Inclusi in Kindle Unlimited"], "smilefixbroker.com/link"),
 ("2026-12-04", "D", "⚙️ Motori da valutare con attenzione", ["1.2 PureTech (cinghia a bagno d'olio)", "1.0 EcoBoost prima del 2018", "1.2 TCe 2012-2019 (olio)", "BMW N47 (catena)", "1.6 THP 2006-2012 (tenditore)"], "Fonti: Stellantis, alVolante, HDmotori"),
 ("2026-12-05", "C", "❄️ Auto usata d'inverno", ["Avviamento a freddo", "Batteria: data e luci", "Gomme invernali o 4 stagioni", "Spazzole e liquido", "Riscaldamento e lunotto"], S_SF),
]

# ---------- PINTEREST (09:00 lun-ven) ----------
PIN = [
 ("2026-11-30", "C", "Auto usata: i documenti da chiedere prima di vederla", ["Carta di circolazione", "Fatture dei tagliandi", "Ultima revisione", "Visura PRA", "Certificato di proprietà"], S_SF,
  "Checklist dei documenti da chiedere al venditore prima di andare a vedere un'auto usata: libretto, tagliandi, revisione, visura PRA. #autousata #checklist #documentiauto"),
 ("2026-12-01", "D", "Motori da controllare prima di comprare un'auto usata", ["1.2 PureTech: cinghia a bagno d'olio", "1.0 EcoBoost prima del 2018", "1.2 TCe 2012-2019: olio", "BMW N47: catena", "1.6 THP 2006-2012: tenditore"], "Fonti: Stellantis, alVolante",
  "Cinque motori con difetti noti da verificare sulle auto usate: PureTech, EcoBoost 1.0, TCe 1.2, BMW N47, 1.6 THP. Cosa chiedere e cosa controllare. #motori #autousata #difetti"),
 ("2026-12-02", "C", "Prova su strada di un'auto usata: 5 cose da ascoltare", ["Frizione che stacca in alto", "Cambio che gratta", "Sterzo che tira", "Freni che vibrano", "Rumori sui dossi"], S_SF,
  "Guida alla prova su strada di un'auto usata: frizione, cambio, sterzo, freni e sospensioni in 15 minuti. #provasustrada #autousata #consigliauto"),
 ("2026-12-03", "L", "Comprare un'auto usata in 3 tempi", ["Da casa: annunci e targa", "Sul posto: carrozzeria e motore", "Alla firma: trattativa e passaggio", "Guide da tasca SmileFix", "Kindle e cartaceo"], S_BK,
  "Il metodo in tre tempi per comprare un'auto usata: verifiche da casa, controlli sul posto, decisione e firma. Guide da tasca SmileFix su Amazon. #libri #autousata #guide"),
 ("2026-12-04", "C", "Pagare un'auto usata in sicurezza", ["Bonifico tracciabile", "Conto intestato al venditore", "Niente acconti a scatola chiusa", "Pagamento e passaggio insieme", "Visura PRA prima di pagare"], S_SF,
  "Come pagare un'auto usata tra privati senza rischi: bonifico tracciabile, intestatario, passaggio contestuale, visura PRA. #truffe #autousata #pagamento"),
]

# ---------- STORIE 1080x1920 (12:30) ----------
ST = [
 ("2026-11-30", "C", "Sondaggio", "Al telefono chiedi i tagliandi?", ["Sempre", "A volte", "Mai pensato"], "Prima di partire: 4 documenti"),
 ("2026-12-01", "D", "Quiz", "EcoBoost 1.0 a cinghia fino al…", ["A · 2014", "B · 2018", "Risposta: B (alVolante)"], "Difetto comune della settimana"),
 ("2026-12-02", "A", "Ultimo giorno", "GLC 220d: scrivici entro oggi", ["26.900 € chiavi in mano", "Mercato 33.000 €", "Chiude venerdì 4/12"], "Stima se aggiudicata alla base"),
 ("2026-12-03", "L", "Domanda", "A che punto sei?", ["1 · guardo annunci", "2 · vado a vederla", "3 · devo firmare"], "Guide da tasca SmileFix"),
 ("2026-12-04", "C", "Sondaggio", "La tua batteria ha più di 4 anni?", ["Sì", "No", "Non lo so"], "Inverno: 3 segnali"),
]

# ---------- THREADS (Metricool, 13:00 mar-sab) ----------
TH = [
 ("2026-12-01T13:00:00", "C", "Domanda sincera: quando vai a vedere un'auto usata e il motore è già caldo, glielo fai notare al venditore o lasci correre? 🤔\n\nIo chiederei sempre di trovarla fredda: i primi 10 secondi dicono più di mezz'ora di chiacchiere."),
 ("2026-12-02T13:00:00", "D", "Se hai un 1.2 PureTech: sapevi che Stellantis ha esteso la garanzia fino a 10 anni o 180.000 km per cinghia e consumo d'olio? Serve però la manutenzione fatta come previsto.\n\nTu i tagliandi li fai in rete o dal tuo meccanico?"),
 ("2026-12-03T13:00:00", "A", "All'asta il prezzo base è solo l'inizio. Diritti, spese, passaggio, ritiro: chi non li mette nel conto si ritrova a pagare più del previsto.\n\nHai mai partecipato a un'asta di auto? Com'è andata?"),
 ("2026-12-04T13:00:00", "L", "Le Guide da tasca SmileFix si leggono nel tempo di un caffè ☕\nVol. 1 da casa, Vol. 2 sul posto, Vol. 3 alla firma.\n\nQuale ti servirebbe adesso?"),
 ("2026-12-05T13:00:00", "C", "Regola semplice per pagare un'auto usata tra privati: bonifico tracciabile, conto intestato a chi vende, passaggio di proprietà nello stesso momento.\n\nAggiungeresti qualcosa?"),
]

# ---------- SOCIAL PROFESSIONALI: SOLO ANALISI DI MERCATO ----------
BS = [
 ("2026-11-30", "ACEA, settembre 2026: 971.048 auto nuove immatricolate nell'UE (+9,3%), 8.517.059 nei nove mesi (+5,7%). Le BEV sono al 22,7% e superano la benzina: la seconda alimentazione dietro le ibride. #auto"),
 ("2026-12-01", "Osservatorio AutoScout24: passaggi di proprietà gen-ago 2026 a 2.092.204 (-0,5%), prezzo medio degli annunci 21.540 € (-2,8%). L'usato vale il 64,7% del mercato: volumi stabili, prezzi in lenta correzione."),
 ("2026-12-02", "AUTO1 Group Price Index, ottobre 2026: 132,0 punti, -0,9% su settembre (133,2). I prezzi all'ingrosso dell'usato in Europa continuano a scendere, ma da livelli storicamente alti. #usato"),
 ("2026-12-03", "Lombardia, Osservatorio AutoScout24: prezzo medio delle auto usate in vendita 22.620 € nei primi otto mesi 2026, -2,7% sul 2025. Più alto della media nazionale (21.540 €), stessa direzione."),
 ("2026-12-04", "AutoScout24: tra il 2019 e il 2025 i prezzi medi delle auto usate in Italia sono saliti del 39,8%. Il calo del 2025-2026 (-3,4% e -2,8%) corregge solo una piccola parte dell'aumento. #mercatoauto"),
]
XP = [
 ("2026-11-30T12:00:00+01:00", "Mercato auto UE, settembre 2026:\n📈 971.048 immatricolazioni (+9,3%)\n📊 gen-set: 8.517.059 (+5,7%)\n⚡ ibride 36,2%\n🔋 BEV 22,7%\n\nFonte: ACEA"),
 ("2026-12-02T12:00:00+01:00", "Usato in Italia, gen-ago 2026:\n🔁 2.092.204 passaggi (-0,5%)\n💶 prezzo medio annunci 21.540 € (-2,8%)\n📍 Lombardia 22.620 € (-2,7%)\n\nFonte: Osservatorio AutoScout24 su dati ACI"),
 ("2026-12-04T12:00:00+01:00", "Prezzi dell'usato, il quadro lungo:\n📈 2019-2025: +39,8% (AutoScout24)\n📉 ottobre 2026: indice AUTO1 a 132,0 (-0,9% m/m)\n\nLa correzione c'è, ma è lenta."),
]
MA = [
 ("2026-12-01T10:00:00+01:00", "ACEA: immatricolazioni UE gen-set 2026 a 8.517.059 (+5,7%), settembre +9,3%. Le auto a batteria raggiungono il 22,7% e superano la benzina; le ibride restano prime con circa il 36%. #auto #mobilità"),
 ("2026-12-03T10:00:00+01:00", "Usato in Italia (Osservatorio AutoScout24 su dati ACI): 2.092.204 passaggi gen-ago 2026 (-0,5%), prezzo medio 21.540 € (-2,8%). Secondo ACI, gen-set 2026: 188 usate ogni 100 nuove. #auto #usato"),
 ("2026-12-05T10:00:00+01:00", "Difetti noti e valore residuo: per il 1.2 PureTech Stellantis ha esteso la garanzia fino a 10 anni o 180.000 km (cinghia a bagno d'olio, consumo olio), legata alla manutenzione in rete. Sull'usato la documentazione dei tagliandi pesa sul valore. #auto"),
]
LI = [
 ("2026-12-01T08:45:00+01:00",
  "Il mercato europeo dell'auto accelera, quello italiano dell'usato si assesta.\n\nSecondo ACEA, a settembre 2026 nell'UE sono state immatricolate 971.048 auto nuove (+9,3%) e 8.517.059 nei primi nove mesi (+5,7%). Le auto a batteria sono al 22,7% e superano la benzina; le ibride restano la prima alimentazione con circa il 36%.\n\nIn Italia, l'Osservatorio AutoScout24 su dati ACI registra 2.092.204 passaggi di proprietà tra gennaio e agosto (-0,5%) e un prezzo medio degli annunci di 21.540 € (-2,8%). L'usato vale il 64,7% del mercato.\n\nLa mia lettura: volumi stabili e prezzi in lenta discesa. Ma dal 2019 al 2025 i prezzi medi dell'usato sono saliti del 39,8%: la correzione in corso è ancora piccola rispetto all'aumento.\n\nVoi state vedendo trattative più aperte sul prezzo?\n\n#automotive #mercatoauto #usato"),
 ("2026-12-03T08:45:00+01:00",
  "Difetti noti e valore residuo: un tema sottovalutato nell'usato.\n\nPer il 1.2 PureTech Stellantis ha esteso la garanzia fino a 10 anni o 180.000 km per degrado della cinghia a bagno d'olio e consumo d'olio, a condizione che la manutenzione sia stata eseguita come previsto. Altri motori diffusi sono spesso citati per criticità note: il 1.0 EcoBoost a cinghia (fino al 2018), il 1.2 TCe H5F (2012-2019), il diesel BMW N47.\n\nTre conseguenze per il mercato:\n• la documentazione dei tagliandi diventa parte del valore dell'auto\n• a parità di modello, anno e motorizzazione spostano il prezzo più dei chilometri\n• le reti ufficiali possono valorizzare l'usato con garanzie legate al difetto noto\n\nNel prezzo di un'auto usata, la storia conta quanto la scheda tecnica.\n\nFonti: Stellantis, alVolante, HDmotori.\n\n#automotive #usato #aftersales"),
]

# ---------- REDDIT (Enea pubblica, 19:30 lun/mer/ven) ----------
RD = [
 ("2026-11-30", "r/Automobili", "Prezzi dell'usato: +39,8% dal 2019, -2,8% nel 2026. Ho fatto i conti, quanto è davvero sceso?",
  "Ho messo insieme un po' di dati pubblici.\n\n- AutoScout24: dal 2019 al 2025 il prezzo medio delle auto usate in Italia è salito del 39,8%\n- Nel 2025 è sceso del 3,4%, nei primi 8 mesi del 2026 di un altro 2,8% (media annunci 21.540 €)\n- In Lombardia la media è 22.620 € (-2,7%)\n\nSe faccio 100 nel 2019, siamo arrivati a ~140 nel 2025 e oggi saremmo intorno a ~131. In pratica abbiamo recuperato circa un quarto dell'aumento.\n\nVoi state trovando prezzi più trattabili o la sensazione è che non sia cambiato niente?"),
 ("2026-12-02", "r/Italia (flair Discussione) o r/Automobili", "Le elettriche in Europa sono al 22,7% e superano la benzina. In Italia?",
  "Dati ACEA gennaio-settembre 2026: nell'UE le auto a batteria sono il 22,7% delle immatricolazioni e hanno superato la benzina; le ibride restano prime (~36%). Settembre +9,3%, nove mesi +5,7%.\n\nIn Italia, a ottobre, le elettriche pure erano al 6,1% (UNRAE). Un divario enorme.\n\nSecondo voi è una questione di prezzo, di colonnine o di abitudini?"),
 ("2026-12-04", "r/Automobili", "Motori con difetti noti: quanto pesano davvero sul prezzo dell'usato?",
  "Domanda per chi compra o vende usato.\n\nPer il 1.2 PureTech c'è un'estensione di garanzia fino a 10 anni/180.000 km (cinghia a bagno d'olio e consumo olio), ma legata ai tagliandi. Si parla spesso anche di EcoBoost 1.0 pre-2018, 1.2 TCe 2012-2019 e BMW N47.\n\nVi è capitato di vedere uno sconto reale su auto con questi motori, o il mercato li prezza come gli altri?"),
]

# ---------- VIDEO (senza voce) ----------
# scene: hook(kick,title) list(title,items) big(kick,num,text) defect(engine,models,problem,check) book(vol,title,items)
#        lot(name,sub,price,market,close) quiz(q,opts,ok) cine(img,kick,title)  -> sempre chiusura fissa automatica
# (id, rubrica, scene, didascalia)
TT_TAGS = "#auto #motori #autotok #imparacontiktok #automobili"
TT = [
 # LUN 30
 ("t01", "D", [("hook", "Difetto comune", "1.2 PureTech:<br><em>cosa sapere</em>"), ("defect", "1.2 PureTech", "208 · C3 · Corsa · 2008", "Cinghia a bagno d'olio + consumo olio", "Garanzia fino a 10 anni / 180.000 km"), ("list", "Prima di comprare", ["Libretto tagliandi", "Tagliandi come previsto", "Livello dell'olio"])],
  "1.2 PureTech usato: cosa controllare 🔍 Fonte: Stellantis"),
 ("t02", "A", [("cine", "glc", "Dall'asta", "Mercedes GLC<br><em>220d 4Matic</em>"), ("lot",) + GLC, ("clip", "keys", "Immagina", "di ritirarla<br><em>sotto casa</em>"), ("big", "Per partecipare", "entro mer 2/12", "servono cauzione e documenti")],
  "GLC 220d dall'asta: 26.900 € chiavi in mano 🔨 Stima se aggiudicata alla base"),
 ("t03", "C", [("quiz", "Cosa chiedi PRIMA di partire?", ["Il colore", "I tagliandi", "Se è lavata"], 1), ("list", "I 4 documenti", ["Libretto", "Tagliandi", "Revisione", "Visura PRA"])],
  "Auto usata: 4 documenti da chiedere al telefono 📞"),
 ("t04", "L", [("cine", "v1", "Guide da tasca", "Prima di andare<br><em>a vederla</em>"), ("book", 1, "Prima di andare a vederla", ["Leggere l'annuncio", "Targa e km", "La telefonata"]), ("big", "Si legge in", "1 caffè", "incluso in Kindle Unlimited")],
  "📘 Vol. 1: Prima di andare a vederla. Link in bio"),
 # MAR 1
 ("t05", "D", [("hook", "Ford 1.0 EcoBoost", "Guarda <em>l'anno</em>"), ("defect", "1.0 EcoBoost", "Fiesta · Focus · EcoSport", "Prima del 2018: cinghia a bagno d'olio", "Mild hybrid: catena"), ("quiz", "EcoSport 2017-2024?", ["Catena", "Sempre cinghia"], 1)],
  "Ford EcoBoost 1.0 usato: conta l'anno 📅 Fonte: alVolante"),
 ("t06", "A", [("cine", "kym", "Dall'asta", "Kymco AK 550<br><em>maxiscooter</em>"), ("lot",) + KYM, ("clip", "scooter_end", "Immagina", "il primo giro<br><em>dell'anno</em>"), ("big", "C'è tempo fino al", "18/12", "per valutarlo con calma")],
  "Kymco AK 550 dall'asta: 3.500 € chiavi in mano 🛵"),
 ("t07", "C", [("hook", "Il motore è già caldo?", "<em>Tienilo a mente</em>"), ("list", "A freddo senti", ["Rumori all'avvio", "Fumo", "Minimo irregolare", "Spie"])],
  "Perché provare l'auto usata a motore freddo ❄️"),
 ("t08", "L", [("cine", "v2", "Guide da tasca", "Il giro<br><em>dell'auto</em>"), ("book", 2, "Il giro dell'auto", ["50 controlli in 5 zone", "Carrozzeria", "Gomme e freni", "Motore e prova"]), ("big", "Con il", "semaforo", "verde · giallo · rosso")],
  "📗 Vol. 2: Il giro dell'auto. Link in bio"),
 # MER 2
 ("t09", "D", [("hook", "1.2 TCe benzina", "Occhio <em>all'olio</em>"), ("defect", "Renault 1.2 TCe", "Clio · Captur · Qashqai", "Consumo d'olio 2012-2019", "Olio basso = catena a rischio"), ("list", "Controlla", ["Astina dell'olio", "Rabbocchi frequenti?"])],
  "Renault/Nissan 1.2 TCe: il controllo dell'olio 🛢️"),
 ("t10", "A", [("cine", "glc", "Ultimo giorno", "GLC 220d:<br><em>scrivici oggi</em>"), ("lot",) + GLC, ("clip", "keys", "Immagina", "di ritirarla<br><em>sotto casa</em>")],
  "GLC 220d: ultimo giorno per scriverci ⏰"),
 ("t11", "C", [("hook", "Prova su strada", "Spegni <em>la radio</em>"), ("list", "Ascolta", ["Frizione", "Cambio", "Sterzo", "Freni", "Sospensioni"])],
  "Prova su strada: 5 cose da ascoltare 🛣️"),
 ("t12", "L", [("cine", "v3", "Guide da tasca", "Decidere<br><em>e firmare</em>"), ("book", 3, "Decidere e firmare", ["Il semaforo", "La trattativa", "Pagamento e passaggio"])],
  "📙 Vol. 3: decidere e firmare. Link in bio"),
 # VEN 4
 ("t13", "D", [("hook", "BMW diesel", "Ascoltala <em>a freddo</em>"), ("defect", "BMW 2.0d N47", "Serie 1 · Serie 3 · X1", "Catena di distribuzione", "Tintinnio metallico all'avvio")],
  "BMW N47: il rumore da non ignorare 👂"),
 ("t14", "A", [("cine", "kym", "Fino al 18/12", "Kymco AK 550"), ("lot",) + KYM, ("clip", "scooter_end", "Immagina", "il primo giro<br><em>dell'anno</em>")],
  "Kymco AK 550: in asta fino al 18 dicembre 🛵"),
 ("t15", "C", [("quiz", "Km scalati: dove controlli?", ["Sul cruscotto", "Portale dell'Automobilista", "Chiedi al venditore"], 1), ("list", "In 2 minuti", ["Inserisci la targa", "Km a ogni revisione", "Confronta"])],
  "Km scalati: il controllo da 2 minuti 🚩"),
 ("t16", "L", [("cine", "all", "Idea regalo", "Per chi cambia<br><em>auto a gennaio</em>"), ("list", "Guide da tasca", ["Vol. 1 · da casa", "Vol. 2 · sul posto", "Vol. 3 · alla firma"])],
  "🎁 Un regalo utile per chi cerca un'auto usata"),
 # SAB 5
 ("t17", "C", [("hook", "Pagare l'auto usata", "Senza <em>sorprese</em>"), ("list", "Regole", ["Bonifico tracciabile", "Conto del venditore", "Passaggio contestuale"])],
  "Come pagare un'auto usata in sicurezza 💳"),
 ("t18", "D", [("hook", "DSG a secco", "Quale cambio <em>c'è sotto?</em>"), ("defect", "DSG 7 DQ200", "Polo · Golf · A3 · Ibiza", "Prime serie con problemi noti", "Prova: partenze in salita")],
  "DSG DQ200: cosa provare prima di comprare ⚙️"),
 ("t19", "A", [("hook", "All'asta da solo?", "<em>3 errori</em>"), ("list", "Non fare così", ["Offrire senza perizia", "Scordare le spese", "Ignorare ritiro e passaggio"])],
  "Asta auto: 3 errori da evitare 🔨"),
 ("t20", "L", [("cine", "all", "Guide da tasca", "3 volumi,<br><em>un metodo</em>"), ("book", 0, "La collana", ["Da casa", "Sul posto", "Alla firma"])],
  "📚 Guide da tasca SmileFix: il metodo completo"),
]

YT_TAGS = "#auto #autousate #motori"
YT = [
 # LUN 30
 ("y01", "C", [("hook", "Auto usata", "Prima di <em>partire</em>"), ("list", "Chiedi al telefono", ["Carta di circolazione", "Fatture dei tagliandi", "Ultima revisione", "Visura PRA"])],
  "Auto usata: i documenti da chiedere prima di vederla #shorts", "Quattro documenti da farsi mandare dal venditore prima di andare a vedere un'auto usata."),
 ("y02", "D", [("hook", "Difetti comuni", "Il 1.2 <em>PureTech</em>"), ("defect", "1.2 PureTech", "Peugeot · Citroën · Opel · DS", "Cinghia a bagno d'olio, consumo olio", "Garanzia estesa 10 anni / 180.000 km"), ("list", "Condizione", ["Manutenzione come previsto", "Conserva le fatture"])],
  "1.2 PureTech usato: difetto e garanzia estesa #shorts", "Stellantis ha esteso la garanzia sui PureTech 1.0 e 1.2 fino a 10 anni o 180.000 km per degrado della cinghia e consumo d'olio (fonte: Stellantis)."),
 ("y03", "L", [("cine", "v1", "Guide da tasca SmileFix", "Vol. 1"), ("book", 1, "Prima di andare a vederla", ["Leggere un annuncio", "Targa e chilometri", "La telefonata giusta"])],
  "Auto usata: prima di andare a vederla (Vol. 1) #shorts", "Guide da tasca SmileFix, Vol. 1.\n\n📚 " + AMZ[1]),
 ("y04", "A", [("cine", "glc", "Dall'asta", "Mercedes GLC 220d"), ("lot",) + GLC, ("clip", "keys", "Immagina", "di ritirarla<br><em>sotto casa</em>")],
  "Mercedes GLC 220d dall'asta: prezzo chiavi in mano #shorts", "Mercedes GLC 220d 4Matic 2021: 26.900 € chiavi in mano stimati, valore di mercato 33.000 €. Stima se aggiudicata alla base d'asta; esito non garantito."),
 # MAR 1
 ("y05", "D", [("hook", "Ford EcoBoost 1.0", "Cinghia <em>o catena?</em>"), ("defect", "1.0 EcoBoost", "Fiesta · Focus · Kuga · EcoSport", "Prima del 2018: cinghia a bagno d'olio", "Mild hybrid: catena")],
  "Ford 1.0 EcoBoost: cinghia o catena? #shorts", "Secondo alVolante gli EcoBoost 1.0 costruiti prima del 2018 hanno la cinghia a bagno d'olio, le versioni mild hybrid la catena."),
 ("y06", "A", [("cine", "kym", "Dall'asta", "Kymco AK 550"), ("lot",) + KYM],
  "Kymco AK 550 dall'asta #shorts", "Kymco AK 550 2021 ABS: 3.500 € chiavi in mano stimati, valore di mercato 6.000 €. Asta fino al 18/12; esito non garantito."),
 ("y07", "C", [("hook", "Visura PRA", "Fermi <em>e ipoteche</em>"), ("list", "Cosa ti dice", ["Chi è il proprietario", "Fermi amministrativi", "Ipoteche"]), ("big", "Con un fermo", "STOP", "il passaggio non si fa")],
  "Visura PRA: cosa controllare prima di pagare #shorts", "La visura PRA si chiede con la targa e mostra proprietario, fermi e ipoteche."),
 ("y08", "L", [("cine", "v2", "Guide da tasca SmileFix", "Vol. 2"), ("book", 2, "Il giro dell'auto: 50 controlli", ["Carrozzeria e ruggine", "Gomme e freni", "Motore e prova"])],
  "Auto usata: il giro dell'auto in 50 controlli (Vol. 2) #shorts", "Guide da tasca SmileFix, Vol. 2.\n\n📚 " + AMZ[2]),
 # MER 2
 ("y09", "A", [("hook", "Asta", "Cosa c'è <em>nel prezzo?</em>"), ("list", "Chiavi in mano", ["Aggiudicazione", "Diritti e spese", "Passaggio", "Ritiro e consegna", "Servizio"])],
  "Asta auto: cosa include il prezzo chiavi in mano #shorts", "Le voci del prezzo chiavi in mano di un veicolo all'asta."),
 ("y10", "D", [("hook", "Renault 1.2 TCe", "Il problema <em>dell'olio</em>"), ("defect", "1.2 TCe H5F", "Clio · Captur · Mégane · Qashqai · Juke", "Consumo d'olio (2012-2019)", "Olio basso: catena a rischio")],
  "Renault 1.2 TCe: consumo d'olio e catena #shorts", "Il 1.2 TCe H5F (2012-2019) è noto per il consumo d'olio, che può compromettere la catena (fonti: alVolante, HDmotori)."),
 ("y11", "C", [("hook", "Prova su strada", "<em>15 minuti</em>"), ("list", "Cosa sentire", ["Frizione", "Cambio", "Sterzo", "Freni", "Sospensioni"])],
  "Prova su strada dell'auto usata: la checklist #shorts", "Cinque cose da verificare durante la prova su strada."),
 ("y12", "L", [("cine", "v3", "Guide da tasca SmileFix", "Vol. 3"), ("book", 3, "Decidere e firmare", ["Il semaforo", "La trattativa", "Pagamento e passaggio"])],
  "Auto usata: decidere e firmare (Vol. 3) #shorts", "Guide da tasca SmileFix, Vol. 3.\n\n📚 " + AMZ[3]),
 # GIO 3
 ("y13", "D", [("hook", "BMW N47", "Il diesel <em>da ascoltare</em>"), ("defect", "2.0d N47", "Serie 1 · Serie 3 · Serie 5 · X1 · X3", "Catena di distribuzione", "Rumore metallico a freddo")],
  "BMW N47: cosa controllare #shorts", "Il diesel BMW N47 è citato tra i motori da valutare con attenzione per la catena di distribuzione (fonti: alVolante, Everyeye)."),
 ("y14", "C", [("hook", "Km scalati", "Il controllo <em>gratis</em>"), ("list", "Portale dell'Automobilista", ["Inserisci la targa", "Km di ogni revisione", "Confronta con il cruscotto"])],
  "Km scalati: come scoprirli in 2 minuti #shorts", "Con la targa, sul Portale dell'Automobilista si vedono i km registrati a ogni revisione."),
 ("y15", "A", [("hook", "Aste auto", "Chi può <em>partecipare?</em>"), ("list", "Da sapere", ["Anche i privati", "Serve una cauzione", "Servono alcuni giorni"])],
  "Aste auto: possono partecipare i privati? #shorts", "Alle aste di veicoli possono partecipare anche i privati, con cauzione e documenti preparati in anticipo."),
 ("y16", "L", [("cine", "all", "Guide da tasca SmileFix", "La collana"), ("book", 0, "Tre volumi, un metodo", ["Da casa", "Sul posto", "Alla firma"])],
  "Comprare un'auto usata in 3 tempi #shorts", "Le Guide da tasca SmileFix: Vol. 1 " + AMZ[1] + " · Vol. 2 " + AMZ[2] + " · Vol. 3 " + AMZ[3]),
 # VEN 4
 ("y17", "C", [("hook", "Inverno", "La batteria <em>parla</em>"), ("list", "3 segnali", ["Avviamento lento", "Luci che calano", "Data sulla batteria"])],
  "Auto usata d'inverno: controlla la batteria #shorts", "Tre segnali di una batteria stanca da notare prima di comprare."),
 ("y18", "D", [("hook", "DSG 7 marce", "A secco <em>o a bagno d'olio?</em>"), ("defect", "DSG DQ200", "Polo · Golf · A3 · Ibiza · Fabia", "Prime serie con problemi noti", "Bagno d'olio: più robusto")],
  "DSG DQ200: cosa sapere prima di comprare #shorts", "Il DSG a 7 marce a frizione a secco (DQ200) ha avuto problemi noti nelle prime serie, con richiami (fonte: alVolante)."),
 ("y19", "A", [("cine", "kym", "Fino al 18 dicembre", "Kymco AK 550"), ("lot",) + KYM],
  "Kymco AK 550: c'è tempo fino al 18/12 #shorts", "Stima chiavi in mano se aggiudicato alla base d'asta; esito non garantito."),
 ("y20", "D", [("hook", "1.6 THP", "Le serie <em>2006-2012</em>"), ("defect", "1.6 THP", "Mini Cooper S · Peugeot · Citroën", "Tenditore catena e consumo olio", "Dal 2013 tenditore aggiornato")],
  "1.6 THP: tenditore e consumo olio #shorts", "Sulle serie 2006-2012 del 1.6 THP sono segnalati tenditore della catena e consumo d'olio (fonti: BusinessOnline, Autoblog)."),
]

TT_PLAN = {"2026-11-30": ["t01", "t02", "t03", "t04"], "2026-12-01": ["t05", "t06", "t07", "t08"], "2026-12-02": ["t09", "t10", "t11", "t12"],
           "2026-12-04": ["t13", "t14", "t15", "t16"], "2026-12-05": ["t17", "t18", "t19", "t20"]}
TT_TIMES = {"wk": ["07:30", "13:00", "19:00", "21:30"], "sat": ["10:00", "13:00", "18:00", "21:30"]}
YT_PLAN = {"2026-11-30": ["y01", "y02", "y03", "y04"], "2026-12-01": ["y05", "y06", "y07", "y08"], "2026-12-02": ["y09", "y10", "y11", "y12"],
           "2026-12-03": ["y13", "y14", "y15", "y16"], "2026-12-04": ["y17", "y18", "y19", "y20"]}
YT_TIMES = {"wk": ["12:00", "15:00", "18:00", "20:30"]}
IG_TIMES = ["06:00", "10:00", "14:00", "18:00", "22:00"]
