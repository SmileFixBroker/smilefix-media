# Sito 05/12/2026: guida "Garanzia legale auto usata" + pagina città Lecco. Uso: python3 build_sito_w50.py
import json, html, re, pathlib, importlib.util
SITE = pathlib.Path('/tmp/site'); e = html.escape
DATE = '2026-12-13'; DATE_IT = '13 dicembre 2026'

# ================= 1) GUIDA =================
tpl = (SITE / 'guide/auto-asta-costi.html').read_text(encoding='utf-8')
SLUG = 'auto-incidentata-come-riconoscerla.html'
URL = 'https://smilefixbroker.com/guide/' + SLUG
TITLE = "Auto incidentata: come riconoscere un'auto usata riparata in 10 minuti"
SEO_TITLE = "Auto incidentata usata: 5 controlli per riconoscerla | SmileFix"
DESC = ("Come capire se un'auto usata ha preso un colpo: riflesso della vernice, fughe tra i pannelli, colore, guarnizioni, viti, longheroni e spessimetro. "
        "I controlli di un carrozziere in 10 minuti.")
LEAD = ("Il venditore giura che l'auto non ha mai preso un colpo? Una carrozzeria rifatta lascia sempre dei segni. "
        "Ecco i cinque controlli che usa un carrozziere, e quando una riparazione non è un problema.")
FAQ = [
 ("Un'auto riverniciata è da scartare?", "No. Un paraurti o una portiera riverniciati per graffi o piccoli urti sono normali. Diventa un problema quando l'intervento è importante (longheroni, montanti, pavimento) o quando viene nascosto."),
 ("Come capisco se un pezzo è stato smontato?", "Guarda le viti di cerniere, parafanghi e cofano: segni di chiave o vernice saltata sulle teste indicano che il pezzo è stato tolto e rimontato. Anche fughe irregolari tra i pannelli sono un indizio."),
 ("Cos'è lo spessimetro e serve davvero?", "È uno strumento che misura lo spessore della vernice. Dove c'è stato stucco o una riverniciatura i valori sono nettamente più alti del resto dell'auto. È utile quando hai dubbi su un pannello."),
 ("Dove si vede un incidente grave?", "Sotto il cofano e nel bagagliaio: longheroni e traverse devono essere dritti, senza pieghe, grinze o saldature diverse da quelle di fabbrica."),
]
BODY = """
<p>"Ha mai preso un colpo?" è la domanda che quasi tutti fanno al venditore, e la risposta è quasi sempre "no, mai". Non serve dare del bugiardo a nessuno: una carrozzeria rifatta lascia dei segni, e per trovarli bastano <strong>dieci minuti, una giornata di luce e un po' di calma</strong>. Sono gli stessi controlli che fa un carrozziere.</p>
<div class="box"><strong>In breve.</strong> 1) Riflesso lungo la fiancata. 2) Fughe tra i pannelli. 3) Differenze di colore. 4) Guarnizioni, viti e longheroni. 5) Spessimetro se hai dubbi. Riverniciata non vuol dire da scartare: conta cosa è stato riparato e se ti è stato detto.</div>
<h2>1. Il riflesso lungo la fiancata</h2>
<p>Mettiti di lato all'auto, abbassati all'altezza delle portiere e guarda il riflesso di una linea dritta (un palo, il bordo di un tetto) scorrere sulla fiancata. Su una vernice originale il riflesso è <strong>dritto e uniforme</strong>. Onde, zone opache o una "buccia d'arancia" diversa dal resto indicano quasi sempre stucco o riverniciatura.</p>
<h2>2. Le fughe tra i pannelli</h2>
<p>Gli spazi tra cofano e parafanghi, tra portiere e montanti, tra portellone e fanali devono essere <strong>regolari e simmetrici</strong>, uguali a destra e a sinistra. Se da un lato ci passa un dito e dall'altro no, quel pezzo è stato smontato e rimontato, o un urto ne ha spostato la geometria.</p>
<h2>3. Il colore</h2>
<p>Guarda l'auto da qualche metro, con la luce del giorno e da angoli diversi. Un paraurti o una portiera di tonalità leggermente diversa si notano subito, se sai che devi cercarli. I paraurti in plastica invecchiano un po' diversamente dalla lamiera: una leggera differenza lì è normale.</p>
<h2>4. Guarnizioni, viti e longheroni</h2>
<ul>
<li><strong>Guarnizioni</strong> di portiere, cofano e baule: pulite, senza spruzzi di vernice.</li>
<li><strong>Viti</strong> di cerniere e parafanghi: niente segni di chiave o vernice saltata sulle teste.</li>
<li><strong>Longheroni</strong>, le travi che reggono il frontale (sotto il cofano) e la parte posteriore (sotto il tappeto del bagagliaio): dritti, senza pieghe, grinze o saldature diverse da quelle di fabbrica. È qui che si vede un urto importante.</li>
</ul>
<h2>5. Lo spessimetro</h2>
<p>Se hai dubbi su un pannello, uno spessimetro per vernici misura lo spessore dello strato. Dove c'è stato stucco o una riverniciatura i valori salgono nettamente rispetto al resto dell'auto. Confronta sempre lo stesso pannello sui due lati.</p>
<div class="box red"><strong>Riverniciata non vuol dire da scartare.</strong> Un paraurti rifatto per un graffio è normale manutenzione. Il problema nasce quando l'intervento è importante (longheroni, montanti, pavimento) o viene nascosto. Un'auto riparata bene, con fatture e foto del lavoro, può essere un buon acquisto; una riparazione taciuta è un argomento di trattativa, o un motivo per passare oltre. Controlla anche lo storico delle revisioni: vedi la <a href="/guide/km-scalati-auto-usata.html">guida ai km scalati</a>.</div>
<p class="meta">Guida scritta con l'esperienza di oltre 15 anni tra officina e carrozzeria. Ascolta anche la puntata 2 del podcast <a href="https://open.spotify.com/show/3Zp4FYMVJ07JOhOLZk0Uh4">Auto usata senza sorprese</a>.</p>
<div class="box"><strong>Vuoi un'auto già controllata?</strong> SmileFix Broker cerca per te auto, moto e furgoni in Italia e alle aste europee, li verifica e ti dà un prezzo finale tutto incluso, con garanzia legale. <a href="/">Scopri il servizio</a> oppure <a href="https://wa.me/393468866036">scrivici su WhatsApp</a>.</div>
"""
RELATED = [
 ('/guide/controlli-auto-usata-checklist.html', "Cosa controllare quando vai a vedere un'auto usata: la checklist"),
 ('/guide/km-scalati-auto-usata.html', "Km scalati: come scoprirli con la sola targa"),
 ('/guide/garanzia-legale-auto-usata.html', "Garanzia legale sull'auto usata: durata e cosa copre"),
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
  "keywords":"auto incidentata, come capire se un auto è incidentata, auto riverniciata, carrozzeria auto usata, spessimetro vernice, longheroni, controlli auto usata"},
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

