"""Stránky kolekcí a mapa témat. Spouští ho sestav.py na konci, sám o sobě neběží. Obsah je v kolekce-stranky.json.
   Web dostane jen stránky kolekcí z dila.json a jen vydaná díla, náhled ukáže i chystané."""
import glob
KS=json.load(open('kolekce-stranky.json',encoding='utf-8'));PL=KS.get('planovane',{}) if NAHLED else {};MA=KS['mapa']
KCSS=open('kolekce.css',encoding='utf-8').read()+open('kolekce-svety.css',encoding='utf-8').read()
slug=lambda n:kid({'nazev':n});U=''  # U = cesta ze stránky k hlavní stránce Tvorby
soub=lambda n:slug(n)+'.html' if NAHLED else U+'kolekce/'+slug(n)[8:]+'/'
HLAV=lambda:'index.html' if NAHLED else U
MAPA=lambda:'mapa-temat.html' if NAHLED else U+'mapa-temat/'
if not NAHLED:
    KS['stranky']=[s for s in KS['stranky'] if s['nazev'] in [k['nazev'] for k in K['kolekce']]]
    for s in KS['stranky']:
        s.pop('knihy_planovane',None);s['zacnete']=[x for x in s['zacnete'] if x in P];s['knihy']=[n for n in s['knihy'] if n in [k['nazev'] for k in KNIHY]]
        for o in s['oddily']: o['dila']=[x for x in o['dila'] if x in P]
        s['zacnete']=s['zacnete'] or [x for o in s['oddily'] for x in o['dila']][:1]
    KS['stranky']=[s for s in KS['stranky'] if s['zacnete']]
    MA['dila']={x:t for x,t in MA['dila'].items() if x in P}
    MA['temata']={t:v for t,v in MA['temata'].items() if any(t in q for q in MA['dila'].values())}
def zapis(soubor,adresa,h):
    if NAHLED: open(soubor,'w',encoding='utf-8').write(h)
    else: os.makedirs(adresa,exist_ok=True); open(adresa+'index.html','w',encoding='utf-8').write(h)
def vdile(s): return list(dict.fromkeys(s['zacnete']+[x for o in s['oddily'] for x in o['dila']]))
for s in KS['stranky']:
    for x in vdile(s):
        if x not in P and x not in PL: sys.exit(f'Stránka kolekce {s["nazev"]}: neznámé dílo {x}')
for x,t in MA['dila'].items():
    if x not in P and x not in PL: sys.exit(f'Mapa témat: neznámé dílo {x}')
    if len(t)!=2 or any(y not in MA['temata'] for y in t): sys.exit(f'Mapa témat: dílo {x} musí spojovat dvě známá témata')
def druhd(x):
    if x not in P: return PL[x][1]
    d=P[x];return ', '.join(filter(None,[d.get('stitek') or FO[d['format']]['jeden'],cas(d) if d['format']!='foto' else fotek(d)]))
def nazevd(x): return P[x]['nazev'] if x in P else PL[x][0]
def pris(d,o):
    # fotografie se otevírá v galerii na hlavní stránce
    return f'<a href="{HLAV()}#foto={d["id"]}" data-dale="{d["id"]}">{o}</a>' if d['format']=='foto' else pristup(d,o,U)
def obrd(x,c=''):
    d=dict(P.get(x) or {})
    if d and not d.get('obraz') and c and os.path.exists(f'assets/p-{x}.webp'): d['obraz']=f'p-{x}.webp'
    c='' if c==1 else c
    return f'<img{c} src="{U}assets/{d["obraz"]}" alt="{E(d.get("alt",""))}" loading="lazy"'+(f' style="object-position:{d["poloha"]}"' if d.get('poloha') else '')+'>' if d.get('obraz') else ''
def obrz(x):
    # úvodní text stránky: vlastní obrázek z pole obrazky má přednost, když text svůj obraz nemá
    return obrd(x,1) or (f'<img src="{U}assets/{OBR[x][0]}" alt="{E(OBR[x][1])}">' if x in OBR else '')
