"""Nová mapa témat. Spouští ho stranky_kolekci.py, sám o sobě neběží. Obsah je v mapa-temat.json, vzhled mapa-temat.css, chování mapa-temat.js.
   Dokud má mapa-temat.json stav koncept, ukáže se jen v náhledu a web má dosavadní mapu."""
MT=json.load(open('mapa-temat.json',encoding='utf-8'))
tslug=lambda t:slug(t).replace('kolekce-','')
def mt_data():
    """Témata a díla, která se smějí ukázat. Naostro jen vydaná díla, vedlejší téma s jediným dílem se vynechá."""
    di={x:list(t) for x,t in MT['dila'].items() if x in P or x in PL};te=MT['temata']
    for x,t in di.items():
        if not 2<=len(t)<=3 or any(q not in te for q in t): sys.exit(f'Mapa témat: dílo {x} musí mít dvě až tři známá témata')
    if not NAHLED:
        for x,t in di.items():
            if len(t)==3 and sum(t[2] in q for q in di.values())<2: t.pop()
    return {t:v for t,v in te.items() if any(t in q for q in di.values())},di
def mt_dilo(x):
    if x not in P: return dict(n=PL[x][0],s=PL[x][1]+', připravujeme',p='',o='',a=E(PL[x][0]),plan=1)
    d=P[x];return dict(n=d['nazev'],s=druhd(x)+(', připravujeme' if d.get('stav')=='koncept' else ''),p=d.get('perex') or d.get('misto',''),o=obrd(x,1),a=pris(d,E(d['nazev'])),plan=d.get('stav')=='koncept')
