# Sito 28/11/2026: nuova guida "Motori con difetti noti" + pagina città Monza. Uso: python3 build_sito_w49.py
import json, html, re, pathlib, importlib.util
SITE = pathlib.Path('/tmp/site'); e = html.escape
DATE = '2026-11-28'; DATE_IT = '28 novembre 2026'

# ================= 1) GUIDA =================
tpl = (SITE / 'guide/auto-asta-costi.html').read_text(encoding='utf-8')
SLUG = 'motori-difetti-noti-auto-usata.html'
URL = 'https://smilefixbroker.com/guide/' + SLUG
TITLE = "Motori con difetti noti: 6 da controllare prima di comprare un'auto usata"
SEO_TITLE = "Motori con difetti noti: 6 da controllare sull'auto usata | SmileFix"
DESC = ("1.2 PureTech, 1.0 EcoBoost, 1.2 TCe, BMW N47, 1.6 THP e cambio DSG a secco: quali serie hanno difetti noti, "
        "come riconoscerli prima di comprare un'auto usata e quali documenti chiedere.")
LEAD = ("Alcuni motori molto diffusi sul mercato dell'usato hanno punti deboli noti. Non vuol dire che vadano evitati: "
        "vuol dire che vanno controllati meglio, con le domande giuste e i documenti in mano.")