def karta(x):
    if x not in P: return f'<li class="kd plan"><p class="st">{E(PL[x][1])}</p><h3>{E(PL[x][0])}</h3><p class="px">Připravujeme</p></li>'
    d=P[x];o=obrd(x)
    if x in OBR: o=f'<img src="{U}assets/{OBR[x][0]}" alt="{E(OBR[x][1])}" loading="lazy">'  # obrázek jen pro stránku kolekce
    return f'<li class="kd{" sob" if o else ""}">{f"<div class=ok>{o}</div>" if o else ""}<div><p class="st">{E(druhd(x))}</p><h3>{pris(d,E(d["nazev"]))}</h3><p class="px">{E(d.get("perex") or d.get("misto",""))}</p></div></li>'
def temata_kol(s): return {t for x in vdile(s) if x in MA['dila'] for t in MA['dila'][x]}
def spolecna(a,b): return [t for t in MA['temata'] if t in temata_kol(a)&temata_kol(b)]
def cesky(l): return l[0] if len(l)==1 else ', '.join(l[:-1])+' a '+l[-1]
def kniha_v(n):
    k=next(k for k in K['knihovna'] if k['nazev']==n)
    return f'<li><a href="{U}{KN}#{k["kniha"]["slug"]}">{prebal(k,U)}<b>{E(n)}</b><span>{E(k["autor"])}</span></a></li>'
def zkurzu(s):
    # ukázka snímků z kurzu a odkaz na něj, pole kurz v kolekce-stranky.json
    k=s.get('kurz')
    if not k: return ''
    li=''.join(f'<li><figure><a class="zvet" href="{U}assets/{o}" data-zvet aria-label="Zvětšit snímek"><img src="{U}assets/{o}" alt="{E0(a)}" loading="lazy" width="{rozmer(o)[0]}" height="{rozmer(o)[1]}"></a><figcaption>{E(t)}</figcaption></figure></li>' for o,a,t in k['snimky'])
    return f'<section class="kod kku"><header><h2>{E(k["nadpis"])}</h2><p>{E(k["o"])}</p></header><ul>{li}</ul>{kurz("kolekce-"+slug(s["nazev"])[8:])}</section>'
def klipy(s):
    # krátká videa z YouTube přímo na stránce, přehrávač se načte až po kliknutí; bez yt se video na webu neukáže
    l=[k for k in s.get('klipy',[]) if k['yt'] or NAHLED]
    if not l: return ''
    li=''.join(f'<li><button type="button" class="kvi" data-yt="{k["yt"]}" data-k="{k["id"]}" aria-label="Přehrát video {E0(k["nazev"])}"><img src="{U}assets/klip-{k["id"]}.webp" alt="" loading="lazy" width="800" height="450"><i class="hr"></i><span>{k["delka"]}</span></button><div><h3>{E(k["nazev"])}</h3><p>{E(k["o"])}</p></div></li>' for k in l)
    return f'<section class="kod kkl"><header><h2>{E(s["klipy_nadpis"])}</h2><p>{E(s["klipy_o"])}</p></header><ol>{li}</ol></section>'
KLJS="""document.querySelectorAll('.kvi').forEach(function(b){b.onclick=function(){if(!/(^|\\.)paulus\\.yoga$/.test(location.hostname)){window.open('https://www.youtube.com/watch?v='+b.dataset.yt,'_blank','noopener');return}document.querySelectorAll('.kkl iframe').forEach(function(x){x.replaceWith(x.zpet);x.zpet.closest('li').classList.remove('hraje')});var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&rel=0&playsinline=1&hl=cs&cc_load_policy=1&cc_lang_pref=cs';f.referrerPolicy='strict-origin-when-cross-origin';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=b.getAttribute('aria-label').slice(14);f.zpet=b;b.closest('li').classList.add('hraje');b.replaceWith(f);T.mer('video','klip-'+b.dataset.k)}});"""
U='' if NAHLED else '../../'
# přechod mezi kolekcemi: pás nahoře se všemi a dole dlaždice těch, které nejsou v Kam dál; pořadí jako na hlavní stránce
PORADI=[q for k in K['kolekce'] for q in KS['stranky'] if q['nazev']==k['nazev']];PORADI+=[q for q in KS['stranky'] if q not in PORADI]
def slovo(s,k):
    # osobní slovo Daniela Pauluse; na webu jen s "schvaleno": true, jinak jen v náhledu
    o=s.get(k)
    if not o or not(o.get('schvaleno') or NAHLED): return ''
    return f'<section class="ksl"><header><h2>{E(o["nadpis"])}</h2>'+(f'<img src="{U}assets/{o["foto"][0]}" alt="{E(o["foto"][1])}" width="600" height="750">' if o.get("foto") else "")+'</header><div>'+''.join(f'<p>{E(x)}</p>' for x in o['text'])+f'<p class="pod">{E(o["podpis"])}</p></div></section>'