def mt_html(te,di,V,kol,uvod,nad=''):
    """te témata, di dílo a jeho témata, V dílo a jeho údaje, kol seznam kolekcí (nazev, barva, podtitul, soubor, dila)"""
    OK=MT['okruhy'];KR=318;L,T_,W_,H_=-550,-490,1100,1030  # témata stojí v kruhu v pořadí z mapa-temat.json, okruhy odděluje mezera
    sk={o:[t for t in te if te[t]['okruh']==o] for o in OK};sk={o:l for o,l in sk.items() if l};kr=2*math.pi/(len(te)+1.1*len(sk));u=-math.pi/2-(len(next(iter(sk.values())))-1)*kr/2;uh={}
    for l in sk.values():
        for t in l: uh[t]=u;u+=kr
        u+=1.1*kr
    bd=lambda r,a:(r*math.cos(a),r*math.sin(a));X={t:bd(KR,a) for t,a in uh.items()}
    ma={t:[x for x in di if t in di[x]] for t in te};par={}
    for x,t in di.items():
        for b in t[1:]: par.setdefault(tuple(sorted((t[0],b),key=list(te).index)),[]).append(x)
    kx=lambda l:' '.join(f'k{i}' for i,k in enumerate(kol) if set(k['dila'])&set(l))
    car=gra=bod=sek=''
    for i,((a,b),l) in enumerate(par.items()):
        (x1,y1),(x2,y2)=X[a],X[b];mx,my=(x1+x2)*.06,(y1+y2)*.06;q=lambda p,c:p+(c-p)*.62  # čára se klene ke středu kruhu
        gra+=f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2+.1:.1f}" y2="{y2+.1:.1f}"><stop offset=".1" stop-color="{OK[te[a]["okruh"]]}"/><stop offset=".9" stop-color="{OK[te[b]["okruh"]]}"/></linearGradient>'
        car+=f'<path{" class=pl" if all(V[x]["plan"] for x in l) else ""} data-i="{i}" data-t="{E0(a)}|{E0(b)}" data-k="{kx(l)}" data-d="{" ".join(l)}" stroke="url(#g{i})" stroke-width="{min(1.6+2.6*(len(l)-1),11):.1f}" d="M{x1:.1f} {y1:.1f}C{q(x1,mx):.1f} {q(y1,my):.1f} {q(x2,mx):.1f} {q(y2,my):.1f} {x2:.1f} {y2:.1f}"/>'
        if len(l)>1:
            bod+=f'<button type="button" class="mbo" data-i="{i}" data-jdi="s{i}" aria-label="{E0(a)} a {E0(b)}, společné příspěvky: {len(l)}" hidden>{len(l)}</button>'
            sek+=f'<section data-p="s{i}" data-t="{E0(a)}|{E0(b)}" hidden><h2>{E(a)} a {E(b)}</h2><p class="mot">Co tato dvě témata spojuje.</p>{mt_rady(l,V,3)}{mt_dal([(a,0),(b,0)],"Pokračovat k tématu")}</section>'
    pas=''
    for o,l in sk.items():
        (x1,y1),(x2,y2)=bd(KR,uh[l[0]]-.09),bd(KR,uh[l[-1]]+.09)
        pas+=f'<path d="M{x1:.1f} {y1:.1f}A{KR} {KR} 0 0 1 {x2:.1f} {y2:.1f}" stroke="{OK[o]}"/>'
    nej=max(len(l) for l in ma.values())
    uzl=''.join(f'<circle data-t="{E0(t)}" cx="{x:.1f}" cy="{y:.1f}" r="{6+13*math.sqrt(len(ma[t])/nej):.1f}" fill="{OK[te[t]["okruh"]]}"/>' for t,(x,y) in X.items())
    def mist(t):
        a=uh[t];vl=math.cos(a)<-.001;x,y=bd(KR+20,a);g=math.degrees(a)+(180 if vl else 0)
        return f'{" vl" if vl else ""}" style="left:{(x-L)/W_*100:.2f}%;top:{(y-T_)/H_*100:.2f}%;--u:{g:.1f}deg'
    tl=''.join(f'<div class="mo" style="--o:{OK[o]}">'+''.join(f'<button type="button" data-t="{E0(t)}" aria-pressed="false" aria-controls="mp" class="mt{" v2" if len(ma[t])>.5*nej else ""}{mist(t)}">{E(t)}</button>' for t in l)+'</div>' for o,l in sk.items())
    leg=''.join(f'<span><i style="background:{OK[o]}"></i>{E(MT["nazvy_okruhu"][o])}</span>' for o in sk)
    for t,v in te.items():
        l=ma[t];vyd=[x for x in l if V[x]['o']] or l
        z=v.get('zacnete') if v.get('zacnete') in l else vyd[0];zb=[x for x in l if x!=z]
        h=v.get('hloub') if v.get('hloub') in zb else (zb or [None])[0];zb=[x for x in zb if x!=h]
        so={}
        for (a,b),q in par.items():
            if t in(a,b): so[b if a==t else a]=len(q)
        sek+=f'<section data-p="{E0(t)}" id="p-{tslug(t)}" style="--o:{OK[v["okruh"]]}" hidden><h2>{E(t)}</h2><p class="mot">{E(v["otazka"])}</p>{mt_velka(z,V,"Začněte zde")}{f"<h3 class=mn>Jít hlouběji</h3><ul class=mr>{mt_rada(h,V)}</ul>" if h else ""}{mt_dal(sorted(so.items(),key=lambda q:-q[1])[:8],"Pokračovat k tématu")}{f"<h3 class=mn>Také sem patří</h3>{mt_rady(zb,V,4)}" if zb else ""}</section>'
    for i,k in enumerate(kol):
        l=[x for x in k['dila'] if x in di]
        sek+=f'<section data-p="k{i}" data-h="{slug(k["nazev"])}" style="--o:{k["barva"]}" hidden><p class="mn">Kolekce</p><h2>{E(k["nazev"])}</h2><p class="mot">{E(k["podtitul"])}</p>{f"""<p><a class="odk" href="{k["soubor"]}">Otevřít kolekci</a></p>""" if k["soubor"] else ""}{mt_rady(l,V,6)}</section>'
    uv=''.join(f'<li style="--o:{OK[te[t]["okruh"]]}"><button type="button" data-jdi="{E0(t)}">{E(te[t]["otazka"])}</button></li>' for t in uvod if t in te)
    ko=''.join(f'<option value="k{i}">{E(k["nazev"])}</option>' for i,k in enumerate(kol))
    pl='<p class="mpz">Přerušovaná čára vede k tomu, co teprve připravujeme.</p>' if any(v['plan'] for v in V.values()) else ''
    js=json.dumps({x:[V[x]['n'],di[x][0]] for x in di},ensure_ascii=False).replace('</','<\\/')
    ad=json.dumps({'tema-'+tslug(t):t for t in te}|{slug(k['nazev']):f'k{i}' for i,k in enumerate(kol)},ensure_ascii=False)
    return f'''<main class="mapa2"><div class="w"><a class="zpet" href="{HLAV()}">← Zpět do Tvorby</a>{nad}<header class="mh"><h1>Mapa témat</h1><p>Vyberte téma, které vás zajímá, a objevujte souvislosti mezi příběhy, eseji, rozhovory, obrazy a praxí. Úplný seznam i s knihami najdete v části <a class="odk" href="{HLAV()}#vse">Celá Tvorba</a>.</p></header>
<div class="mg"><div class="ml"><div class="mp"><svg viewBox="{L} {T_} {W_} {H_}" aria-hidden="true"><defs>{gra}</defs><g class="pas">{pas}</g><g class="car">{car}</g><g class="uzl">{uzl}</g></svg>{tl}{bod}</div><p class="mleg">{leg}</p><div class="mz"><label>Zvýraznit kolekci <select id="mk"><option value="">žádnou</option>{ko}</select></label>{pl}</div></div>
<div class="mpan" id="mp"><div class="mno"><button type="button" id="mzp" hidden>← Všechna témata</button><nav id="mce" aria-label="Vaše cesta po mapě" hidden></nav></div><p id="mod" hidden></p><div aria-live="polite"><section data-p=""><h2>Začněte otázkou</h2><ul class="mq">{uv}</ul></section>{sek}</div></div></div></div></main><script type="application/json" id="mdi">{js}</script><script type="application/json" id="mad">{ad}</script><p id="toast" role="status"></p>'''
def mt_velka(x,V,n):
    v=V[x];return f'<h3 class="mn">{n}</h3><article class="mv{"" if v["o"] else " bez"}" data-d="{x}">{f"<div>{v[chr(111)]}</div>" if v["o"] else ""}<h4>{v["a"]}</h4><p class="ms">{E(v["s"])}</p>{f"<p>{E(v[chr(112)])}</p>" if v["p"] else ""}</article>'
