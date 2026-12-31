#!/usr/bin/env python3
"""Sestaví stránky Tvorby z katalogu dila.json.
   python3 sestav.py          verze pro web (bez děl se stavem "koncept")
   python3 sestav.py --nahled neveřejný náhled včetně konceptů"""
import json, sys, os, re
import ram
from html import escape as E0
from urllib.parse import quote
OT=''
E=lambda t: re.sub(r'(?<![\w&])([aikosuvzAIKOSUVZ]) ', '\\1\u00a0', E0(t))
NAHLED='--nahled' in sys.argv
K=json.load(open('dila.json',encoding='utf-8')); T,FO,R=K['temata'],K['formaty'],K['rady']
OT='vase-otazky.html' if NAHLED else 'vase-otazky/'
vlastni=lambda d: bool(d.get('text') and not d.get('url'))  # má vlastní stránku video/<id>/ nebo text/<id>/
otisk=lambda n:n+'?'+__import__('hashlib').md5(open('assets/'+n,'rb').read()).hexdigest()[:6]
druh=lambda d:'video' if d.get('yt') else 'text'
AUT={'daniel':'Daniel','kristyna':'Kristýna','spolu':'Daniel a Kristýna'}
chyby=[]; videl=set()
for d in K['dila']:
    i=d.get('id','?')
    if i in videl: chyby.append(f'{i}: id je použité dvakrát')
    videl.add(i)
    for p in('nazev','format','autor','temata')+(() if d.get('format')=='foto' else ('perex',))+(('yt','text') if d.get('format')=='video' else ())+(() if d.get('format') in('obor','zdarma') else ('datum',)):
        if not d.get(p): chyby.append(f'{i}: chybí {p}')
    if d.get('yt') and d.get('format') in('esej','pribeh','vizual','otazka') and not d.get('minut_video'): chyby.append(f'{i}: chybí minut_video, délka videa vedle délky čtení')
    if d.get('format') not in FO: chyby.append(f'{i}: neznámý formát')
    if d.get('autor') not in AUT: chyby.append(f'{i}: neznámý autor')
    if d.get('format')=='esej' and d.get('rada')!='un' and d.get('pilir') not in K['pilire']: chyby.append(f'{i}: esej potřebuje pilir ('+', '.join(K['pilire'])+')')
    if d.get('rada') and d['rada'] not in R: chyby.append(f'{i}: neznámá řada')
    chyby+=[f'{i}: neznámé téma {t}' for t in d.get('temata',[]) if t not in T]
    if not d.get('url') and d.get('format') not in('foto','video') and not vlastni(d): chyby.append(f'{i}: chybí url')
    for o in [d.get('obraz')]+[x['obraz'] for x in d.get('rytiny',[])+d.get('obrazovky',[]) if x]:
        if o and not os.path.exists('assets/'+o): chyby.append(f'{i}: chybí obrázek assets/{o}')
for x in K['hlavni']+[x for t in K['archiv']['trojice'] for x in t]+[x for k in K['knihovna'] for x in k['dila']]+[v[0] for v in K['vyber']]+[x for k in K['kolekce'] for x in k['dila']]:
    if x not in videl: chyby.append(f'výběr nebo kolekce odkazuje na neznámé dílo {x}')