def zpravy(s):
    o=s.get('zpravy')
    if not o or not(o.get('schvaleno') or NAHLED): return ''
    return f'<section class="kzp"><header><h2>{E(o["nadpis"])}</h2><p>{E(o["o"])}</p></header><ul>'+''.join(f'<li><time>{E(a)}</time><blockquote>{E(b)}</blockquote></li>' for a,b in o['vety'])+'</ul></section>'
def pas(s): return '<nav class="kpas" aria-label="Kolekce"><ul class="w">'+''.join(f'<li><a href="{soub(b["nazev"])}"'+(' aria-current="page"' if b is s else '')+f'>{E(b["nazev"])}</a></li>' for b in PORADI)+'</ul></nav>'
def ostatni(s,uz):
    l=[b for b in PORADI if b is not s and b['nazev'] not in uz]
    return f'<h3 class="kosn">Další kolekce</h3><ul class="kost">'+''.join(f'<li><a href="{soub(b["nazev"])}"><img src="{U}assets/{b.get("obraz_stranky",b["obraz"])}" alt="" class="j-{b.get("svet","")}" loading="lazy"><b>{E(b["nazev"])}</b></a></li>' for b in l)+'</ul>' if l else ''
OBR={}
for s in KS['stranky']:
    OBR=s.get('obrazky',{})
    z=next(x for x in s['zacnete'] if x in P);d=P[z];od=''
    for o in s['oddily']:
        l=[x for x in o['dila'] if x!=z]
        if l: od+=f'<section class="kod"><header><h2>{E(o["nazev"])}</h2><p>{E(o["o"])}</p></header><ul class="n{len(l)}">{"".join(map(karta,l))}</ul></section>'
    kp=''.join(f'<li class="plan"><b>{E(n)}</b><span>{E(a)}</span><i>Připravujeme</i></li>' for n,a in s.get('knihy_planovane',[]))
    kn=f'<section class="kkn"><header><h2>Knihy k dalšímu čtení</h2></header><ul>{"".join(map(kniha_v,s["knihy"]))}{kp}</ul></section>' if s['knihy'] or kp else ''
    j='';uz=[]
    for t,b in sorted(((spolecna(s,b),b) for b in KS['stranky'] if b is not s and b['nazev'] in s.get('dal',[b['nazev']])),key=lambda q:-len(q[0]))[:2]:
        if t or s.get('dal'): uz.append(b['nazev']);j+=f'<a class="kjina" style="--jina:{b.get("plocha","#080C0C")}" href="{soub(b["nazev"])}"><img src="{U}assets/{b.get("obraz_stranky",b["obraz"])}" alt="" class="j-{b.get("svet","")}" loading="lazy"><span><i>Kolekce</i><b>{E(b["nazev"])}</b>{f'<em>{"Společná témata jsou" if len(t)>1 else "Společné téma je"} {E(cesky([x.lower() for x in t[:3]]))}.</em>' if t else f"<em>{E(b['podtitul'])}</em>"}</span></a>'
    t=f'''<main class="kstr k-{s["vzhled"]} s-{s.get("svet","")}{" rad" if s.get("rad") else ""}" style="--k:{s.get("akcent",s["barva"])};--tma:{s.get("tma","#120B07")}">{pas(s)}<header class="kh"><div class="kob"><img src="{U}assets/{s.get("obraz_stranky",s["obraz"])}" alt="{E(s.get("alt_stranky",s["alt"]))}" fetchpriority="high"></div><div class="w ktx"><a class="zpet" href="{HLAV()}">← Zpět do Tvorby</a><p class="kst">Kolekce</p><h1>{E(s["nazev"])}</h1><p class="kpo">{E(s["podtitul"])}</p><p class="kuv">{E(s["uvod"])}</p></div>{f'<p class="kpk">{E(s["popisek"])}</p>' if s["popisek"] else ""}</header>
<div class="w">{slovo(s,"slovo")}<section class="kzac{" bez" if d.get("obraz")==s["obraz"] else " ctv" if s.get("ctverec") else ""}">{"" if d.get("obraz")==s["obraz"] else f"<div class=ok>{obrz(z)}</div>"}<div><h2>{E(s["zacnete_nadpis"])}</h2><p class="st">{E(druhd(z))}</p><h3>{pris(d,E(d["nazev"]))}</h3><p class="px">{E(d.get("perex") or d.get("misto",""))}</p></div></section>{od}{zkurzu(s)}{klipy(s)}{zpravy(s)}{slovo(s,"slovo_zaver")}
{kn}
<section class="kdl"><h2>Kam dál</h2><div>{j}<a class="kmp" href="{MAPA()}#{slug(s["nazev"])}"><i>Mapa témat</i><b>Podívejte se, co s čím souvisí</b></a></div>{ostatni(s,uz)}</section></div></main><p id="toast" role="status"></p><script>(function(){{var a=document.querySelector(".kpas [aria-current]"),u=a.closest("ul");v=function(){{var z=u.scrollWidth-u.clientWidth;u.classList.toggle("vl",u.scrollLeft>8);u.classList.toggle("vp",u.scrollLeft<z-8)}},f=function(){{u.scrollLeft=a.offsetLeft-(u.clientWidth-a.offsetWidth)/2;v()}};u.addEventListener("scroll",v,{{passive:true}});addEventListener("resize",v);f();document.fonts&&document.fonts.ready.then(f)}})()</script>'''
    ad='kolekce/'+slug(s['nazev'])[8:]+'/'
    ld={'@context':'https://schema.org','@type':'CollectionPage','name':s['nazev'],'description':s['podtitul'],'inLanguage':'cs','url':WEB+ad,'hasPart':[{'@type':'CreativeWork','name':P[x]['nazev'],'url':sdil(P[x])} for x in vdile(s) if x in P],'publisher':{'@type':'Organization','name':'PAULUS','url':'https://www.paulus.yoga/'}}
    h=stranka(s['nazev']+('' if NAHLED else ' | PAULUS'),s['podtitul'],t,MER+open('spolecne.js',encoding='utf-8').read()+(KLJS if s.get('klipy') else ''),U,ad,s['nazev'],s['obraz'],ld).replace('</style></head>',KCSS+'</style></head>',1)
    zapis(soub(s['nazev']),ad,h)
