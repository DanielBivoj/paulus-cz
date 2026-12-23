"""Rejstřík pro hledání v Tvorbě. Bere plné texty ze složky TEXTY (<id>.txt) a slova z katalogu.
   python3 hledani.py /cesta/k/textum  ->  hledani.json (stem -> díla) a kmen() pro sestav.py"""
import re,json,sys,unicodedata,collections,pathlib
KON='''ovymi ovych ovym ovou oveho ovemu atech atum ejsich ejsim ejsi etem eti ete ich imi emi ami ych ymi eho emu imu iho ovi ech ach ata aty em im ym um am es os us ou ej in uv'''.split()
VYJ={'buh':'boh','boze':'boh','bozi':'boh','sen':'sen','snu':'sen','sny':'sen','snech':'sen','snum':'sen','snem':'sen','lide':'lid','clovek':'lid','cloveka':'lid','cloveku':'lid','deti':'dit','dite':'dit','ditete':'dit','detmi':'dit','detem':'dit','prace':'prac','praci':'prac','smrt':'smrt','zen':'zen'}
def bez(t): return re.sub('[\u0300-\u036f]','',unicodedata.normalize('NFD',t.lower()))
def kmen(w):
    if w in VYJ: return VYJ[w]
    n=len(w)
    for k in KON:
        if n-len(k)>=3 and w.endswith(k): w=w[:-len(k)]; break
    else:
        if n>3 and w[-1] in 'aeiouy': w=w[:-1]
    return w[:-1]+{'c':'k','z':'h'}[w[-1]] if len(w)>3 and w[-1] in 'cz' else w
STOP=set(map(kmen,bez('''jsem jsi jsou jsme jste byl byla bylo byli byt bude budou bych bychom kdyz kdyby protoze proto tento tato toto teto tomto tohoto tomu tim ten ta to ty tyto techto temto jeho jeji jejich jako jak jen jenom ktery ktera ktere kterou kterych kterym kterymi kteri nebo ale ani aby az asi sice pak potom take taky tak take vsak vsechno vsechny vsech vse pro pri pod nad pred mezi bez kde kdo co coz cim nas nase nasi nasich vas vase vasi svuj sve svou sveho svych svym svoje muze muzeme muzete mohou mohl musi musime musite neni nejsou nema maji mame mate mit mam jeste uz tedy proc kazdy kazda kazde jeden jedna jedno jednou dva dve tri prvni druhy druha druhe jiny jina jine stejne velmi vice mene take treba pouze prave vlastne dalsi celou cely cela cele ktereho sam sama same samo sami jednoho nejen toho tuto techto tady tam zde kdy kdykoli nikdy vzdy casto nekdy nekdo neco nektere nekteri nic nikdo https www href podia image embed paragraph html class style structuredcontent truncated incomplete response podle pokud jestli misto behem kolem skrze pres proti vuci od do na za ze se si by je me mu ho mi ji nich nim nimi nej the and that with from this are for''').split()))
def slova(t): return [k for w in re.findall(r'[a-z]{3,}',bez(t)) if (k:=kmen(w)) not in STOP and len(k)>2]
def cisti(t):
    t=re.sub(r'(?is)<(script|style|svg|noscript|form)\b.*?</\1>',' ',t); t=re.sub(r'(?is)<(header|footer|nav)\b.*?</\1>',' ',t)
    t=re.sub(r'(?s)<!--.*?-->|<[^>]*>',' ',t); t=re.sub(r'https?://\S+|podia://\S+',' ',t)
    import html; return html.unescape(t)
if __name__=='__main__':
    V=pathlib.Path(sys.argv[1])/'nezverejnena-slova.json'; V=json.loads(V.read_text()) if V.exists() else {}
    K=json.load(open('dila.json')); D={}
    for d in K['dila']:
        p=pathlib.Path(sys.argv[1])/f"{d['id']}.txt"
        t=(cisti(p.read_text()) if p.exists() else ''); c=collections.Counter(slova(t))
        r={k:(2 if n>=3 or len(t)<5000 and n>=2 else 1) for k,n in c.items()}
        for k in slova(d.get('slova','')+' '+' '.join(d.get('text',[]))): r[k]=2
        for k in V.get(d['id'],[]): r.pop(k,None)  # slova z pracovních podkladů, která na zveřejněné stránce nejsou
        D[d['id']]=r; print(d['id'],len(t),len(r))
    json.dump({i:{'1':' '.join(sorted(k for k in r if r[k]==1)),'2':' '.join(sorted(k for k in r if r[k]==2))} for i,r in D.items()},open('hledani.json','w'),ensure_ascii=False,indent=0)