<p class="meta">A cura di SmileFix Broker · Aggiornato il {DATE_IT} · Lettura: 5 minuti</p>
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
    card = f'        <a class="g-card" href="/guide/{SLUG}"><b>Auto incidentata: come riconoscerla</b><span>I 5 controlli di un carrozziere in 10 minuti.</span></a>\n'
    t = t.replace('      <div class="guide-grid">\n', '      <div class="guide-grid">\n' + card, 1); hi.write_text(t, encoding='utf-8'); print('home guida')


# ================= 2) PAGINA COMO =================
spec = importlib.util.spec_from_file_location('z', '/home/claude/smilefix-media/tools/build_pagine_zona_lib.py')
z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
z.IPT = """<h2>Passaggio di proprietà {prov}: quanto costa</h2>
<p>La voce principale è l'<strong>IPT (Imposta Provinciale di Trascrizione)</strong>, che dipende dalla potenza in kW del veicolo e dalla tariffa decisa dalla Provincia. A questo si aggiungono emolumenti ACI e diritti della Motorizzazione. Per il calcolo esatto usa il calcolatore sul sito dell'ACI con la potenza in kW riportata sul libretto.</p>
<p>Nelle nostre proposte il passaggio di proprietà è già compreso nel <strong>prezzo finale, tutto incluso</strong>: lo sai prima di decidere, senza sorprese.</p>{extra}"""
COMO = dict(slug='broker-auto-como.html', city='Como',
 title='Broker auto a Como: auto, moto e furgoni verificati, dal lago alla Brianza comasca',
 seo='Broker auto Como: auto usate, moto e furgoni verificati | SmileFix',
 desc="Broker auto per Como e provincia: cerchiamo e verifichiamo auto, moto e furgoni nuovi e usati, in Italia e alle aste europee, con garanzia legale e prezzo finale tutto incluso.",
 lead="Dal lungolago alla Brianza comasca, dalla Tremezzina alla Valle Intelvi: cerchiamo il veicolo giusto per come guidi tu, lo verifichiamo e ti seguiamo fino alla consegna.",
 intro="""<p>Intorno a Como si guida tra strade strette del lago, salite delle valli e traffico verso la Svizzera e verso Milano. SmileFix Broker cerca per te <strong>auto, moto, furgoni e veicoli commerciali</strong>, nuovi e usati, in Italia e alle aste europee, e ti propone solo quello che abbiamo controllato. Oltre 15 anni di esperienza nel settore automotive, tra ricambi, officina, carrozzeria e vendita. <strong>Non vendiamo quello che abbiamo: cerchiamo quello che vuoi tu</strong>, con garanzia legale e nessun obbligo di finanziamento.</p>""",
 loc=' a Como e provincia', prov='in provincia di Como', prov_cap='La Provincia di Como',
 rules="""<h2>Prima di comprare un usato a Como: dimensioni, classe Euro, inverno</h2>
<p>Sulle strade del lago e nei centri storici un'auto compatta fa la differenza: prima di innamorarti di un SUV grande, pensa ai parcheggi e alle strade che fai ogni giorno. In Lombardia valgono inoltre le <strong>limitazioni regionali alla circolazione</strong> per i veicoli più inquinanti, con le deroghe chilometriche del servizio <strong>Move-In</strong>: controlla le regole aggiornate sul sito della Regione prima di scegliere un diesel datato.</p>
<p>Dal <strong>15 novembre al 15 aprile</strong> sulle strade con ordinanza servono gomme invernali o catene a bordo, soprattutto salendo verso le valli e i passi.</p>
<div class="box red"><strong>Auto dalla Svizzera?</strong> Un'auto comprata oltre confine non è un acquisto UE: prima dell'immatricolazione in Italia servono le pratiche doganali e il pagamento dei tributi all'importazione. Mettili nel conto prima di confrontare i prezzi. Nelle nostre proposte trovi sempre un prezzo finale, tutto incluso.</div>""",
 extra='',
 faq=[("Seguite tutta la provincia di Como?","Sì: Como, Cantù, Erba, Mariano Comense, la Brianza comasca, il lago e le valli. E cerchiamo il veicolo anche fuori provincia quando conviene."),
      ("Cercate anche alle aste europee?","Sì: confrontiamo il prezzo finale, con trasporto e immatricolazione in Italia già inclusi, con il mercato italiano. Se il conto non torna, non te la proponiamo."),
      ("Le auto che proponete hanno la garanzia?","Sì: su tutte le auto che consegniamo c'è la garanzia legale, indicata nella proposta insieme al prezzo finale, tutto incluso.")])
