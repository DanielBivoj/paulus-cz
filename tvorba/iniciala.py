"""Malovaná iniciála T a nápis pro hlavní nadpis. Vlastní kresba, vše SVG."""
import math,random,pathlib
ZLATA=[['#F6D58A','#EFC46B','#F9E2A6'],['#DE9E45','#D18A38','#E5AF5B'],['#A8452B','#8E3420','#BC5B36'],['#1F6A72','#2A7F83','#185A63'],['#12414F','#174C5B','#0F3543'],['#0C2B38','#103443','#0A2430']]
NOC=[['#FBE9B7','#F6D58A','#EFC46B'],['#7FB3A6','#6AA398','#93C2B2'],['#2A7F83','#1F6A72','#358F90'],['#C7663B','#B8532E','#D37C4B'],['#8E3420','#7A2B1B','#9C3F27'],['#4A1A14','#571F17','#3E1511']]
LES=[['#F9E2A6','#F6D58A','#EFC46B'],['#C9B25A','#B9A24B','#D6C06C'],['#7E9A4B','#6E8A40','#8FAB5A'],['#4B7146','#3F6440','#587F50'],['#24505A','#1D4550','#2B5B64'],['#103443','#0C2B38','#143C4B']]
def mozaika(seme,C,PAL,krok=12.5):
    r=random.Random(seme);k=[];R=[0,17]
    while R[-1]<235: R.append(R[-1]+14)
    for i in range(len(R)-1):
        a,b=R[i],R[i+1];n=max(7,int(2*math.pi*(a+b)/2/krok));o=r.random()*6.28;z0=([0,0,1,2,2,3,3,4,4,5,5]+[5]*9)[i]
        for j in range(n):
            t0=o+2*math.pi*j/n+.013*r.uniform(-1,1);t1=o+2*math.pi*(j+1)/n;g=1.1/max(b,8);p=[]
            for rad,t in((a+1.1,t0+g),(b-.9,t0+g),(b-.9,t1-g),(a+1.1,t1-g)):
                rad+=r.uniform(-1.1,1.1);p.append(f'{C[0]+rad*math.cos(t):.0f} {C[1]+rad*math.sin(t):.0f}')
            z=z0
            if r.random()<.1: z=max(0,min(5,z+r.choice((-1,1))))
            mx=C[0]+(a+b)/2*math.cos((t0+t1)/2);my=C[1]+(a+b)/2*math.sin((t0+t1)/2);c=r.choice(PAL[z])
            if -4<mx<244 and -4<my<230: k.append(f'<path fill="{c}" d="M{"L".join(p)}Z"/>')
    return ''.join(k)
def list_(x,y,u,s,c): return f'<path transform="translate({x} {y}) rotate({u}) scale({s})" fill="{c}" stroke="#071C26" stroke-width="1.300" d="M0 0C5-9 17-11 27-4 20 5 8 7 0 0Z"/><path transform="translate({x} {y}) rotate({u}) scale({s})" d="M1-.3C9-3 17-4 24-3.700" fill="none" stroke="#0C2B38" stroke-width=".9" opacity=".55"/>'
def bobule(x,y,q=1): return f'<circle cx="{x}" cy="{y}" r="{4.6*q}" fill="#B8432A" stroke="#071C26" stroke-width="1.400"/><circle cx="{x-1.4*q}" cy="{y-1.5*q}" r="{1.2*q}" fill="#F4C9A0"/>'
def uponek(d,w=1): return f'<path d="{d}" fill="none" stroke="#071C26" stroke-width="{8.5*w}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#EBCB8B" stroke-width="{4.2*w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ram_(n,mz,obsah,tr='ini',vb='0 0 240 244'):
    return f'<svg class="{tr}" viewBox="{vb}" aria-hidden="true"><defs><clipPath id="ic{n}"><path d="M17 15Q120 11 224 16Q227 110 223 213Q120 217 16 213Q13 112 17 15Z"/></clipPath><filter id="ma{n}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="3.200"/></filter></defs><g filter="url(#ma{n})"><path fill="#C08A3E" d="M8 7Q120 2 232 8Q236 112 231 221Q120 225 8 221Q4 110 8 7Z"/><path fill="none" stroke="#F0CF86" stroke-width="1.6" d="M12 11Q120 6.500 228 12Q231.500 112 227 217Q120 221 12 217Q8.500 110 12 11Z"/><g clip-path="url(#ic{n})"><path fill="#071C26" d="M0 0h240v240H0z"/>{mz}</g>{obsah}</g></svg>'
