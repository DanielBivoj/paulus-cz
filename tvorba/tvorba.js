(function(){
var $=function(i){return document.getElementById(i)},q=function(s,k){return [].slice.call((k||document).querySelectorAll(s))};
var zed=$('zed'),D=q('.d',zed),V=q('[data-v]',zed).filter(function(d){return d.dataset.v}).sort(function(a,b){return a.dataset.v-b.dataset.v});
var bez=function(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')};
function vel(t){return t.charAt(0).toUpperCase()+t.slice(1)}
function sirka(d,s,v){d.className=d.className.replace(/ ?\b(s\d+|vysoka|nizka|pruh)\b/g,'')+' s'+s+(v?' '+v:'');d.style.setProperty('--s',s)}
function pole(){return{co:$('co').value,tema:$('tema').value,cas:$('cas').value,h:$('hledat').value.trim(),lib:lib}}
var lib='';function moje(){var n=D.filter(function(d){return T.ma(d.dataset.id)}).length;$('moje').hidden=!n;$('moje').textContent='Co se mi líbí ('+n+')'}
$('moje').onclick=function(){zrus();lib='1';kresli(1)};
(function(){var t=JSON.parse(zed.dataset.trojice);if(!t.length)return;var k=t[Math.floor(Date.now()/6048e5)%t.length];k.forEach(function(i,n){var d=zed.querySelector('[data-id="'+i+'"]');d.dataset.v=58+n/10;d.dataset.arch=1;d.dataset.s=12/k.length;d.dataset.t='';V.push(d)});V.sort(function(a,b){return a.dataset.v-b.dataset.v})})();
function sedi(d,f){var x=d.dataset,m=+(f.co==='video'?x.mv:f.co==='poslech'?x.mp:x.minut);
 if(f.lib&&!T.ma(x.id))return 0;
 if(f.co&&f.co!==x.f&&f.co!=='rada:'+x.r&&x.p.split(' ').indexOf(f.co)<0)return 0;
 if(f.tema&&x.m.split(' ').indexOf(f.tema)<0)return 0;
 if(f.cas==='10'&&!(m&&m<=10)||f.cas==='30'&&!(m&&m<=30)||f.cas==='vic'&&!(m>30))return 0;
 return !f.h||(skore(d,f.h)>0)}
var R=null,S=JSON.parse(zed.dataset.souv),KON=JSON.parse(zed.dataset.kon);
function kmen(w){if(KON.v[w])return KON.v[w];var n=w.length,i,k;for(i=0;i<KON.k.length;i++){k=KON.k[i];if(n-k.length>=3&&w.slice(-k.length)===k){w=w.slice(0,-k.length);break}}if(i===KON.k.length&&n>3&&/[aeiouy]$/.test(w))w=w.slice(0,-1);return w.length>3&&/[cz]$/.test(w)?w.slice(0,-1)+(w.slice(-1)==='c'?'k':'h'):w}
var ZN={};function zna(k){if(!R)return 0;if(ZN[k]===undefined)ZN[k]=D.some(function(d){var r=R[d.dataset.id];return r&&(' '+r[1]+' '+r[2]+' ').indexOf(' '+k+' ')>=0});return ZN[k]}
function kmeny(t){return' '+(bez(t).match(/[a-z0-9]+/g)||[]).map(kmen).join(' ')+' '}
function slovo(d,s){var x=d.dataset,k=kmen(s),r=R&&R[x.id],v=0,q=' '+k+' ',pre=s.length>3&&!zna(k),m=function(t){return t.indexOf(q)>=0||pre&&t.indexOf(' '+s)>=0};
 if(!x.nk){x.nk=kmeny(d.querySelector('h3').textContent);x.hk=kmeny(x.h);x.b=' '+bez(x.h)}
 if(m(x.nk))v=100;else if(m(x.hk)||x.b.indexOf(' '+s)>=0&&!zna(k))v=12;if(s.length<3)return v;
 if(r)v+=m(' '+r[2]+' ')?10:m(' '+r[1]+' ')?3:0;
 x.m.split(' ').forEach(function(t){if((' '+(S[t]||'')+' ').indexOf(q)>=0)v+=1});return v}
function skore(d,h){var v=0,ok=(bez(h).match(/[a-z0-9]+/g)||[]).every(function(s){if(s.length<3&&bez(h).match(/[a-z0-9]+/g).length>1)return 1;var b=slovo(d,s);v+=b;return b});return ok?v:0}
function nacti(){if(nacti.x)return;nacti.x=1;var s=document.createElement('script');s.src='hledani.js';s.onload=function(){R=window.TVORBA_SLOVA;if($('hledat').value.trim())kresli()};document.body.appendChild(s)}
$('hledat').addEventListener('focus',nacti)
function deleni(n){var r=[],k=0;while(n>0){if(n===1){r.push(12);n=0}else if(n===2||n===4||k%2===0&&n!==3){r.push.apply(r,k%4===0?[7,5]:[5,7]);n-=2}else{r.push(4,4,4);n-=3}k++}return r}
(function(){var ar=V.filter(function(d){return d.dataset.arch}),k=V.filter(function(d){return d.matches('.d')&&d.dataset.v>=20&&d.dataset.v<59&&!d.dataset.arch}),r=[],n=12;k.forEach(function(d){if(n>=12){r.push([]);n=0}r[r.length-1].push(d);n+=+d.dataset.s});if(!r.length)return;var o=(Math.floor(Date.now()/6048e5)-2973)%r.length;if(o<0)o+=r.length;var i=0,r2=r.slice(o).concat(r.slice(0,o));if(ar.length)r2.splice(3,0,ar);r2.forEach(function(x){x.forEach(function(d){d.dataset.v=20+i++})});V.sort(function(a,b){return a.dataset.v-b.dataset.v})})();(function(){var n=12,w=0,c=0;V.forEach(function(d){if(!(d.matches('.d')&&d.dataset.v>=20&&d.dataset.v<59))return;if(n>=12){w++;n=0}n+=+d.dataset.s;c++;if(w>4)d.classList.add('mzd')})})();var rozb=0;V.filter(function(d){return d.matches('.d')&&d.dataset.v>=20&&d.dataset.v<59}).slice(6).forEach(function(d){d.classList.add('mz')});q('.vicv button',zed)[0].onclick=function(){rozb=1;kresli();T.mer('vyber','cely-vyber')};function kras(d){return d.dataset.f==='foto'?0:['rumi','gibran','kabir'].indexOf(d.dataset.id)>=0?1:2}var LIM=24,lim=LIM;function kresli(posun,dal){if(!dal)lim=LIM;var zb=0;var f=pole(),akt=f.co||f.tema||f.cas||f.h||f.lib,k;
 if(!akt){D.forEach(function(d){d.hidden=V.indexOf(d)<0});V.forEach(function(d){d.hidden=false;if(d.dataset.s)sirka(d,d.dataset.s,d.dataset.t);zed.appendChild(d)})}
 else{q('.hlz',zed).forEach(function(d){d.hidden=true});k=D.filter(function(d){var o=!!sedi(d,f);d.hidden=!o;return o}).sort(function(a,b){return f.h&&skore(b,f.h)-skore(a,f.h)||f.tema==='krasa'&&kras(a)-kras(b)||(a.dataset.d<b.dataset.d?1:-1)});if(f.h){var si=k.filter(function(d){return skore(d,f.h)>=10}).length;if(si>=6)k=k.filter(function(d){var o=skore(d,f.h)>=10;d.hidden=!o;return o})}var n0=k.length,uk=n0>lim+3?k.slice(0,lim):k;zb=n0-uk.length;k.slice(uk.length).forEach(function(d){d.hidden=true});var s=deleni(uk.length);uk.forEach(function(d,i){sirka(d,s[i],s[i]===12&&d.dataset.f==='foto'?'pruh':'');zed.appendChild(d)});
  var n=n0,o=$('tema').selectedOptions[0];$('nadpis').textContent=f.lib?'Co se mi líbí':f.tema?vel(o.textContent):f.h?'Hledání: '+f.h:f.co?vel($('co').selectedOptions[0].textContent):'Vybráno';$('pocet').textContent=n?n+(n===1?' výsledek':n<5?' výsledky':' výsledků'):'V téhle kombinaci zatím nic není.';
  var st=$('studium');st.hidden=!(f.tema&&o.dataset.u);if(!st.hidden){st.href=o.dataset.u;st.textContent=o.dataset.x}else if(f.co==='esej'){st.hidden=false;st.href='https://www.paulus.yoga/blog';st.textContent='Všechny eseje a články'}}
 var b=$('dalsi');b.hidden=!zb;b.textContent='Ukázat dalších '+zb;
 $('vysledek').hidden=!akt;zed.classList.toggle('kr',!akt&&!rozb);q('.vicv',zed)[0].hidden=!!akt;if($('svat'))$('svat').hidden=!!akt;$('dal').hidden=!!akt;
 try{var p=new URLSearchParams();Object.keys(f).forEach(function(i){if(f[i])p.set(i,f[i])});history.replaceState(null,'',akt?'#'+p:location.pathname+location.search)}catch(e){}
 if(posun)$('vysledek').scrollIntoView({block:'start'})}
(function(){var r=q('.rejstrik details'),b=$('vic');if(r.length<16)return;r.slice(12).forEach(function(x){x.hidden=true});b.hidden=false;b.textContent='Ukázat všech '+r.length;b.onclick=function(){r.forEach(function(x){x.hidden=false});b.hidden=true}})();
function sekce(i){zrus();kresli();var e=document.querySelector(i),n=0;(function k(){e.scrollIntoView({block:'start',behavior:'instant'});if(n++<6)setTimeout(k,120)})()}['co','tema','cas'].forEach(function(i){$(i).onchange=function(){if(this.value==='#knihovna'){this.value='';location.href=document.querySelector('.celak a').href;return}if(this.value.charAt(0)==='#')return sekce(this.value);kresli()}});
var c;$('hledat').oninput=function(){clearTimeout(c);c=setTimeout(kresli,140)};
function zrus(){lib='';['co','tema','cas','hledat'].forEach(function(i){$(i).value=''})}
$('dalsi').onclick=function(){lim=999;kresli(0,1)};$('zrus').onclick=function(){zrus();kresli();$('co').focus()};
/* galerie: samostatné fotky se listují mezi sebou, série (dila.json pole serie) jen uvnitř sebe */
var FT=D.filter(function(d){return d.dataset.f==='foto'}),G=[],g=0;
function snimky(d){var i=d.querySelector('img');return [[i.getAttribute('src'),i.alt]].concat(JSON.parse(d.dataset.serie||'[]').map(function(x){return ['assets/'+x[0],x[1]]})).map(function(x,k,v){return {d:d,s:x[0],a:x[1],n:v.length>1?(k+1)+(/^[34672]$/.test(v.length)?' ze ':' z ')+v.length:''}})}
function gal(k){g=(k+G.length)%G.length;var o=G[g],d=o.d;$('gi').src=o.s;$('gi').alt=o.a;[1,-1].forEach(function(j){new Image().src=G[(g+j+G.length)%G.length].s});$('gp').innerHTML='<span></span><small></small>';var px=d.querySelector('.px');$('gp').firstChild.textContent=d.querySelector('h3').textContent;var mi=d.querySelector('.mi').textContent.replace(/\. Foto Daniel Paulus$|\. \d+\u00a0fotografi.$/,'')+'. Foto Daniel Paulus';if(d.dataset.vers){$('gp').firstChild.className='gv';$('gp').firstChild.textContent=d.dataset.vers;var au=document.createElement('span');au.className='ga';au.textContent=d.dataset.podpis;$('gp').insertBefore(au,$('gp').lastChild);$('gp').lastChild.textContent=(o.n?o.n+'. ':'')+d.querySelector('h3').textContent+'. '+mi.replace(d.dataset.podpis+'. ','')}else $('gp').lastChild.textContent=(o.n?o.n+'. ':'')+(px?px.textContent+' ':'')+mi}
function otevri(id){var d=FT.filter(function(x){return x.dataset.id===id})[0];if(!d)return;G=d.dataset.serie?snimky(d):[].concat.apply([],FT.filter(function(x){return !x.dataset.serie}).map(snimky));G.some(function(o,k){if(o.d===d){gal(k);return 1}});if($('nh').open)$('nh').close();if(!$('dg').open)$('dg').showModal()}
$('gz').onclick=function(){gal(g-1)};$('gd').onclick=function(){gal(g+1)};$('gx').onclick=function(){$('dg').close()};
$('dg').onkeydown=function(e){if(e.key==='ArrowRight')gal(g+1);if(e.key==='ArrowLeft')gal(g-1)};
var sx=null;$('dg').addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});$('dg').addEventListener('touchend',function(e){var r=e.changedTouches[0].clientX-sx;if(G.length>1&&Math.abs(r)>50)gal(g+(r<0?1:-1))});
['dg','nh'].forEach(function(i){var d=$(i);d.querySelector('.kriz').onclick=function(){d.close()};d.addEventListener('click',function(e){if(e.target===d||e.target.className==='pl')d.close()})});
var posl=[];function nahoda(){var z=D.filter(function(d){return $('i-'+d.dataset.id)&&posl.indexOf(d.dataset.id)<0});if(!z.length){posl=posl.slice(-1);return nahoda()}var d=z[Math.floor(Math.random()*z.length)];posl.push(d.dataset.id);var k=d.cloneNode(true);k.hidden=false;sirka(k,6,'');$('nk').replaceChildren(k);T.kresli();$('ns').innerHTML=document.querySelector('#i-'+d.dataset.id+' .sou').outerHTML;if(!$('nh').open)$('nh').showModal();$('nh').scrollTop=0}
$('nahoda').onclick=$('nj').onclick=nahoda;$('nx').onclick=function(){$('nh').close()};
document.addEventListener('click',function(e){var b=e.target.closest('[data-tema],[data-galerie]');if(!b)return;if(b.dataset.galerie)return otevri(b.dataset.galerie);if($('nh').open)$('nh').close();zrus();$('tema').value=b.dataset.tema;kresli(1)});
document.addEventListener('srdce',function(){moje();if(lib)kresli()});moje();
(function(){if(!matchMedia('(pointer:fine)').matches)return;var P=document.createElement('div'),S=null;P.className='nab';P.setAttribute('role','listbox');P.hidden=true;document.body.appendChild(P);
function zavri(z){if(!S)return;var s=S;S=null;P.hidden=true;if(z)s.focus({preventScroll:true})}
function vyber(s,v){s.value=v;zavri(1);s.dispatchEvent(new Event('change'))}
function otevri2(s){if(S===s)return zavri(1);S=s;P.setAttribute('aria-label',s.getAttribute('aria-label'));P.replaceChildren.apply(P,[].map.call(s.options,function(o){var b=document.createElement('button');b.type='button';b.setAttribute('role','option');b.setAttribute('aria-selected',o.selected);b.textContent=o.textContent;b.onclick=function(){vyber(s,o.value)};return b}));P.classList.toggle('dva',s.options.length>9);P.hidden=false;
 var r=s.getBoundingClientRect();P.style.left=Math.max(12,Math.min(r.left-14,innerWidth-P.offsetWidth-12))+scrollX+'px';P.style.top=(r.bottom+scrollY+8)+'px';(P.querySelector('[aria-selected=true]')||P.firstChild).focus({preventScroll:true})}
['co','tema','cas'].forEach(function(i){var s=$(i);s.addEventListener('mousedown',function(e){e.preventDefault();otevri2(s)});s.addEventListener('keydown',function(e){if(['Enter',' ','ArrowDown','ArrowUp'].indexOf(e.key)>=0){e.preventDefault();otevri2(s)}})});
P.onkeydown=function(e){var a=document.activeElement,k=e.key;if(k==='Escape'||k==='Tab'){e.preventDefault();return zavri(1)}var n=k==='ArrowDown'?a.nextSibling:k==='ArrowUp'?a.previousSibling:k==='Home'?P.firstChild:k==='End'?P.lastChild:0;if(n!==0){e.preventDefault();if(n)n.focus()}};
document.addEventListener('mousedown',function(e){if(S&&!P.contains(e.target)&&e.target!==S)zavri()});addEventListener('resize',function(){zavri()})})();
function zadresy(){var kh=location.hash;if(/^#(knihovna|vse|kolekce(-[\w-]+)?)$/.test(kh)&&document.querySelector(kh)){sekce(kh);if(kh.indexOf('-')>0)history.replaceState(null,'',kh);return}var ff='';if(/[#&]h=/.test(location.hash))nacti();try{ff=new URLSearchParams(location.hash.slice(1)).get('foto')||''}catch(e){}zrus();try{new URLSearchParams(location.hash.slice(1)).forEach(function(v,i){var e=$(i==='h'?'hledat':i);if(e&&'value'in e)e.value=v})}catch(e){}kresli();if(ff)otevri(ff)}
window.addEventListener('hashchange',zadresy);zadresy();
})();

;(function(){var h,$=function(i){return document.getElementById(i)};['co','tema','cas'].forEach(function(i){$(i).addEventListener('change',function(){if(this.value)T.mer('vyber',i+':'+this.value)})});
$('hledat').addEventListener('input',function(){clearTimeout(h);h=setTimeout(function(){if($('hledat').value.trim().length>2)T.mer('hledani',/^\d/.test($('pocet').textContent)?'nalezeno':'nenalezeno')},1800)});
$('nahoda').addEventListener('click',function(){T.mer('nahoda')})})();