z.PAGES.append(COMO)
z.DATE = DATE
z.build(COMO)
p = SITE/COMO['slug']; t = p.read_text(encoding='utf-8').replace('Aggiornato il 17 novembre 2026', 'Aggiornato il ' + DATE_IT); p.write_text(t, encoding='utf-8')

for f in ['broker-auto-bergamo.html', 'broker-auto-milano.html', 'broker-auto-brescia.html', 'broker-auto-monza.html', 'broker-auto-lecco.html']:
    p = SITE/f; t = p.read_text(encoding='utf-8')
    if 'broker-auto-como' not in t:
        t = t.replace('<section class="related"><h2>Altre zone e guide utili</h2><ul>', '<section class="related"><h2>Altre zone e guide utili</h2><ul><li><a href="/broker-auto-como.html">Broker auto a Como</a></li>', 1)
        p.write_text(t, encoding='utf-8'); print('zona ->', f)
hi = SITE/'index.html'; t = hi.read_text(encoding='utf-8')
if 'broker-auto-como' not in t:
    t = t.replace('<li><a href="/broker-auto-lecco.html">Broker auto Lecco</a></li>', '<li><a href="/broker-auto-lecco.html">Broker auto Lecco</a></li><li><a href="/broker-auto-como.html">Broker auto Como</a></li>', 1)
    hi.write_text(t, encoding='utf-8'); print('home como')
for f in list((SITE/'guide').glob('*.html')) + [SITE/'faq.html', SITE/'chi-siamo.html', SITE/'link.html', SITE/'termini.html']:
    t = f.read_text(encoding='utf-8')
    if 'broker-auto-como' in t: continue
    old = '<a href="/broker-auto-lecco.html">Lecco</a></p>'
    if old in t:
        t = t.replace(old, '<a href="/broker-auto-lecco.html">Lecco</a> · <a href="/broker-auto-como.html">Como</a></p>', 1)
        f.write_text(t, encoding='utf-8'); print('footer como', f.name)

# ================= 3) SITEMAP + LLMS =================
sm = SITE/'sitemap.xml'; t = sm.read_text(encoding='utf-8')
for u in [URL, 'https://smilefixbroker.com/broker-auto-como.html']:
    if u not in t: t = t.replace('</urlset>', f'  <url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n</urlset>')
for u in ['https://smilefixbroker.com/', 'https://smilefixbroker.com/guide/']:
    t = re.sub(r'(<loc>' + re.escape(u) + r'</loc>\s*<lastmod>)[^<]+', r'\g<1>' + DATE, t)
sm.write_text(t, encoding='utf-8')
ll = SITE/'llms.txt'; t = ll.read_text(encoding='utf-8')
if SLUG not in t:
    anchor = "- [Asta auto giudiziaria: come funziona](https://smilefixbroker.com/guide/asta-auto-giudiziaria-come-funziona.html)"
    t = t.replace(anchor, anchor + f"\n- [Auto incidentata: come riconoscerla]({URL})")
if 'broker-auto-como' not in t:
    t = t.rstrip('\n') + "\n- [Broker auto a Como](https://smilefixbroker.com/broker-auto-como.html)\n"
ll.write_text(t, encoding='utf-8')
print('fatto')