U='' if NAHLED else '../'
# mapa témat, slova jsou témata, každá čára je jedno dílo
def ckol(x): return next((i+1 for i,s in enumerate(KS['stranky']) if x in vdile(s)),0)
kol_=lambda x:' '.join(f'k{i+1}' for i,s in enumerate(KS['stranky']) if x in vdile(s))
W_,H_=1000,690;car='';par={}
for x,(a,b) in MA['dila'].items():
    n=par[(a,b)]=par.get((a,b),-1)+1
    (x1,y1),(x2,y2)=[(MA['temata'][q][0]*W_/100,MA['temata'][q][1]*H_/100) for q in(a,b)]
    dl=math.hypot(x2-x1,y2-y1);oh=.1*dl*(1 if n==0 else -1);cx=(x1+x2)/2-(y2-y1)/dl*oh;cy=(y1+y2)/2+(x2-x1)/dl*oh
    car+=f'<path class="c{ckol(x)}{"" if x in P else " pl"}" data-d="{x}" data-k="{kol_(x)}" data-t="{E0(a)}|{E0(b)}" d="M{x1:.0f} {y1:.0f}Q{cx:.0f} {cy:.0f} {x2:.0f} {y2:.0f}"/>'
kt=lambda t:slug(t).replace('kolekce-','tema-')
poct={t:[x for x in MA['dila'] if t in MA['dila'][x]] for t in MA['temata']}
tl=''.join(f'<button type="button" id="b-{kt(t)}" data-t="{E0(t)}" aria-pressed="false" aria-controls="mp" class="v{min(len(poct[t]),5)}" style="left:{x}%;top:{y}%">{E(t)}</button>' for t,(x,y) in MA['temata'].items())
def radek(x,t=None):
    n=E(nazevd(x));k=ckol(x);dr=druhd(x) if x in P else PL[x][1]+', připravujeme'
    a=pris(P[x],n) if x in P else f'<span>{n}</span>'
    j=[q for q in MA['dila'][x] if q!=t]
    return f'<li class="c{k}" data-d="{x}"><b>{a}</b><small>{E(dr)}</small>'+(f'<button type="button" data-jdi="{E0(j[0])}">Dál k tématu {E(j[0])}</button>' if t else '')+'</li>'