if chyby: sys.exit('Katalog má chyby:\n- '+'\n- '.join(chyby))
PRI=K.get('pripravujeme') if NAHLED else None  # chystaná aktuální kolekce, jen v náhledu
if PRI: K['hlavni']=[PRI['hlavni']]+K['hlavni'];K['aktualne']={**PRI,'do':'9'}
K['kolekce']=[k for k in K['kolekce'] if NAHLED or k.get('stav')!='koncept']
DILA=[d for d in K['dila'] if NAHLED or d.get('stav')!='koncept']; P={d['id']:d for d in DILA}
FOTO=[d for d in DILA if d['format']=='foto']
DNES=__import__('os').environ.get('TVORBA_DNES') or __import__('datetime').date.today().isoformat()  # TVORBA_DNES=2027-01-07 ukáže podobu v jiný den
def stridani():
    # hlavní kolekce se střídá sama: stridani.obdobi platí každý rok v daných dnech, jinak se po stridani.dni jde podle stridani.poradi
    s=K.get('stridani');md=DNES[5:]
    if not s: return None
    for o in s.get('obdobi',[]):
        if o['od']<=md<=o['do'] or o['od']>o['do'] and (md>=o['od'] or md<=o['do']): return o
    d=__import__('datetime').date.fromisoformat
    return s['poradi'][(d(DNES)-d(s['od'])).days//s['dni']%len(s['poradi'])]
AK=K.get('aktualne') or {}
if DNES>AK.get('do','9') or not AK:
    AK=stridani() or AK
    if AK.get('hlavni'): K['hlavni']=[AK['hlavni']]+K['hlavni'];AK={k:v for k,v in AK.items() if k!='do'}
SKON=DNES>AK.get('do','9')
HL=next(x for x in K['hlavni'] if x in P and not (SKON and x in AK.get('sezonni',[])))  # po konci kolekce se její díla nahoře nezvýrazňují
AKT=[] if SKON else [x for x in AK.get('dila',[]) if x[0] in P and x[0]!=HL]
VID={v[0] for v in K['vyber']}|{HL}|{x[0] for x in AKT}
NOVE=[];_r=set();_p=K['nejnovejsi'].get('pripnout')
for d in sorted(DILA,key=lambda d:(d['id']==_p,d.get('datum','')),reverse=True):
    k=d.get('rada') or d['format']
    if len(NOVE)<K['nejnovejsi']['pocet'] and d['id'] not in VID and (d['format'] not in('foto','obor','zdarma') or d.get('serie')) and d.get('stav')!='koncept' and (k not in _r or d['id']==_p): NOVE.append(d['id']);_r.add(k)
rada=[];soucet=0
for v in K['vyber']:
    if v[0] not in P or v[0]==HL or v[0] in {x[0] for x in AKT}: continue
    if soucet+v[1]>12: rada[-1][1]+=12-soucet;soucet=0
    rada.append(list(v));soucet=(soucet+v[1])%12
if soucet: rada[-1][1]+=12-soucet
VYB={HL:(1,12,'vysoka')}
for n,x in enumerate(AKT): VYB[x[0]]=(1.2+n/10,x[1],x[2])
for n,x in enumerate(NOVE): VYB[x]=(n+3,12//len(NOVE),'')
for n,v in enumerate(rada): VYB[v[0]]=(n+20,v[1],v[2])
TRO=[[x for x in t if x in P and x not in VYB] for t in K['archiv']['trojice']]; TRO=[t for t in TRO if len(t)>1]

def cas(d):
    if d.get('cas'): return d['cas']
    m=d.get('minut')
    if not m: return ''
    if m>=60: return f'{m//60}\u00a0h\u00a0{m%60}\u00a0min'
    return f'{m}\u00a0min'
def casy(d):
    # dílo ke čtení, které má i video, ukazuje obě délky
    return f"{cas(d)} čtení, video {d['minut_video']}\u00a0min" if d.get('minut_video') and cas(d) else cas(d)
def odkaz(d,up=''):
    if vlastni(d): return f"{up}{druh(d)}-{d['id']}.html" if NAHLED else f"{up}{druh(d)}/{d['id']}/"
    return (NAHLED and d.get('nahled')) or d.get('url')
WEB='https://cz.paulus.yoga/tvorba/'
def sdil(d):
    if d['format']=='foto': return WEB+'#foto='+d['id']
    if vlastni(d): return WEB+f"{druh(d)}/{d['id']}/"
    return d['url']
def pristup(d,obsah,up=''):
    if d['format']=='foto': return f'<button type="button" data-galerie="{d["id"]}">{obsah}</button>'
    return f'<a href="{E0(odkaz(d,up))}" data-dale="{d["id"]}">{obsah}</a>'
SR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.500S3 15.300 3 8.900A4.800 4.800 0 0 1 12 6.600 4.800 4.800 0 0 1 21 8.900c0 6.400-9 11.600-9 11.600Z"/></svg>'
SD='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V3.500M7.500 7.500 12 3l4.500 4.500M5 12v8.500h14V12"/></svg>'
def reakce(d,up='',popis=False):
    p=lambda t:f'<span>{t}</span>' if popis else ''
    return f'<span class="re"><button type="button" class="sr" data-srdce="{d["id"]}" aria-pressed="false" aria-label="Líbí se mi, uložit">{SR}<span class="poc"></span>{p("Líbí se mi")}</button><button type="button" class="sd" data-sdilet="{E0(sdil(d))}" data-n="{E0(d["nazev"])}" data-i="{d["id"]}" aria-label="Sdílet">{SD}{p("Sdílet")}</button>'+(f'<a href="{up}{OT}#k={quote(d["nazev"])}" data-napsat="{d["id"]}">Napsat nám</a>' if popis else '')+'</span>'
def tm(d,up='',popis=False):
    z=f'<a class="zv" href="{E0(d["zvuk"]["url"])}" data-zvuk="{d["id"]}">Poslechnout, {d["zvuk"]["minut"]}\u00a0min</a>' if d.get('zvuk') else ''
    return f'<div class="tm">{z}'+''.join(f'<button type="button" data-tema="{t}">{T[t]["nazev"]}</button>' if not up and not popis else f'<a href="{TV}#tema={t}">{T[t]["nazev"]}</a>' for t in d['temata'])+reakce(d,up,popis)+'</div>'
def souvisi(d,n=3):
    def bod(x): return len(set(d['temata'])&set(x['temata']))*2+(x.get('rada')==d.get('rada') and bool(d.get('rada')))+(x['format']=='obor')*-1
    r=sorted((x for x in DILA if x is not d and x['format']!='zdarma'),key=lambda x:(bod(x),x['format']!=d['format'],x['datum']),reverse=True)
    return [x for x in r if bod(x)>1][:n]
PRA={}
for k in K['knihovna']:
    for x in k['dila']: PRA.setdefault(x,[]).append(k)
def prameny(d,up='',karty=False):
    # knihy, ze kterých dílo vychází, s odkazem na kartu v Knihovně, pokud ji kniha má
    f=lambda k:E(", ".join(filter(None,[k["autor"],k["nazev"]])))
    return '<div class="sou"><b class="so">Z čeho vychází</b><ul>'+''.join(f'<li><a href="{up}{KN}#{k["kniha"]["slug"]}">{f(k)}</a></li>' if karty and k in KNIHY else f'<li><span>{f(k)}</span></li>' for k in PRA[d['id']])+'</ul></div>' if d['id'] in PRA else ''
def list_(x,up=''):
    # celý grafický list s popiskem, menší verze <jméno>-m.webp pro telefon
    o=x['obraz'];m=o.replace('.webp','-m.webp');w,h=rozmer(o)
    v=o.replace('.webp','-velka.webp');v=v if os.path.exists('assets/'+v) else ''
    za,zb=(f'<a class="zvet" href="{up}assets/{v}" data-zvet aria-label="Zvětšit rytinu">','</a>') if v else ('','')
    return f'<figure class="ryt">{za}<img src="{up}assets/{o}"'+(f' srcset="{up}assets/{m} 720w, {up}assets/{o} {w}w" sizes="(max-width:720px) 92vw, 560px"' if os.path.exists('assets/'+m) else '')+f' width="{w}" height="{h}" alt="{E(x["alt"])}" loading="lazy">{zb}'+(f'<figcaption>{E(x["popis"])}</figcaption>' if x.get('popis') else '')+'</figure>'
def rozmer(o):
    # šířka a výška webp bez cizí knihovny, aby stránka při načítání neposkakovala
    b=open('assets/'+o,'rb').read(30);t=b[12:16];n=lambda i:int.from_bytes(b[i:i+3],'little')
    if t==b'VP8X': return n(24)+1,n(27)+1
    if t==b'VP8L': v=int.from_bytes(b[21:25],'little');return (v&0x3fff)+1,(v>>14&0x3fff)+1
    return int.from_bytes(b[26:28],'little')&0x3fff,int.from_bytes(b[28:30],'little')&0x3fff
# video_od: video k textu, které se samo ukáže až v daný čas (videood.js). Do té doby je oddíl skrytý a prázdný, adresa textu se nemění
vod=lambda d,up:f'<section class="vod" hidden data-od="{d["video_od"]["od"]}" data-yt="{d["video_od"]["yt"]}" data-obr="{up}assets/{d["video_od"]["obraz"]}"></section>' if d.get('video_od') else ''
pod=lambda d:'<div class="podc">'+''.join(f'<p>{E(x)}</p>' for x in d['pod'])+'</div>' if d.get('pod') else ''
cteni=lambda d:'<div class="cte"><h2>K dalšímu čtení</h2><ul>'+''.join(f'<li>{E(x)}</li>' for x in d['cteni'])+'</ul></div>' if d.get('cteni') else ''
def sou(d,up=''): return '<div class="sou"><b class="so">Souvisí s tím</b><ul>'+''.join(f'<li>{pristup(x,E(x["nazev"]),up)}</li>' for x in souvisi(d) if not(up and x['format']=='foto'))+'</ul></div>'
def kurz(kde):
    # odkaz na kurz Jóga od začátku do konce, věta se začátkem po 19. 1. 2027 sama zmizí
    return f'<aside class="kurz"><div><h2>Jóga od začátku do konce</h2><p>Dvanáct týdnů živě online s Danielem a Kristýnou Paulus. Každou techniku vám nejdřív vysvětlíme a potom ji vyzkoušíte.<span data-do="2027-01-19T19:00:00+01:00" hidden> Začínáme 19. ledna 2027.</span></p></div><a class="tl p" data-dale="kurz-{kde}" href="https://www.paulus.yoga/joga-od-zacatku?utm_source=tvorba&amp;utm_medium=web&amp;utm_campaign=jzdk&amp;utm_content={kde}">Prohlédnout kurz</a></aside><script>document.querySelectorAll("[data-do]").forEach(function(x){{x.hidden=new Date()>new Date(x.dataset.do)}})</script>'
def dale(d,up=''):
    # jedno ručně vybrané pokračování, dila.json pole navazuje
    x=P.get(K['navazuje'].get(d['id']))
    if not x: return sou(d,up)
    st=', '.join(filter(None,[(R['un']['nazev']+', ' if x.get('rada')=='un' else '')+FO[x['format']]['jeden'],cas(x)]))
    im=f'<img src="{"" if up=="./" else up}assets/{otisk(x["obraz"])}" alt="" loading="lazy"'+(f' style="object-position:{x["poloha"]}"' if x.get('poloha') else '')+'>' if x.get('obraz') else ''
    return f'<div class="sou dale"><b class="so">Na to navazuje</b><a href="{E0(odkaz(x,up))}" data-dale="{x["id"]}">{im}<span>{E(st)}</span><b>{E(x["nazev"])}</b><span class="px">{E(x.get("perex",""))}</span></a></div>'
def svetla(h): r,g,b=(int(h[i:i+2],16) for i in(1,3,5)); return .299*r+.587*g+.114*b>125
VES='<svg class="zn" viewBox="0 0 319 229" aria-hidden="true"><clipPath id="cv"><circle cx="114.5" cy="114.5" r="100"/></clipPath><circle cx="204.5" cy="114.5" r="100" fill="#B7844E" clip-path="url(#cv)"/><circle cx="114.5" cy="114.5" r="100" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="204.5" cy="114.5" r="100" fill="none" stroke="currentColor" stroke-width="5"/></svg>'
import math
def kolo():
    c=['#A8412A','#47698A','#E0A04D','#C98A80','#6F8F5B','#2F5C5A','#7B5C8C','#D6C4A4'];w=''
    for i,x in enumerate(c):
        t=(i*45-90)*math.pi/180;u=t+math.pi/4
        w+=f'<path d="M150 104L{150+92*math.cos(t):.1f} {104+92*math.sin(t):.1f}A92 92 0 0 1 {150+92*math.cos(u):.1f} {104+92*math.sin(u):.1f}Z" fill="{x}" stroke="#EFE3CF" stroke-width="2.5"/>'
    return f'<div class="kruh"><svg viewBox="0 0 300 330" aria-hidden="true"><g class="kolo">{w}</g><path d="M136 236c-5-6-10-10-9-14 7 3 14 1 25 1s18 2 25-1c1 4-4 8-9 14 27 11 49 36 49 58 0 21-25 30-65 30s-66-9-66-30c0-22 23-47 50-58z" fill="#3b2817"/><path d="M133 236c12 4 26 4 38 0" fill="none" stroke="#E0A04D" stroke-width="4" stroke-linecap="round"/></svg></div>'

def fotek(d):
    n=1+len(d.get('serie',[])); return '' if n==1 else f'{n}\u00a0fotografi'+('e' if n<5 else 'í')
def dlazdice(d,velka=''):  # velka = obraz pro velkou dlaždici hlavní kolekce, stejnou pro všechny formáty
    f,un=d['format'],d.get('rada')=='un'
    n,s,v=VYB.get(d['id'],('',4,''))
    st=(R['un']['nazev']+', '+FO[f]['jeden'].lower()) if un else ('Slova moudrých' if d.get('rada')=='moudri' else FO[f]['jeden'])+(' Na kafe' if d.get('rada')=='kafe' else '')+(', '+d['porad'] if d.get('porad') else '')
    if d.get('stitek'): st=d['stitek']
    if f in('esej','vizual','video','poslech') and not un: st+=', '+AUT[d['autor']]
    if cas(d) and f not in('foto','otazka','zapisek'): st+=', '+casy(d)
    kon='<span class="kon">Návrh</span>' if d.get('stav')=='koncept' else ''
    pil=K['pilire'].get(d.get('pilir')); S=(f'<p class="st"><b class="pi">{E(pil["nazev"])}</b>{E(st)}{kon}</p>' if pil else f'<p class="st">{E(st)}{kon}</p>'); H=f'<h3>{pristup(d,E(d["nazev"]))}</h3>'; X=f'<p class="px">{E(d["perex"])}</p>' if d.get('perex') else ''; M=tm(d)
    img=lambda c='':f'<img{c} src="assets/{otisk(d["obraz"])}" alt="{E(d.get("alt",""))}" loading="lazy"'+(f' style="object-position:{d["poloha"]}"' if d.get('poloha') else '')+'>' if d.get('obraz') else ''
    kl=f'd t-{f}'+(' r-un' if un else '')+(f' v-{d["vzhled"]}' if d.get('vzhled') else ''); sty=''
    if velka: kl='d t-pribeh'; o=f'<img src="assets/{otisk(velka)}" alt="{E(d.get("alt",""))}" loading="lazy"'+(f' style="object-position:{d["poloha"]}"' if d.get('poloha') else '')+'>'+S+H+X+M
    elif un and f!='zapisek': o=VES+S+H+(f'<p class="kd">{E(d["kdo"])}</p>' if d.get('kdo') else '')+X+M
    elif f=='pribeh': o=img()+S+H+X+M
    elif d.get('vzhled')=='vak': o=S+H+X+kolo()+M
    elif d.get('vzhled')=='snimek': kl+=' im'; o=f'<div class="ok">{img(" class=ob")}</div><div class="tx">{S}{H}{X}{M}</div>'
    elif f=='vizual': o=f'<div class="ok">{img(" class=ob")}</div><div class="tx">{S}{H}{X}{M}</div>'
    elif f=='video': o=f'<div class="ok">{img(" class=ob")}<i class="hr"></i></div><div class="tx">{S}{H}{X}{M}</div>'
    elif f=='foto' and d.get('vzhled')=='prani': o=f'<div class="ok">{img(" class=ob")}</div><div class="tx"><blockquote>{re.sub(r"</svg>(.*?)</span></p>$",r"</svg><span>\1</span></span></p>",iniciala.odstavec("<br>".join(E(v) for v in d["vers"]),sum(map(ord,d["id"]))),flags=re.S)}<cite>{E(d["podpis"])}</cite></blockquote>{H}<p class="mi">{E(d["misto"].split(". ",1)[1])}. Foto Daniel Paulus</p>{M}</div>'
    elif f=='foto': o=f'<div class="ok">{img(" class=ob")}</div><div class="tx">{H}{X}<p class="mi">{E(d["misto"])}{". "+fotek(d) if fotek(d) else ""}</p>{M}</div>'
    elif f=='otazka': o=S+H+X+M+f'<p class="pol"><a class="odk" href="{OT}#polozit">Položit vlastní otázku</a></p>'
    elif f=='rozhovor' and vlastni(d): kl+=' sv'; o=f'<div class="ok">{img(" class=ob")}<i class="hr"></i></div><div class="tx">{S}<p class="kd">{E(d["kdo"])}</p>{H}{X}{M}</div>'
    elif f=='rozhovor':
        kd=f'<p class="kd">{E(d["kdo"])}</p>'
        if d.get('obraz'): kl+=' im'; o=f'<div class="ok">{img(" class=ob")}</div><div class="tx">{S}{kd}{H}{X}{M}</div>'
        else: o=S+(f'<p class="cit">„{E(d["citat"])}“</p>' if d.get('citat') else '')+f'<div>{kd}{H}{X}{M}</div>'
    elif f in('obor','zdarma'): o=(f'<div class="ok">{img(" class=ob")}</div>' if d.get('obraz') else '')+f'<div class="tx">{S}{H}{X}{M}</div>'
    else:
        o=S+H+f'<div>{X}{M}</div>' if f in('esej','poslech') else S+X+H+M
        if f=='esej' and d.get('obraz'): kl+=' eo'; o=f'<div class="ok">{img(" class=ob")}</div><div class="tx">{S}{H}{X}{M}</div>'  # esej s vlastním obrazem ho ukáže i na dlaždici
        if pil: sty=f'--b:{pil["barva"]};--t:{"#1B130B" if svetla(pil["barva"]) else "#F2EADC"};'
    hled=' '.join([d['nazev'],d.get('perex',''),d.get('misto',''),' '.join(k['autor']+' '+k['nazev'] for k in PRA.get(d['id'],[])),d.get('kdo',''),d.get('porad',''),AUT[d['autor']],pil['nazev'] if pil else '',FO[f]['jeden'],R.get(d.get('rada'),{}).get('nazev','')]+[T[t]['nazev'] for t in d['temata']])
    at={'id':d['id'],'f':f,'r':d.get('rada',''),'m':' '.join(d['temata']),'a':d['autor'],'minut':d.get('minut',''),'mv':d.get('minut_video') or (d.get('minut','') if d.get('yt') else ''),'mp':d.get('zvuk',{}).get('minut') or (d.get('minut','') if f=='poslech' else ''),'d':d.get('datum',''),'p':' '.join(filter(None,['video' if d.get('yt') else '','poslech' if d.get('zvuk') else ''])),'h':hled,'v':n,'s':s,'t':v}
    if d.get('serie'): at['serie']=json.dumps([[otisk(x['obraz']),x['alt']] for x in d['serie']],ensure_ascii=False)
    if d.get('vers'): at.update(vers='\n'.join(d['vers']),podpis=d['podpis'])
    return f'<article class="{kl} s{s}{" "+v if v else ""}" style="{sty}--s:{s}"'+''.join(f' data-{k}="{E0(str(x))}"' for k,x in at.items())+('' if n else ' hidden')+f'>{o}</article>'

def strojove(d):
    # údaje pro vyhledávače, video se pak může ukázat ve výsledcích s náhledem
    lide=[{'@type':'Person','name':n} for n in {'daniel':['Daniel Paulus'],'kristyna':['Kristýna Paulus']}.get(d['autor'],['Daniel Paulus','Kristýna Paulus'])]
    o={'@context':'https://schema.org','name':d['nazev'],'description':d.get('perex',''),'inLanguage':'cs','publisher':{'@type':'Organization','name':'PAULUS','url':'https://www.paulus.yoga/'}}
    ob=f"{WEB}assets/p-{d['id']}.webp"
    if d.get('yt'):
        o.update({'@type':'VideoObject','thumbnailUrl':ob,'uploadDate':d['datum'],'embedUrl':f"https://www.youtube.com/embed/{d['yt']}",'creator':lide})
        if d.get('minut'): o['duration']=f"PT{d['minut']}M"
    else: o.update({'@type':'Article','headline':d['nazev'],'image':ob,'datePublished':d['datum'],'author':o['publisher'] if d.get('kuratorske') else lide})
    return o
def nejnovejsi():
    # nejnovější dílo jako řádek vedle hledání, samo podle data, ručně přes nejnovejsi.pripnout
    x=[d for d in DILA if d['format'] not in('obor','zdarma') and d.get('datum') and d.get('stav')!='koncept']
    d=P.get(_p) or max(x,key=lambda d:(d['datum'],d.get('poradi',0)))
    return '<p class="nej">Nejnovější '+pristup(d,E(d['nazev']))+'</p>'
def svatky():
    # aktuální kolekce na vlastním podkladu nad přehledem, po datu aktualne.do zmizí
    if not AKT: return ''
    st=next((x for x in json.load(open('kolekce-stranky.json',encoding='utf-8'))['stranky'] if x['nazev']==AK['nazev']),{})
    van=P[HL].get('obraz')=='runge.webp'  # Vánoce mají vlastní zelený podklad a menší obraz pro mobil
    h=dlazdice(P[HL]) if van else dlazdice(P[HL],AK.get('obraz') or (f'p-{HL}.webp' if os.path.exists(f'assets/p-{HL}.webp') else P[HL]['obraz']))
    h=h.replace('loading="lazy"','fetchpriority="high"'+(' srcset="assets/runge-m.webp 860w, assets/runge.webp 1500w" sizes="(max-width:720px) 420px, 1200px"' if van else ''),1)
    i=kid(AK);u=f'{i}.html' if NAHLED else f'kolekce/{i[8:]}/'
    ba='' if van or not st.get('plocha') else f' style="--sv:{st["plocha"]}"'
    return f'<section class="svat{" van" if van else ""}" id="svat"{ba} aria-labelledby="svat-n"><p>Aktuální kolekce</p><h2 id="svat-n">{E(AK["nazev"])}</h2>{"" if van or not st else f"<p class=svp>{E(st["podtitul"])}</p>"}<div class="zed">{h}{"".join(dlazdice(P[x[0]]) for x in AKT)}</div>{"" if van or not st else f"<p class=svo><a href=\"{u}\">Otevřít celou kolekci</a></p>"}</section>'
def skryte():
    # kopie děl z kolekce, aby je v přehledu našlo hledání a výběr
    if not AKT: return ''
    return ''.join(re.sub(r' data-v="[^"]*"',' data-v="" hidden',dlazdice(P[i]),count=1) for i in [HL]+[x[0] for x in AKT])
def rejstrik():
    o=''
    for d in sorted((x for x in DILA if x['format'] not in('obor','zdarma')),key=lambda d:d['datum'],reverse=True):
        o+=f'<details id="i-{d["id"]}"><summary><b>{E(d["nazev"])}</b><span>{(R["un"]["nazev"] if d.get("rada")=="un" else FO[d["format"]]["jeden"])}</span><span class="au">{AUT[d["autor"]]}</span><span>{cas(d) if d["format"]!="foto" else fotek(d)}</span></summary><div class="vn"><div><p>{E(d.get("perex") or d.get("misto"))}</p>{tm(d)}{pristup(d,"Otevřít").replace("<a ","<a class=odk ").replace("<button ","<button class=tl ")}</div><div>{sou(d)}{prameny(d)}</div></div></details>'
    return o
def kid(k):
    # trvalá adresa kolekce z názvu, nezmění se, když přibude jiná kolekce
    import unicodedata
    return 'kolekce-'+re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',k['nazev']).encode('ascii','ignore').decode().lower()).strip('-')
def zpet_kol(d):
    # diskrétní návrat z díla do jeho kolekce, vedle Zpět do Tvorby
    k=next((k for k in K['kolekce'] if d['id'] in k['dila']),None);z='index.html' if NAHLED else '../../'
    return f' <a class="zpet zkol" href="{z}#{kid(k)}">Kolekce {E(k["nazev"])}</a>' if k else ''
def kolekce():
    # obrazové karty, každá vede na stránku své kolekce, výčet děl je až tam
    L=json.load(open('kolekce-stranky.json',encoding='utf-8'))['stranky'];M={x['nazev']:x for x in L};V=[k['nazev'] for k in K['kolekce']]
    if NAHLED: V+=[x['nazev'] for x in L if x['nazev'] not in V]
    o=''
    for n in V:
        k=next((k for k in K['kolekce'] if k['nazev']==n),M.get(n));i=kid(k);u=f'{i}.html' if NAHLED else f'kolekce/{i[8:]}/'
        o+=f'<a id="{i}" href="{u if n in M else "#"+i}"><img src="assets/{k["obraz"]}" alt="{E(k["alt"])}" loading="lazy"><h3>{E(n)}</h3><p>{E(M.get(n,{}).get("podtitul",""))}</p></a>'
    return f'<div class="tri{" ctyr" if len(V)%4==0 else ""}">{o}</div>'
def zacit():
    Z=K['zacit'];li=''.join(f'<li><a href="{P[x]["url"]}"><b>{E(P[x]["nazev"])}</b><span>{E(P[x]["perex"])}</span></a></li>' for x in Z['programy'])
    b=''.join(f'<li><a href="{P[x]["url"]}">{P[x]["nazev"]}</a>'+(f' <a class="pr" href="{P[y]["url"]}">přednáška zdarma</a>' if y else f' <a class="pr" href="{P[x]["url"]}">otevřít stránku</a>')+'</li>' for x,y in Z['obory'])
    return f'<div><h3>Bezplatné programy</h3><ul class="pg">{li}</ul></div><div><h3>Nástroje poznání</h3><ul class="ob2">{b}</ul></div>'
def skutecny(k):
    import os
    return os.path.exists(f'assets/obal-{k["kniha"]["slug"]}.webp')
def prebal(k,up=''):
    s=k['kniha']['slug'];t=E(k['nazev']);au=E(k['autor'])
    if skutecny(k):
        w,h=rozmer(f'obal-{s}.webp')
        return f'<span class="obal pravy"><img src="{up}assets/obal-{s}.webp" alt="Přebal knihy {t}" loading="lazy" width="{w}" height="{h}"></span>'
    if k['kniha'].get('stav')=='koncept': return f'<span class="obal" aria-hidden="true"><b>{t}</b><i>Přebal dodá Daniel</i></span>'
    v=f'<img src="{up}assets/k-{s}.webp" alt="" loading="lazy">' if s!='gebser' else '<svg viewBox="0 0 200 300" aria-hidden="true"><g fill="none" stroke="#D3A166">'+''.join(f'<circle cx="100" cy="196" r="{r}" stroke-width="{w}" opacity="{o}"/>' for r,w,o in((9,9,1),(27,1.6,.95),(46,1.4,.8),(66,1.200,.65),(87,1,.5)))+'</g></svg>'
    return f'<span class="obal o-{s}" aria-hidden="true">{v}<b>{t}</b><i>{au}</i></span>'
KNIHY=[k for k in K['knihovna'] if k.get('kniha') and (NAHLED or k['kniha'].get('stav')!='koncept')]
KN='knihovna.html' if NAHLED else 'knihovna/'
def zbyle(up=''):
    o=''
    for k in K['knihovna']:
        d=[x for x in k['dila'] if x in P]
        if not d or k in KNIHY: continue
        o+=f'<li><p>{E(", ".join(filter(None,[k["autor"],k["rok"]])))}</p><h3>{E(k["nazev"])}</h3><p class="ve">'+', '.join(pristup(P[x],E(P[x]['nazev']),up) for x in d)+'</p></li>'
    return f'<ul>{o}</ul>'
def knihovna():
    return '<div class="police">'+''.join(f'<a href="{KN}#{k["kniha"]["slug"]}">{prebal(k)}<h3>{E(k["nazev"])}</h3><p>{E(k["autor"])}, {E(k["rok"])}</p></a>' for k in KNIHY)+f'</div><p class="celak"><a class="odk" href="{KN}">Otevřít celou Knihovnu</a></p>'
def nesouhlas():
    U=sorted((d for d in DILA if d.get('rada')=='un' and d['format']!='video'),key=lambda d:d['datum'],reverse=True);o=''
    for f,n in(('rozbor','Rozbory'),('esej','Eseje'),('zapisek','Poznámky')):
        o+=f'<div><h3>{n}</h3><ul>'+''.join(f'<li><a href="{d["url"]}" data-dale="{d["id"]}"><b>{E(d["nazev"])}</b><span>{E(", ".join(filter(None,[d.get("kdo") or AUT[d["autor"]],cas(d)])))}</span></a></li>' for d in U if d['format']==f)+'</ul></div>'
    return o
def archiv():
    x=''.join(dlazdice(P[x]) for t in TRO for x in t)
    return x
pouzite=lambda kl:{d[kl] for d in DILA if d.get(kl)}
opt=lambda v,t,x='':f'<option value="{v}"{x}>{t}</option>'
poc=lambda k:sum(d['format']==k or (k=='poslech' and bool(d.get('zvuk'))) for d in DILA)
co=opt('','všechno')+''.join(opt(k,f['vic']) for k,f in FO.items() if k not in('obor','zdarma') and (poc(k)>1 or k=='otazka' and poc(k)))+''.join(opt('rada:'+k,r['ukazte']) for k,r in R.items() if r.get('ukazte') and k in pouzite('rada'))+opt('#kolekce','kolekce')+opt('#knihovna','knihovnu')
te=opt('','cokoli')+''.join(opt(k,t['nazev'],f' data-u="{t["studium"]["url"]}" data-x="{E(t["studium"]["text"])}"' if t.get('studium') else '') for k,t in T.items() if any(k in d['temata'] for d in DILA))

import hledani,iniciala
SOUV=json.dumps({t:' '.join(sorted(set(hledani.slova(x)))) for t,x in K['souvislosti'].items()}); KONC=json.dumps({'k':hledani.KON,'v':hledani.VYJ})
_h=json.load(open('hledani.json',encoding='utf-8')); open('hledani.js','w',encoding='utf-8').write('window.TVORBA_SLOVA='+json.dumps({d['id']:_h[d['id']] for d in DILA if d['id'] in _h},separators=(',',':')))
FACES=open('pisma.css').read(); CSS=open('styl.css').read()+iniciala.CSS; MER=open('mereni.js').read(); JS=MER+open('spolecne.js').read()+open('tvorba.js').read()
GTM='' if NAHLED else "<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f)})(window,document,'script','dataLayer','GTM-W7CCFJW')</script>"
def stranka(titul,popis,telo,skript='',up='',cesta='',sdileni='',obr='og-tvorba.jpg',ld=''):
    css=(FACES+CSS+ram.CSS).replace('url(assets/','url('+up+'assets/')
    hl=f'<!DOCTYPE html><html lang="cs"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titul}</title><meta name="description" content="{E(popis)}"><meta name="robots" content="{"noindex,nofollow" if NAHLED else "index,follow,max-image-preview:large"}">'
    if not NAHLED: hl+=f'<link rel="canonical" href="https://cz.paulus.yoga/tvorba/{cesta}"><meta property="og:type" content="website"><meta property="og:locale" content="cs_CZ"><meta property="og:site_name" content="PAULUS"><meta property="og:url" content="https://cz.paulus.yoga/tvorba/{cesta}"><meta property="og:title" content="{E(sdileni or titul)}"><meta property="og:description" content="{E(popis)}"><meta property="og:image" content="https://cz.paulus.yoga/tvorba/assets/{obr}">'+('<meta property="og:image:width" content="1200"><meta property="og:image:height" content="1200">' if obr.startswith("og-") else "")+f'<meta name="twitter:card" content="{"summary" if obr.startswith("og-") else "summary_large_image"}">'
    if ld and not NAHLED: hl+='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+'</script>'
    lista=ram.hlavicka(TV,up)
    pata=ram.paticka(up)
    return hl+f'<link rel="icon" type="image/png" href="{up}assets/favicon.png?v=6"><link rel="apple-touch-icon" href="{up}assets/favicon.png?v=6">{GTM}<style>{css}</style></head><body>{lista}{telo}{pata}<script>{skript}</script></body></html>'
# Odběr nových textů: formulář jde rovnou do Podie, stránka paulus.yoga/nove-texty, štítek Tvorba · nové texty. Údaje formuláře dává /api/odber?k=tvorba.
ODJS='''(function(){var f=document.getElementById('odb');if(!f)return;var Z='https://www.paulus.yoga/nove-texty',e=f.elements.email,b=f.querySelector('button'),h=document.getElementById('odh'),p,poslano;
window.odbChyba=function(){f.dataset.zaloha='1';return true};
function priprav(){return p=p||fetch('/api/odber?k=tvorba').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){if(!j.token)throw 0;f.action=j.action;f.elements.email_signup_form_id.value=j.id;f.elements.email_signup_form_token.value=j.token;
return new Promise(function(ok,ne){var s=document.createElement('script');s.src='https://challenges.cloudflare.com/turnstile/v0/api.js';s.async=true;s.onload=ok;s.onerror=ne;document.head.appendChild(s)})})}
e.addEventListener('focus',function(){priprav().catch(window.odbChyba)},{once:true});
f.addEventListener('submit',function(x){x.preventDefault();if(poslano)return;poslano=true;b.disabled=true;h.textContent='Odesílá se.';
try{(function(){(window.dataLayer=window.dataLayer||[]).push(arguments)})('event','tvorba_odber',{send_to:'G-Z7SW8MS2JL',content_type:'tvorba',content_id:f.dataset.misto})}catch(q){}
priprav().then(function(){return new Promise(function(ok,ne){var n=0,t=setInterval(function(){var k=f.querySelector('[name=cf-turnstile-response]');if(k&&k.value){clearInterval(t);ok()}else if(f.dataset.zaloha||++n>100){clearInterval(t);ne()}},150)})}).then(function(){try{navigator.sendBeacon('FORMULAR_URL',new URLSearchParams({dilo:'nový odběratel Tvorby',zprava:'K odběru nových textů se právě přihlásil nový člověk. Přihlásil se tady: '+location.pathname,email:e.value.trim(),sekund:Math.round(performance.now()/1000)}))}catch(q){}HTMLFormElement.prototype.submit.call(f)}).catch(function(){location.href=Z})});
window.addEventListener('pageshow',function(q){if(q.persisted){poslano=false;b.disabled=false;h.textContent=''}})})();
'''.replace('FORMULAR_URL',json.load(open('dila.json',encoding='utf-8'))['formular'])
def odber(misto): return f'''<section class="odb" id="odber" aria-labelledby="odb-n"><div class="w"><div><h2 id="odb-n">Dejte mi vědět o{chr(160)}nových textech</h2><p>{E("Jednou za měsíc vám pošleme e-mail s novými příběhy, eseji a rozhovory. Když nic nového nebude, nenapíšeme.")}</p><p class="odkan">Sledovat nás můžete i v kanálu na <a href="https://whatsapp.com/channel/0029VaLZNym8fewmrzHj9K1Z" target="_blank" rel="noopener">WhatsAppu</a> nebo na <a href="https://www.messenger.com/channel/paulus.yoga" target="_blank" rel="noopener">Facebooku</a>.</p></div><form id="odb" method="post" action="https://www.paulus.yoga/nove-texty" data-misto="{misto}"><label for="ode">Váš e-mail</label><div class="odr"><input id="ode" type="email" name="email" required autocomplete="email"><button type="submit">Dejte mi vědět</button></div><input type="hidden" name="email_signup_form_id"><input type="hidden" name="email_signup_form_token"><div class="cf-turnstile" data-sitekey="0x4AAAAAAAJ5kwYW6AH1ybLx" data-appearance="interaction-only" data-theme="dark" data-error-callback="odbChyba"></div><p id="odh" role="status"></p><p class="odm">{E("Občas přidáme pozvánku na kurz nebo setkání. Odhlásit se můžete jedním kliknutím v každém")} <span class="ne">e-mailu.</span> <a href="https://www.paulus.yoga/privacy">Zásady ochrany osobních údajů</a></p></form></div></section>'''
TV='index.html' if NAHLED else WEB
MAPA_T='mapa-temat.html' if NAHLED else 'mapa-temat/'
hlavni=f'''<main><div class="w"><div class="uvod">{iniciala.nadpis()}
<p class="oco">Příběhy, eseje, rozhovory, obrazy a další tvorba Daniela a Kristýny Paulus.</p>
<p class="veta">Ukažte mi <select id="co" aria-label="Formát nebo řada">{co}</select> na téma <select id="tema" aria-label="Téma">{te}</select>, co zabere <select id="cas" aria-label="Čas">{opt("","jakkoli dlouho")}{opt("10","do deseti minut")}{opt("30","do půl hodiny")}{opt("vic","víc než půl hodiny")}</select></p>
<div class="pod"><input type="search" id="hledat" placeholder="Nebo napište slovo" aria-label="Hledat v Tvorbě"><button class="tl" id="nahoda" type="button">Nechte se překvapit</button><button class="tl" id="moje" type="button" hidden></button>{nejnovejsi()}</div></div>
<div class="stavv" id="vysledek" hidden aria-live="polite"><h2 id="nadpis"></h2><span id="pocet"></span><a id="studium" hidden></a><button type="button" id="zrus">Zpět na celou Tvorbu</button></div>
{svatky()}<div class="zed" id="zed" data-trojice='{json.dumps(TRO)}' data-souv='{SOUV}' data-kon='{KONC}'>{"" if AKT else '<h2 class="hlz vh" data-v="0">Právě doporučujeme</h2>'+dlazdice(P[HL])}<h2 class="hlz" data-v="2">Nově v Tvorbě</h2>{"".join(dlazdice(P[x]) for x in NOVE)}<h2 class="hlz" data-v="19">Náš výběr</h2>{"".join(dlazdice(P[x]) for x in VYB if x not in NOVE and x!=HL and x not in {a[0] for a in AKT})}<p class="vicv" data-v="59"><button class="tl" type="button">Ukázat celý výběr</button></p>{archiv()}{"".join(dlazdice(d) for d in DILA if d["id"] not in VYB and not any(d["id"] in t for t in TRO))}{skryte()}</div><p class="dalsi"><button class="tl" id="dalsi" type="button" hidden></button></p></div>
<div id="dal">{odber("uvod")}<section class="kol" id="kolekce"><div class="w"><h2 class="hl">Tematické kolekce</h2>{kolekce()}<p class="kmapa"><a class="odk" href="{MAPA_T}">Podívejte se na mapě témat, co s čím souvisí</a></p></div></section>
<section class="un"><div class="w"><div class="uh"><div><h2>Umění nesouhlasu</h2><p>Myslet samostatně. Mluvit odvážně. Nesouhlasit kultivovaně.</p></div>{VES}</div><div class="ut">{nesouhlas()}</div><p class="uz"><a href="{E0(odkaz(P["un-proc"]))}" data-dale="un-proc">Proč projekt vznikl, video</a><a href="https://www.umeninesouhlasu.cz/">Celý projekt na umeninesouhlasu.cz</a></p></div></section>
<section class="kni" id="knihovna"><div class="w"><h2 class="hl">Knihovna</h2><p class="lead">Knihy, příběhy a obrazy, ze kterých vycházíme, a co z nich u nás vzniklo.</p>{knihovna()}</div></section>
<section class="rejstrik w" id="vse"><h2 class="hl">Celá Tvorba</h2>{rejstrik()}<button class="tl" id="vic" type="button" hidden></button><p class="vse-t">Tady je výběr. Všechny psané texty najdete na stránce <a class="odk" href="https://www.paulus.yoga/blog">Eseje a články</a>.</p></section>
<section class="zac"><div class="w"><h2>Chcete jít hlouběji?</h2><div class="z2">{zacit()}</div></div></section></div></main><p id="toast" role="status"></p>
<dialog id="dg" aria-label="Fotografie"><button type="button" class="kriz" id="gk" aria-label="Zavřít"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg></button><div class="in"><div class="pl"><img id="gi" src="assets/mraky.webp" alt=""></div><div class="ov"><p id="gp"></p><button id="gz" type="button">Předchozí</button><button id="gd" type="button">Další</button><button id="gx" type="button">Zavřít</button></div></div></dialog>
<dialog id="nh" aria-label="Náhodný výběr"><button type="button" class="kriz" id="nk2" aria-label="Zavřít"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg></button><div id="nk"></div><div id="ns"></div><div class="ov"><button class="tl p" id="nj" type="button">Vyberte jiné</button><button class="tl" id="nx" type="button">Zavřít</button></div></dialog>'''
popis='Příběhy v obrazech, eseje, rozhovory, videa a fotografie Daniela a Kristýny Paulus. O józe, psychologii, mýtech, vztazích a obyčejném životě.'
open('index.html','w',encoding='utf-8').write(stranka('Tvorba' if NAHLED else 'Tvorba, příběhy, eseje a rozhovory · INFO | PAULUS',popis,hlavni,JS+ODJS,sdileni='Tvorba · Daniel a Kristýna Paulus'))

# Vaše otázky
odp=json.load(open('odpovedi.json',encoding='utf-8')); o=''
for a in odp:
    if a['id'] not in P: continue
    d=P[a['id']]; up='' if NAHLED else '../'
    s=''.join(f'<li><a href="{E0(odkaz(x,up))}" data-dale="{x["id"]}">{E(x["nazev"])}</a></li>' for x in souvisi(d) if x['format']!='foto')
    o+=f'<article class="dop"><div><p>{E(a["odkud"])}</p><h2>{E(d["nazev"])}</h2></div><div class="od">{"".join(f"<p>{E(p)}</p>" for p in a["text"])}<p class="pd">{E(a["podpis"])}</p><p><a class="odk" href="{E(d["url"])}" data-dale="{d["id"]}">Celá odpověď, {cas(d)}</a></p><div class="sou"><b class="so">Souvisí s tím</b><ul>{s}</ul></div></div></article>'
ZP='index.html' if NAHLED else '../'
ot=f'''<main><div class="w"><div class="uvod"><a class="zpet" href="{ZP}">← Zpět do Tvorby</a>{iniciala.nadpis_otazky()}<p class="veta" style="line-height:1.4">Otázky, které nám posíláte, a naše odpovědi. O józe, vztazích, poznání, zdraví, spiritualitě i obyčejném životě.</p><div class="pod"><a class="tl p" href="#polozit">Položit otázku</a></div></div>{o}</div>
<section class="fo" id="polozit"><div class="w fg"><div class="fl"><img src="{"" if NAHLED else "../"}assets/spolecny.webp" alt="Kristýna a Daniel Paulus"><h2>Napište nám</h2><p>Zajímá nás, na co se ptáte a nad čím přemýšlíte. Každou zprávu si přečteme a k některým otázkám se vrátíme v textech, videích nebo rozhovorech.</p></div>
<form id="fo" class="dopis"><p id="kd" hidden><span></span><button type="button" id="kx">Zrušit</button></p>
<label class="os" for="ot">Milá Kristýno, milý Danieli,</label><textarea id="ot" required rows="7" placeholder="tady začněte psát"></textarea>
<div class="pp2"><label>Jméno<input type="text" id="jm" autocomplete="name" placeholder="nepovinné"></label><label>Váš e-mail<input type="email" id="em" autocomplete="email" required></label></div>
<label class="zs"><input type="checkbox" id="sv"><span>Otázku i s odpovědí můžete zveřejnit, bez mého jména.</span></label><input id="we" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="tl p" id="od">Odeslat</button><p id="hot" role="status"></p></form></div></section></main>'''
fj=f"var URL_ODESLANI={json.dumps(K.get('formular',''))},NAHLED={str(NAHLED).lower()};"+MER+open('otazky.js').read()
if NAHLED: open('vase-otazky.html','w',encoding='utf-8').write(stranka('Vaše otázky','Otázky čtenářů a odpovědi Daniela a Kristýny Paulus.',ot,fj,'','vase-otazky/'))
else:
    os.makedirs('vase-otazky',exist_ok=True); open('vase-otazky/index.html','w',encoding='utf-8').write(stranka('Vaše otázky a naše odpovědi · INFO | PAULUS','Otázky, které nám posíláte, a odpovědi Daniela a Kristýny Paulus. O józe, vztazích, poznání, zdraví i obyčejném životě. Zeptat se můžete i vy.',ot,fj,'../','vase-otazky/','Vaše otázky · Daniel a Kristýna Paulus','og-otazky.jpg'))
# Knihovna
up='' if NAHLED else '../';kt=''
for k in KNIHY:
    b=k['kniha'];d=[x for x in k['dila'] if x in P]
    kt+=f'<article class="kniha" id="{b["slug"]}"><div class="ko">{prebal(k,up)}</div><div class="kx"><h2>{E(k["nazev"])}</h2><p class="ka">{E(k["autor"])}, {E(k["rok"])}<br>{E(b["jazyk"])}{" <a class=odk href="+chr(34)+E0(b["odkaz"][1])+chr(34)+" target=_blank rel=noopener>"+E(b["odkaz"][0])+"</a>" if b.get("odkaz") else ""}</p>{"".join(f"<p>{E(x)}</p>" for x in b["o"])}'+(f'<p class="kc">„{E(b["citat"])}“ <span>{E(k["autor"])}, z předmluvy, vlastní překlad</span></p>' if b.get('citat') else '')+f'<h3>{E(b["nadpis"]) if b.get("nadpis") else "Co si z ní beru"}</h3>{"".join(f"<blockquote>{E(x)}</blockquote>" for x in b["my"])}<p class="kz">Daniel. {E(b["zdroj"])}.</p><h3>Kde začít číst</h3>{"".join(f"<p>{E(x)}</p>" for x in b["kde"])}<h3>{E(b.get("nadpis_del","Co z ní u nás vzniklo"))}</h3><p>{", ".join("<a class=odk href="+chr(34)+E0(odkaz(P[x],up))+chr(34)+" data-dale="+chr(34)+x+chr(34)+">"+E(P[x]["nazev"])+"</a>" for x in d)}</p>'+(f'<p>Souvisí s ní i '+", ".join("<a class=odk href="+chr(34)+E0(odkaz(P[x],up))+chr(34)+" data-dale="+chr(34)+x+chr(34)+">"+E(P[x]["nazev"])+"</a>" for x in b["souvisi"] if x in P)+'.</p>' if any(x in P for x in b.get("souvisi",[])) else '')+'</div></article>'
kp=f'<main class="knih"><div class="w"><div class="uvod"><a class="zpet" href="{"index.html" if NAHLED else "../"}">← Zpět do Tvorby</a>{iniciala.nadpis_knihovna()}<p class="veta" style="line-height:1.4">Knihy, ke kterým se vracíme, a co si z nich bereme.</p></div>{kt}<section class="kni kdal"><h2 class="hl">Další knihy, příběhy a obrazy</h2>{zbyle(up)}</section>{"" if all(map(skutecny,KNIHY)) else "<p class=kpoz>Kreslené přebaly jsou naše vlastní, nejsou to obálky vydavatelů.</p>"}</div></main>'
if NAHLED: open('knihovna.html','w',encoding='utf-8').write(stranka('Knihovna','Knihy, ze kterých vycházíme.',kp,MER,'','knihovna/'))
else:
    os.makedirs('knihovna',exist_ok=True); open('knihovna/index.html','w',encoding='utf-8').write(stranka('Knihovna, knihy, ke kterým se vracíme · INFO | PAULUS','Knihy o stínu, vědomí a starých příbězích, ke kterým se Daniel a Kristýna Paulus vracejí. O čem jsou, co si z nich bereme a kde v nich začít číst.',kp,MER,'../','knihovna/','Knihovna · Daniel a Kristýna Paulus'))
for d in DILA:
    if not vlastni(d): continue
    ZV='index.html' if NAHLED else '../../'; i=d['id'];up='' if NAHLED else '../../';un=d.get('rada')=='un'
    st=f'Rozhovor, {d["porad"]}, {cas(d)}' if d.get('porad') else f'{R["un"]["nazev"]+", video" if un else "Slova moudrých" if d.get("rada")=="moudri" else "Video"}, {AUT[d["autor"]]}, {cas(d)}'
    po=f'assets/p-{i}.webp';yt=d.get('yt')
    if not yt: st=', '.join(filter(None,[d.get('stitek') or FO[d['format']]['jeden'],'' if d.get('kuratorske') else AUT[d['autor']],cas(d)]))
    med=f'<button type="button" class="pre" id="pre" data-yt="{yt}" aria-label="Přehrát video"><img src="{up}{po}" alt=""><i class="hr"></i></button>' if yt else f'<img class="snim" src="{up}{po}" alt="{E(d.get("alt",""))}">'
    if d.get('rytiny'): med=''.join(list_(x,up) for x in d['rytiny'])
    elif not yt and d.get('popis'): med=med.replace('class="snim"','class="snim spop"')+f'<p class="podc">{E(d["popis"])}</p>'
    dole=f'<p class="nayt"><a class="odk" href="https://www.youtube.com/watch?v={yt}">Otevřít na YouTube</a></p>' if yt else ''
    if d.get('obrazovky'):
        # vizuální esej, obrazovky pod sebou, text ke každé je ve stejném pořadí v poli text
        ob='';n=0
        for x,p in zip(d['obrazovky'],d['text']):
            n+=bool(x);ob+=f'<section class="obz{" jent" if not x else "" if n%2 else " vpr"}">{list_(x,up) if x else ""}<p>{E(p)}</p></section>'
        t=f'''<main class="vi vobz"><div class="w"><a class="zpet" href="{ZV}">← Zpět do Tvorby</a>{zpet_kol(d)}<p class="st">{E(st)}</p><h1>{E(d["nazev"])}</h1><p class="lead">{E(d["perex"])}</p>{ob}{kurz(d["kurz"]) if d.get("kurz") else ""}<div class="vt"><div>{vod(d,up)}{pod(d)}{tm(d,up,True)}{prameny(d,up,True)}</div>{dale(d,up or "./")}</div></div></main><p id="toast" role="status"></p>'''
    elif d.get('rytiny') or d.get('cteni') or d.get('pod') or d.get('popis'):
        # text s rytinami nebo s popiskem, jedna rytina vedle textu, dvě vedle sebe nad ním
        jedna=len(d.get('rytiny',[]))==1;dve=len(d.get('rytiny',[]))>1
        t=f'''<main class="vi{" vjed" if jedna else ""}"><div class="w"><a class="zpet" href="{ZV}">← Zpět do Tvorby</a>{zpet_kol(d)}<p class="st">{E(st)}</p><h1>{E(d["nazev"])}</h1><p class="lead">{E(d["perex"])}</p>{"<div class=dve>"+med+"</div>" if dve else ""}<div class="vt"><div>{"" if jedna or dve else med}{iniciala.odstavec(E(d["text"][0]),sum(map(ord,i)))}{"".join(f"<p>{E(p)}</p>" for p in d["text"][1:])}{cteni(d)}{vod(d,up)}{pod(d)}{tm(d,up,True)}{prameny(d,up,True)}</div><div class="vedle">{med if jedna else ""}{dale(d,up or "./")}</div></div></div></main><p id="toast" role="status"></p>'''
    else:
        t=f'''<main class="vi{" vun" if un else ""}"><div class="w"><a class="zpet" href="{ZV}">← Zpět do Tvorby</a>{zpet_kol(d)}<p class="st">{E(st)}</p><h1>{E(d["nazev"])}</h1>{"<p class=kdo>"+E(d["kdo"])+"</p>" if d.get("kdo") else ""}{med if yt else ""}<div class="vt"><div>{"" if yt else med}{iniciala.odstavec(E(d["text"][0]),sum(map(ord,i)))}{"".join(f"<p>{E(p)}</p>" for p in d["text"][1:])}{tm(d,up,True)}{dole}</div>{dale(d,up or "./")}</div></div></main><p id="toast" role="status"></p>'''
    t=t.replace('</div></main>','</div>'+odber(i)+'</main>',1)
    h=stranka(d['nazev']+('' if NAHLED else ' | PAULUS'),d['perex'],t,MER+open('spolecne.js').read()+(open('video.js').read() if yt else '')+(open('videood.js',encoding='utf-8').read() if d.get('video_od') else '')+ODJS,up,f'{druh(d)}/{i}/',d['nazev'],po.split('/')[1],strojove(d))
    if NAHLED: open(f'{druh(d)}-{i}.html','w',encoding='utf-8').write(h)
    else: os.makedirs(f'{druh(d)}/{i}',exist_ok=True); open(f'{druh(d)}/{i}/index.html','w',encoding='utf-8').write(h)
print(f'Hotovo, {len(DILA)} děl.')
if os.path.exists('kolekce-stranky.json'): exec(open('stranky_kolekci.py',encoding='utf-8').read())  # stránky kolekcí a mapa témat