FAQ = [
 ("Un'auto con il 1.2 PureTech va evitata?",
  "Non per forza. Stellantis ha esteso la garanzia sui PureTech 1.0 e 1.2 delle generazioni precedenti fino a 10 anni o 180.000 km per il degrado della cinghia a bagno d'olio e il consumo d'olio, a condizione che la manutenzione sia stata eseguita come previsto. Per questo il libretto dei tagliandi è fondamentale."),
 ("Come capisco se un motore consuma olio?",
  "Controlla il livello con l'astina a motore freddo e chiedi al venditore ogni quanto rabbocca. Tracce di olio sul motore, fumo bluastro allo scarico o una spia dell'olio accesa sono segnali da approfondire con un meccanico."),
 ("Cosa vuol dire cinghia di distribuzione a bagno d'olio?",
  "È una cinghia che lavora immersa nell'olio motore invece che all'esterno. Se si degrada, i residui possono finire nel circuito dell'olio e compromettere la lubrificazione: per questo su questi motori contano molto i tagliandi regolari e l'olio giusto."),
 ("Un difetto noto è un motivo per trattare sul prezzo?",
  "Sì, se mancano i documenti che dimostrano gli interventi o la manutenzione. Al contrario, un'auto con il problema già risolto e documentato vale di più di una identica senza storia."),
]
BODY = """
<p>Sul mercato dell'usato girano centinaia di migliaia di auto con motori che, in alcune serie, hanno mostrato <strong>difetti ricorrenti</strong>: cinghie che si degradano, consumo d'olio, catene di distribuzione che si allungano. Conoscerli prima ti permette di fare le domande giuste, chiedere i documenti che contano e, se serve, usare il problema nella trattativa.</p>
<div class="box"><strong>Come usare questa guida.</strong> Un motore con un difetto noto non è automaticamente da scartare: molti esemplari sono stati riparati o aggiornati, e alcuni hanno una garanzia estesa. Quello che cambia è <strong>quanto conta la storia dell'auto</strong>: fatture, tagliandi e interventi fatti.</div>

<h2>1. Stellantis 1.2 PureTech (Peugeot, Citroën, Opel, DS)</h2>
<p>Il tre cilindri 1.2 PureTech delle generazioni precedenti alla terza serie usa una <strong>cinghia di distribuzione a bagno d'olio</strong>. Il problema noto è il suo degrado prematuro, insieme a un <strong>consumo d'olio eccessivo</strong>. Stellantis ha esteso la garanzia sui PureTech 1.0 e 1.2 di queste generazioni fino a <strong>10 anni o 180.000 km</strong>, coprendo ricambi e manodopera, a condizione che la manutenzione sia stata eseguita come previsto.</p>
<ul>
<li><strong>Dove lo trovi:</strong> 208, 2008, 308, C3, C4, Corsa e molti altri modelli del gruppo.</li>
<li><strong>Cosa chiedere:</strong> il libretto dei tagliandi e le fatture, possibilmente della rete ufficiale.</li>
<li><strong>Cosa controllare:</strong> livello dell'olio e spie sul cruscotto. La terza generazione del 1.2, con distribuzione a catena, è un motore in gran parte nuovo.</li>
</ul>

<h2>2. Ford 1.0 EcoBoost</h2>
<p>Anche il tre cilindri 1.0 EcoBoost, nelle prime serie, ha la <strong>cinghia di distribuzione a bagno d'olio</strong>. Come regola generale gli EcoBoost 1.0 costruiti prima del 2018 hanno la cinghia, mentre le versioni mild hybrid hanno la catena. Fa eccezione la EcoSport (2017-2024), che ha sempre la cinghia a bagno d'olio.</p>
<ul>
<li><strong>Dove lo trovi:</strong> Fiesta, Focus, EcoSport, C-Max, Kuga e altri modelli Ford.</li>
<li><strong>Cosa chiedere:</strong> l'anno esatto di costruzione e se la cinghia è già stata sostituita (con fattura).</li>
</ul>

<h2>3. Renault-Nissan 1.2 TCe (H5F)</h2>
<p>Il 1.2 turbo benzina siglato H5F, montato tra il 2012 e il 2019, è noto per il <strong>consumo d'olio</strong>. Se il livello scende troppo, a soffrirne è la <strong>catena di distribuzione</strong>, con il rischio di danni seri.</p>
<ul>
<li><strong>Dove lo trovi:</strong> Clio, Captur, Mégane, Kadjar e, in casa Nissan, Qashqai e Juke.</li>
<li><strong>Cosa controllare:</strong> l'astina dell'olio a motore freddo. E chiedi al venditore ogni quanto rabbocca.</li>
</ul>

<h2>4. BMW 2.0 diesel N47</h2>
<p>Il quattro cilindri diesel N47 è spesso citato tra i motori da valutare con attenzione per la <strong>catena di distribuzione</strong>, posizionata sul lato cambio: un intervento non semplice. Il segnale da cercare è un <strong>rumore metallico all'avviamento a freddo</strong>.</p>
<ul>
<li><strong>Dove lo trovi:</strong> Serie 1, Serie 3, Serie 5, X1 e X3 delle generazioni equipaggiate con questo motore.</li>
<li><strong>Cosa chiedere:</strong> se la catena è già stata sostituita e con quali fatture.</li>
</ul>

<h2>5. Il 1.6 THP «Prince» (Mini, Peugeot, Citroën)</h2>
<p>Nato dalla collaborazione tra PSA e BMW, il 1.6 THP delle serie <strong>2006-2012</strong> ha mostrato problemi al <strong>tenditore della catena</strong> e consumo d'olio. Dal 2013 il tenditore è stato aggiornato.</p>
<ul>
<li><strong>Dove lo trovi:</strong> Mini Cooper S e diverse Peugeot e Citroën a benzina di quegli anni.</li>
<li><strong>Cosa chiedere:</strong> se il tenditore è stato sostituito con la versione aggiornata.</li>
</ul>

<h2>6. Il cambio DSG a 7 marce a secco (DQ200)</h2>
<p>Non è un motore, ma pesa sul valore dell'auto. Il cambio automatico a doppia frizione <strong>DQ200 a frizione a secco</strong>, montato su molte compatte del gruppo Volkswagen, ha avuto problemi noti nelle prime serie, con richiami ufficiali. Le versioni a <strong>bagno d'olio</strong> sono considerate più robuste.</p>
<ul>
<li><strong>Dove lo trovi:</strong> Polo, Golf, Audi A3, Seat Ibiza, Skoda Fabia e altri modelli con motori di piccola cilindrata.</li>
<li><strong>Cosa provare:</strong> partenze lente, in salita e in coda a passo d'uomo. Strappi, vibrazioni o esitazioni sono il segnale da approfondire.</li>
</ul>

<h2>La tabella riassuntiva</h2>
<table>
<tr><th>Motore / cambio</th><th>Punto debole noto</th><th>Cosa chiedere o controllare</th></tr>
<tr><td>1.2 PureTech (fino alla 2ª gen.)</td><td>Cinghia a bagno d'olio, consumo olio</td><td>Tagliandi regolari; garanzia estesa 10 anni / 180.000 km</td></tr>
<tr><td>1.0 EcoBoost (prima del 2018)</td><td>Cinghia a bagno d'olio</td><td>Anno di costruzione, sostituzione cinghia</td></tr>
<tr><td>1.2 TCe H5F (2012-2019)</td><td>Consumo olio, poi catena</td><td>Livello olio, frequenza rabbocchi</td></tr>
<tr><td>BMW 2.0d N47</td><td>Catena di distribuzione</td><td>Rumore a freddo, fatture sostituzione</td></tr>
<tr><td>1.6 THP (2006-2012)</td><td>Tenditore catena, consumo olio</td><td>Tenditore aggiornato</td></tr>
<tr><td>DSG 7 marce DQ200</td><td>Frizione e meccatronica (prime serie)</td><td>Prova in salita e in coda</td></tr>
</table>

<div class="box red"><strong>Prima di firmare.</strong> Su un'auto con uno di questi motori, la regola è semplice: <strong>niente documenti, niente fretta</strong>. Fatti dare libretto dei tagliandi e fatture, controlla i chilometri con la targa (vedi la <a href="/guide/km-scalati-auto-usata.html">guida sui km scalati</a>) e, se possibile, fai controllare l'auto da un meccanico di fiducia prima di pagare.</div>

<h2>Come usare un difetto noto nella trattativa</h2>
<ol>
<li><strong>Documentato e risolto:</strong> l'auto vale di più di una uguale senza storia. Il prezzo può essere giusto.</li>
<li><strong>Non documentato:</strong> metti nel conto il rischio e chiedi uno sconto motivato, oppure una verifica in officina prima di chiudere.</li>
<li><strong>Segnali in corso</strong> (rumori, consumo olio, spie): fermati e fai diagnosticare il problema prima di fare un'offerta.</li>
</ol>
<p>Per non dimenticare nulla quando vai a vedere l'auto, usa la <a href="/guide/controlli-auto-usata-checklist.html">checklist dei controlli sul posto</a> e, prima ancora, le <a href="/guide/domande-venditore-auto-usata.html">12 domande da fare al venditore</a>.</p>

<p class="meta">Fonti: Stellantis (comunicato sull'estensione della garanzia PureTech 1.0 e 1.2); alVolante (motori Ford EcoBoost 1.0, problemi del 1.2 TCe, report sul cambio DSG); HDmotori, Autoblog ed Everyeye Auto (motori da valutare sull'usato); BusinessOnline (serie del 1.6 THP). Informazioni verificate a novembre 2026: per il tuo esemplare fanno fede le fatture e i richiami del costruttore.</p>

<div class="box"><strong>Vuoi comprare senza sorprese?</strong> Con SmileFix Broker cerchiamo per te auto, moto e furgoni e li verifichiamo prima di proportelo, motore compreso. <a href="/">Scopri il servizio</a> oppure <a href="https://wa.me/393468866036">scrivici su WhatsApp</a>.</div>
"""
RELATED = [
 ('/guide/controlli-auto-usata-checklist.html', "Cosa controllare quando vai a vedere un'auto usata: la checklist"),
 ('/guide/domande-venditore-auto-usata.html', "Le 12 domande da fare al venditore prima di vedere un'auto usata"),
 ('/guide/km-scalati-auto-usata.html', 'Km scalati: come scoprirli da casa con la sola targa'),
]
head_end = tpl.index('<style>')
style_to_body = tpl[head_end:tpl.index('<main>')]
footer = tpl[tpl.index('<footer>'):]
ld = [
 {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
   {"@type":"ListItem","position":1,"name":"Home","item":"https://smilefixbroker.com/"},
   {"@type":"ListItem","position":2,"name":"Guide","item":"https://smilefixbroker.com/guide/"},
   {"@type":"ListItem","position":3,"name":TITLE,"item":URL}]},
 {"@context":"https://schema.org","@type":"Article","headline":TITLE,"description":DESC,"inLanguage":"it-IT",
  "datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":URL,
  "image":"https://smilefixbroker.com/img/guida-auto-usata-vol2.jpg",
  "author":{"@type":"Organization","name":"SmileFix Broker","url":"https://smilefixbroker.com/"},
  "publisher":{"@type":"Organization","name":"SmileFix Broker","url":"https://smilefixbroker.com/",
    "logo":{"@type":"ImageObject","url":"https://smilefixbroker.com/img/logo-smilefix.png"}},
  "keywords":"motori da evitare auto usata, difetti noti motori, 1.2 PureTech cinghia, EcoBoost 1.0 problemi, 1.2 TCe consumo olio, BMW N47 catena, DSG DQ200"},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
   {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
]
head = f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(SEO_TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="SmileFix Broker">
<meta property="og:title" content="{e(SEO_TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="https://smilefixbroker.com/img/guida-auto-usata-vol2.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="me" href="https://mastodon.social/@SmileFixBroker">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
"""
crumb_old = re.search(r'› [^<]*</nav>', style_to_body).group(0)
style_to_body = style_to_body.replace(crumb_old, f"› {e(TITLE)}</nav>", 1)
rel = '<section class="related"><h2>Leggi anche</h2><ul>' + ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h,t in RELATED) + '</ul></section>'
faq = '<section class="faq"><h2>Domande frequenti</h2>' + ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in FAQ) + '</section>'
main = f"""<main>
<article>
<h1>{e(TITLE)}</h1>
<p class="lead">{e(LEAD)}</p>

<p class="meta">A cura di SmileFix Broker · Aggiornato il {DATE_IT} · Lettura: 6 minuti</p>
{BODY}
{rel}{faq}
</article>
</main>
"""
(SITE/'guide'/SLUG).write_text(head + style_to_body + main + footer, encoding='utf-8'); print('guida scritta')

link_li = f'<li><a href="/guide/{SLUG}">{e(TITLE)}</a></li>'
for f in (SITE/'guide').glob('*.html'):
    if f.name in (SLUG, 'index.html'): continue
    t = f.read_text(encoding='utf-8')
    if SLUG not in t and '<section class="related"><h2>Leggi anche</h2><ul>' in t:
        t = t.replace('<section class="related"><h2>Leggi anche</h2><ul>', '<section class="related"><h2>Leggi anche</h2><ul>' + link_li, 1)
        f.write_text(t, encoding='utf-8'); print('related ->', f.name)
gi = SITE/'guide/index.html'; t = gi.read_text(encoding='utf-8')
if SLUG not in t:
    card = f'<a class="card" href="/guide/{SLUG}"><b>{e(TITLE)}</b><span>{e(DESC)}</span></a>'
    t = t.replace('<div class="cards">', '<div class="cards">' + card, 1); gi.write_text(t, encoding='utf-8'); print('indice guide')
hi = SITE/'index.html'; t = hi.read_text(encoding='utf-8')
if SLUG not in t:
    card = f'        <a class="g-card" href="/guide/{SLUG}"><b>Motori con difetti noti: i 6 da controllare</b><span>PureTech, EcoBoost, TCe, N47, THP e DSG: cosa chiedere prima di comprare.</span></a>\n'
    t = t.replace('      <div class="guide-grid">\n', '      <div class="guide-grid">\n' + card, 1); hi.write_text(t, encoding='utf-8'); print('home guida')

# ================= 2) PAGINA MONZA (stesso modello delle altre città) =================
spec = importlib.util.spec_from_file_location('z', '/home/claude/smilefix-media/tools/build_pagine_zona_lib.py')
z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
MONZA = dict(slug='broker-auto-monza.html', city='Monza',
 title='Broker auto a Monza e in Brianza: auto, moto e furgoni con prezzo chiaro',
 seo='Broker auto Monza e Brianza: auto usate, moto e furgoni | SmileFix',
 desc="Broker auto per Monza e la Brianza: cerchiamo e verifichiamo per te auto, moto e furgoni nuovi e usati, con un prezzo finale tutto compreso e attenzione alle regole antismog.",
 lead="Da Monza a tutta la Brianza: cerchiamo il veicolo giusto per te, lo verifichiamo e ti seguiamo fino alla consegna, con un prezzo chiaro prima di decidere.",
 intro="""<p>La Brianza è una delle zone più dense di auto, artigiani e piccole imprese della Lombardia: si guida tanto, tra Monza, la Valassina e la Milano-Meda, e serve un mezzo affidabile. SmileFix Broker cerca per te <strong>auto, moto, furgoni e veicoli commerciali</strong>, nuovi e usati, e ti propone solo quello che abbiamo controllato. Oltre 15 anni di esperienza nel settore automotive, tra ricambi, officina, carrozzeria e vendita.</p>""",
 loc=' a Monza e in Brianza', prov='in provincia di Monza e della Brianza', prov_cap='La Provincia di Monza e della Brianza',
 rules="""<h2>Prima di comprare un usato a Monza: occhio ai diesel</h2>
<p>Monza è uno dei quattro comuni lombardi con più di 100.000 abitanti, insieme a Milano, Brescia e Bergamo, in cui era previsto lo stop ai <strong>diesel Euro 5</strong>. Con il decreto approvato dal Consiglio dei ministri il 24 settembre 2026 il blocco nel Bacino Padano è stato <strong>rinviato al 1° ottobre 2027</strong>. Restano in vigore le limitazioni già esistenti per i veicoli più vecchi e le misure temporanee nei giorni di allerta smog.</p>
<div class="box red"><strong>In pratica.</strong> Un diesel Euro 5 a buon prezzo oggi può avere un orizzonte di utilizzo in città più breve di quanto sembra. Se lo usi ogni giorno a Monza o se entri spesso a Milano (dove valgono anche le regole di Area B), valuta bene la classe Euro sul libretto. Le regole aggiornate sono sui siti della Regione Lombardia e del tuo Comune; il servizio regionale Move-In può consentire deroghe a chilometri contati.</div>""",
 extra='',
 faq=[("Seguite tutta la Brianza o solo Monza?","Seguiamo clienti a Monza e in tutta la provincia di Monza e della Brianza, e cerchiamo il veicolo anche fuori provincia quando conviene."),
      ("Posso comprare un diesel Euro 5 a Monza?","Sì, ma con attenzione: il blocco dei diesel Euro 5 nei comuni sopra i 100.000 abitanti, tra cui Monza, è stato rinviato al 1° ottobre 2027. Ti aiutiamo a valutare se ha senso in base a come userai l'auto."),
      ("Quanto costa il passaggio di proprietà in Brianza?","La voce principale è l'IPT: la Provincia di Monza e della Brianza applica la maggiorazione del 30%. Nelle nostre proposte il passaggio di proprietà è già compreso nel prezzo finale.")])
z.PAGES.append(MONZA)
z.DATE = DATE
z.build(MONZA)
# aggiorna data nella pagina Monza
p = SITE/MONZA['slug']; t = p.read_text(encoding='utf-8').replace('Aggiornato il 17 novembre 2026', 'Aggiornato il ' + DATE_IT); p.write_text(t, encoding='utf-8')

# link a Monza nelle altre pagine città, home, guide, faq, chi siamo
for f in ['broker-auto-bergamo.html', 'broker-auto-milano.html', 'broker-auto-brescia.html']:
    p = SITE/f; t = p.read_text(encoding='utf-8')
    if 'broker-auto-monza' not in t:
        t = t.replace('<section class="related"><h2>Altre zone e guide utili</h2><ul>', '<section class="related"><h2>Altre zone e guide utili</h2><ul><li><a href="/broker-auto-monza.html">Broker auto a Monza e Brianza</a></li>', 1)
        p.write_text(t, encoding='utf-8'); print('zona ->', f)
hi = SITE/'index.html'; t = hi.read_text(encoding='utf-8')
if 'broker-auto-monza' not in t:
    t = t.replace('<li><a href="/broker-auto-brescia.html">Broker auto Brescia</a></li>', '<li><a href="/broker-auto-brescia.html">Broker auto Brescia</a></li><li><a href="/broker-auto-monza.html">Broker auto Monza</a></li>', 1)
    hi.write_text(t, encoding='utf-8'); print('home monza')
for f in list((SITE/'guide').glob('*.html')) + [SITE/'faq.html', SITE/'chi-siamo.html', SITE/'link.html', SITE/'termini.html']:
    t = f.read_text(encoding='utf-8')
    if 'broker-auto-monza' in t: continue
    old = '<a href="/broker-auto-brescia.html">Brescia</a></p>'
    if old in t:
        t = t.replace(old, '<a href="/broker-auto-brescia.html">Brescia</a> · <a href="/broker-auto-monza.html">Monza</a></p>', 1)
        f.write_text(t, encoding='utf-8'); print('footer monza', f.name)

# ================= 3) SITEMAP + LLMS =================
sm = SITE/'sitemap.xml'; t = sm.read_text(encoding='utf-8')
for u in [URL, 'https://smilefixbroker.com/broker-auto-monza.html']:
    if u not in t: t = t.replace('</urlset>', f'  <url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n</urlset>')
for u in ['https://smilefixbroker.com/', 'https://smilefixbroker.com/guide/']:
    t = re.sub(r'(<loc>' + re.escape(u) + r'</loc>\s*<lastmod>)[^<]+', r'\g<1>' + DATE, t)
sm.write_text(t, encoding='utf-8')
ll = SITE/'llms.txt'; t = ll.read_text(encoding='utf-8')
if SLUG not in t:
    anchor = "- [Asta auto giudiziaria: come funziona](https://smilefixbroker.com/guide/asta-auto-giudiziaria-come-funziona.html)"
    t = t.replace(anchor, anchor + f"\n- [Motori con difetti noti: 6 da controllare]({URL})")
if 'broker-auto-monza' not in t:
    t = t.rstrip('\n') + "\n- [Broker auto a Monza e Brianza](https://smilefixbroker.com/broker-auto-monza.html)\n"
ll.write_text(t, encoding='utf-8')
print('fatto')