pan=''.join(f'<section data-p="{E0(t)}" id="{kt(t)}" hidden><h2>{E(t)}</h2><ul>{"".join(radek(x,t) for x in sorted(poct[t],key=lambda x:x not in P))}</ul></section>' for t in MA['temata'])
pan+=''.join(f'<section data-p="k{i+1}" id="{slug(s["nazev"])}" hidden><p class="kst">Kolekce</p><h2>{E(s["nazev"])}</h2><p>{E(s["podtitul"])}</p><p><a class="odk" href="{soub(s["nazev"])}">Otevřít kolekci</a></p><ul>{"".join(radek(x) for x in vdile(s) if x in MA["dila"])}</ul></section>' for i,s in enumerate(KS['stranky']))
leg=''.join(f'<button type="button" class="c{i+1}" data-k="k{i+1}" aria-pressed="false">{E(s["nazev"])}</button>' for i,s in enumerate(KS['stranky']))
vic=sorted(MA['temata'],key=lambda t:-len({k for x in poct[t] for k in kol_(x).split()}))[:2]  # dvě témata, která spojují nejvíc kolekcí
pozn='Přerušovaná čára označuje to, co připravujeme.' if any(x not in P for x in MA['dila']) else 'Šedá čára označuje to, co zatím v žádné kolekci není.' if any(not ckol(x) for x in MA['dila']) else ''
bar=''.join(f'--c{i+1}:{s["barva"]};' for i,s in enumerate(KS['stranky']))
mt=f'''<main class="mapa" style="{bar}"><div class="w"><a class="zpet" href="{HLAV()}">← Zpět do Tvorby</a><h1>Mapa témat</h1><p class="mle">Slova na mapě jsou témata a každá čára mezi nimi je jeden příběh, esej, rozhovor nebo obraz. Vyberte téma a uvidíte, co k němu patří a kam se od něj dá jít dál.</p>
<div class="mlg"><span>Kolekce</span>{leg}{f"<em>{pozn}</em>" if pozn else ""}</div>
<div class="mgr"><div class="mpl"><svg viewBox="0 0 {W_} {H_}" preserveAspectRatio="none" aria-hidden="true">{car}</svg>{tl}</div><div class="mpa" id="mp" aria-live="polite"><section data-p=""><h2>Kde začít</h2><p>Třeba u tématu {" nebo ".join(f"<button type=button data-jdi={chr(34)}{E0(t)}{chr(34)}>{E(t)}</button>" for t in vic)}. Obě témata se objevují ve více kolekcích.</p></section>{pan}</div></div></div></main><p id="toast" role="status"></p>'''
h=stranka('Mapa témat' if NAHLED else 'Mapa témat, co s čím souvisí | PAULUS','Podívejte se, jak spolu v Tvorbě souvisejí témata, příběhy, eseje, rozhovory a kolekce.',mt,MER+open('spolecne.js',encoding='utf-8').read()+open('mapa.js',encoding='utf-8').read(),U,'mapa-temat/','Mapa témat · Tvorba').replace('</style></head>',KCSS+'</style></head>',1)
zapis('mapa-temat.html','mapa-temat/',h)
# odkazy z děl vedou na stránku kolekce, karty na hlavní stránce staví sestav.py
for f in glob.glob('text-*.html')+glob.glob('video-*.html') if NAHLED else glob.glob('text/*/index.html')+glob.glob('video/*/index.html'):
    U='' if NAHLED else '../../'
    c=h0=open(f,encoding='utf-8').read()
    for s in KS['stranky']: c=c.replace(f'{HLAV()}#{slug(s["nazev"])}"',f'{soub(s["nazev"])}"')
    if c!=h0: open(f,'w',encoding='utf-8').write(c)
print('Stránky kolekcí:',', '.join(s['nazev'] for s in KS['stranky'])+', mapa témat',len(MA['temata']),'témat',len(MA['dila']),'děl')
# nová mapa témat (mapa_temat.py), do schválení jen v náhledu; na webu platí mapa nahoře
if os.path.exists('mapa-temat.json') and (NAHLED or json.load(open('mapa-temat.json',encoding='utf-8')).get('stav')!='koncept'):
    U='' if NAHLED else '../'
    exec(compile(open('mapa_temat.py',encoding='utf-8').read(),'mapa_temat.py','exec'))