def mt_rada(x,V):
    v=V[x];return f'<li data-d="{x}"{"" if v["o"] else " class=bez"}>{f"<div>{v[chr(111)]}</div>" if v["o"] else ""}<span><b>{v["a"]}</b><small>{E(v["s"])}</small></span></li>'
def mt_rady(l,V,n):
    r=''.join(mt_rada(x,V) for x in l[:n]);z=l[n:]
    return f'<ul class="mr">{r}</ul>'+(f'<details class="mda"><summary>Ukázat další ({len(z)})</summary><ul class="mr">{"".join(mt_rada(x,V) for x in z)}</ul></details>' if z else '')
def mt_dal(l,n):
    return f'<h3 class="mn">{n}</h3><p class="mso">'+''.join(f'<button type="button" data-jdi="{E0(t)}">{E(t)}</button>' for t,_ in l)+'</p>'
def mt_stranka(soubor,adresa,titul,telo):
    h=stranka(titul if NAHLED else 'Mapa témat, co s čím souvisí | PAULUS','Podívejte se, jak spolu v Tvorbě souvisejí témata, příběhy, eseje, rozhovory a kolekce.',telo,MER+open('spolecne.js',encoding='utf-8').read()+open('mapa-temat.js',encoding='utf-8').read(),U,adresa,'Mapa témat · Tvorba').replace('</style></head>',KCSS+open('mapa-temat.css',encoding='utf-8').read()+'</style></head>',1)
    zapis(soubor,adresa,h)
