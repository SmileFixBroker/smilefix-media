import sys, importlib.util
sys.argv=['x','w49']
spec=importlib.util.spec_from_file_location('R','/home/claude/smilefix-media/tools/render_w49.py');R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)
from playwright.sync_api import sync_playwright
def lot(d,s=1.0):
    name,sub,price,feat,verb=d
    return f'''<div class="card" style="padding:{40*s}px {44*s}px">
<div style="font-size:{30*s}px;font-weight:700;opacity:.8">{sub}</div>
<div style="font-size:{30*s}px;font-weight:800;margin-top:{26*s}px">{verb or 'Te la portiamo'} a casa con circa</div>
<div style="font-size:{min(150*s,170)}px;font-weight:900;letter-spacing:-5px;line-height:1;color:{R.OK};white-space:nowrap">{price}</div>
<div style="font-size:{30*s}px;font-weight:800;margin-top:{14*s}px">chiavi in mano, tutto incluso</div>
<div style="margin-top:{26*s}px;display:inline-block;background:{R.AMB};color:{R.NAVY};border-radius:12px;padding:8px 18px;font-size:{30*s}px;font-weight:900">{feat}</div></div>'''
R.lot_html=lot
items={
 'esempio5_spacestar':('keys_3.5',['A','lot','Esempio di calcolo','Mitsubishi<br>Space Star 1.0',('','City car · 2015 · benzina','4.300 €','✅ 2 chiavi, nessun incidente dichiarato',''),'Prezzo stimato chiavi in mano: dipende dall\'esito dell\'asta, che non è garantito.']),
 'esempio5_fiestavan':('gavel_1.2',['A','lot','Esempio di calcolo','Ford Fiesta Van<br>1.5 TDCi',('','Autocarro 2 posti · 2016 · diesel','4.450 €','✅ 1 proprietario, Euro 6','Te lo portiamo'),'Prezzo stimato chiavi in mano: dipende dall\'esito dell\'asta, che non è garantito.']),
 'esempio5_sandero':('keys_tag',['A','lot','Esempio di calcolo','Dacia Sandero<br>Stepway 0.9 TCe',('','Crossover · 2015 · benzina','4.250 €','✅ Revisione valida fino al 2027',''),'Prezzo stimato chiavi in mano: dipende dall\'esito dell\'asta, che non è garantito.']),
}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
    for name,(ph,it) in items.items():
        R.PH_IG=[ph]
        pg.set_content(R.ig_html(0,it),wait_until='networkidle');pg.screenshot(path=f'w49/extra/{name}.jpg',type='jpeg',quality=92);print(name)
    b.close()