Z,S='#5E8A4E','#86A862'
def svg():
    T="M120 62C98 54 72 55 45 47C40 58 38 71 41 88C47 82 50 76 57 73C72 68 91 71 103 77C109 98 108 132 105 158C103 174 95 183 80 192C94 191 104 192 112 197C117 200 123 200 128 197C136 192 147 191 161 193C146 183 137 174 135 158C132 132 131 98 137 77C149 71 168 68 183 73C190 76 193 82 199 88C202 71 200 58 195 47C168 55 142 54 120 62Z"
    K="M112 194C104 206 90 203 82 214C77 222 84 229 90 224M120 198C119 212 109 218 112 231C114 240 124 239 124 231M129 195C138 207 152 202 160 212C166 220 159 228 153 223M97 189C84 196 70 193 58 203M144 190C158 196 170 192 184 201"
    z="M113 82C117 108 114 142 112 176M127 84C124 112 126 146 129 174M120 74C121 100 119 130 120 184M62 62C78 61 96 65 110 72M178 62C162 61 144 65 130 72"
    o=uponek(K)+f'<path d="{T}" fill="#FBF3DF" stroke="#071C26" stroke-width="4" stroke-linejoin="round"/><path d="{z}" fill="none" stroke="#C99A55" stroke-width="1.500" stroke-linecap="round" opacity=".85"/>'
    for a in((46,50,-150,.95,Z),(42,70,165,.8,S),(194,50,-32,.95,Z),(198,70,12,.8,S),(78,55,-105,.85,S),(160,55,-72,.85,S),(100,57,-120,.6,Z),(140,57,-60,.6,Z)): o+=list_(*a)
    for x,y in((60,41),(180,41),(120,50),(35,96),(205,96)): o+=bobule(x,y)
    return ram_('t',mozaika(7,(120,98),ZLATA),o)
def svg_v():
    """V jako nádoba, ze které vyrůstá otazník."""
    V="M34 74C48 70 70 70 88 74C82 79 80 84 83 93C92 120 105 146 121 172C134 148 147 120 155 94C158 84 156 79 149 74C166 70 190 70 206 74C194 80 188 87 183 98C168 134 150 168 128 206C124 212 117 212 113 206C92 170 72 134 56 97C51 86 46 79 34 74Z"
    z="M62 84C78 120 97 156 116 190M72 84C87 118 104 148 119 178M176 86C162 120 144 154 126 188"
    q="M120 150C118 132 121 120 130 108C140 95 148 84 146 66C143 46 118 38 102 50C92 58 91 72 101 77C108 80 115 74 112 67"
    o=uponek(q,1.15)+f'<path d="{V}" fill="#FBF3DF" stroke="#071C26" stroke-width="4" stroke-linejoin="round"/><path d="{z}" fill="none" stroke="#C99A55" stroke-width="1.500" stroke-linecap="round" opacity=".85"/>'
    for a in((146,60,-28,.95,S),(137,98,20,.8,Z),(121,128,-160,.75,S),(121,44,-80,.75,Z),(98,56,-165,.8,Z)): o+=list_(*a)
    for x,y in((40,58),(200,58),(173,48),(66,48)): o+=bobule(x,y)
    return ram_('v',mozaika(11,(120,104),NOC),o+uponek("M116 208C108 218 96 214 90 224M124 208C132 219 146 214 152 225M120 210C121 220 117 226 121 236",.9))
def pismeno(c,seme):
    """Menší iniciála na začátek textu, písmeno je z písma stránky."""
    r=random.Random(seme);P=(ZLATA,NOC,LES)[seme%3];hac=c in 'ČŘŠŽÁÉÍÓÚŮĎŤŇ'
    o=f'<text x="120" y="{186 if hac else 178}" text-anchor="middle" font-family="Playfair Display,serif" font-weight="500" font-size="{168 if hac else 190}" fill="#FBF3DF" stroke="#071C26" stroke-width="8" paint-order="stroke" stroke-linejoin="round">{c}</text>'
    for x,y,u in((30,34,40),(210,34,140),(30,198,-40),(210,198,-140)): o+=list_(x,y,u+r.randint(-14,14),1.150,r.choice((Z,S)))+bobule(x,y,1.1)
    return ram_('p',mozaika(seme,(120,112),P,17),o,'inp','0 0 240 226')
NB=' \u00a0'
def odstavec(t,seme):
    c=t[0].upper();p=pathlib.Path(__file__).parent/'inicialy'/f'{c}.svg';obr=p.read_text(encoding='utf-8').replace('<svg ','<svg class="inp" ',1) if p.exists() else pismeno(c,seme)
    return f'<p class="sini"><span class="vh">{t}</span><span aria-hidden="true">{obr}{t[1:].lstrip(NB)}</span></p>'
def nadpis(): return '<h1 class="nap" aria-label="Tvorba">'+svg()+'<span aria-hidden="true">vorba</span></h1>'
def nadpis_knihovna(): return '<h1 class="nap" aria-label="Knihovna">'+(pathlib.Path(__file__).parent/'inicialy/K.svg').read_text(encoding='utf-8').replace('<svg ','<svg class="ini" ',1)+'<span aria-hidden="true">nihovna</span></h1>'
def nadpis_otazky(): return '<h1 class="nap naq" aria-label="Vaše otázky">'+svg_v()+'<span aria-hidden="true">aše <b>otázky</b></span></h1>'
CSS='''.nap{display:flex;align-items:flex-end;margin:0 0 26px;line-height:1}.nap .ini{width:clamp(118px,14.500vw,188px);height:auto;flex:none;margin-left:-5px}.nap span{font-size:clamp(58px,8vw,108px);line-height:1;letter-spacing:.035em;padding:0 0 .12em .14em}.nap b{font-weight:inherit}@media(max-width:767px){.naq span{font-size:46px;line-height:1.02;padding-bottom:.1em}.naq b{display:block}}.zpet{display:inline-block;font-weight:600;font-size:16px;margin:0 0 22px;color:var(--teal)}.zpet:hover{text-decoration:underline;text-underline-offset:5px}.sini{display:flow-root}.inp{float:left;width:118px;height:auto;margin:6px 18px 4px -3px}@media(max-width:767px){.inp{width:96px;margin-right:14px}}'''