def mt_sestav():
    te,di=mt_data();V={x:mt_dilo(x) for x in di}
    kol=[dict(nazev=s['nazev'],barva=s['barva'],podtitul=s['podtitul'],soubor=soub(s['nazev']),dila=vdile(s)) for s in KS['stranky']]
    mt_stranka('mapa-temat.html','mapa-temat/','Mapa témat',mt_html(te,di,V,kol,MT['uvod']))
    ch=[x for x in P if x not in MT['dila'] and P[x].get('format') not in('obor','zdarma')]
    if ch: print('Mapa témat, zatím nezařazeno:',', '.join(ch))
    print('Mapa témat:',len(te),'témat',len(di),'děl')
    return te,di
def mt_zkouska():
    """Jen náhled: hustota s vymyšlenými díly a kolekcemi, nikdy nejde na web."""
    if not NAHLED: return
    import random;r=random.Random(7);te=MT['temata'];n=list(te);bl={a:sorted((b for b in n if b!=a),key=lambda b:abs(n.index(a)-n.index(b))) for a in n}
    ob=[x for x in MT['dila'] if x in P and obrd(x,1)];di={};V={}
    for i in range(240):
        a=r.choice(n);b=r.choice(bl[a][:4]) if r.random()<.93 else r.choice(bl[a]);x=f'zk{i}';di[x]=[a,b];q=r.choice(ob)
        V[x]=dict(n=f'Zkušební dílo {i+1}',s=f'{r.choice(["Esej","Video","Rozhovor","Příběh v obrazech"])}, {r.randint(2,60)}\u00a0min',p='Vymyšlený záznam pro zkoušku hustoty.',o=obrd(q,1) if i%3 else '',a=f'Zkušební dílo {i+1}',plan=0)
    kol=[dict(nazev=f'Zkušební kolekce {i+1}',barva='#5B7034',podtitul='Vymyšlená kolekce pro zkoušku.',soubor='',dila=r.sample(list(di),7)) for i in range(40)]
    mt_stranka('mapa-zkouska.html','','Zkouška hustoty',mt_html(te,di,V,kol,MT['uvod'],'<p class="mzk">Zkouška hustoty: 240 vymyšlených děl a 40 vymyšlených kolekcí. Nejde o obsah Tvorby.</p>'))
def mt_odkazy(di):
    """Zpětné odkazy z děl uvnitř Tvorby na jejich témata v mapě."""
    for x,t in di.items():
        f=next((f for f in ((f'text-{x}.html',f'video-{x}.html') if NAHLED else (f'text/{x}/index.html',f'video/{x}/index.html')) if os.path.exists(f)),None)
        if not f: continue
        m='mapa-temat.html' if NAHLED else '../../mapa-temat/';h=open(f,encoding='utf-8').read()
        o='<nav class="mzd" aria-label="Témata na mapě" style="border-top:1px solid var(--linka);margin-top:clamp(36px,4vw,60px);padding-top:22px;display:flex;flex-wrap:wrap;gap:4px 24px;align-items:baseline;font-size:18px"><span>Objevte, co s tím souvisí</span>'+''.join(f'<a style="font:500 24px/1.6 var(--pf);color:var(--teal);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px" href="{m}#tema-{tslug(q)}">{E(q)}</a>' for q in t)+f'<a class="odk" href="{m}#dilo-{x}">Ukázat na mapě</a></nav>'
        i=h.rfind('</div><section class="odb"');assert i>0,f
        open(f,'w',encoding='utf-8').write(h[:i]+o+h[i:])
te_,di_=mt_sestav();mt_zkouska();mt_odkazy(di_)
