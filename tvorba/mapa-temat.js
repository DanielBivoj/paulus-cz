(function(){var $=function(s,k){return [].slice.call((k||document).querySelectorAll(s))},g=function(i){return document.getElementById(i)},
m=document.querySelector('.mapa2'),b=$('.mt',m),c=$('.car path',m),uz=$('.uzl circle',m),bo=$('.mbo',m),p=$('.mpan section',m),ko=g('mk'),zp=g('mzp'),ce=g('mce'),mod=g('mod'),D=JSON.parse(g('mdi').textContent),A=JSON.parse(g('mad').textContent),R={},ted='',cesta=[];
Object.keys(A).forEach(function(k){R[A[k]]=k});
var klid=matchMedia('(prefers-reduced-motion:reduce)');
function znac(d){c.forEach(function(x){x.classList.toggle('na',!!d&&x.dataset.d.split(' ').indexOf(d)>-1)})}
function krok(){ce.textContent='';var l=cesta.slice(-4);ce.hidden=cesta.length<2;if(ce.hidden)return;
 var s=document.createElement('span');s.textContent='Vaše cesta';ce.appendChild(s);
 l.forEach(function(t,i){var e=document.createElement(i<l.length-1?'button':'b');e.textContent=t;if(i<l.length-1){e.type='button';e.dataset.jdi=t}ce.appendChild(e)})}
/* t je téma, kolekce k0, spojnice s0 nebo prázdno pro celou mapu */
function ukaz(t,o){o=o||{};ted=t;var kol=/^k\d+$/.test(t),spo=/^s\d+$/.test(t),s={};
 c.forEach(function(x){var q=x.dataset.t.split('|'),z=!!t&&(kol?x.dataset.k.split(' ').indexOf(t)>-1:spo?'s'+x.dataset.i===t:q.indexOf(t)>-1);x.classList.toggle('zap',z);if(z){q.forEach(function(y){s[y]=1});x.parentNode.appendChild(x)}});
 m.classList.toggle('vybr',!!t);
 b.forEach(function(x){var n=x.dataset.t;x.setAttribute('aria-pressed',n===t);x.classList.toggle('sou1',!!s[n])});
 uz.forEach(function(x){x.classList.toggle('sou1',!!s[x.dataset.t]||x.dataset.t===t)});
 bo.forEach(function(x){var z=c.filter(function(y){return y.dataset.i===x.dataset.i})[0];x.hidden=!z.classList.contains('zap')||kol;if(!x.hidden){var L=z.getTotalLength(),q=z.dataset.t.split('|'),w=z.getPointAtLength(spo?L/2:q[0]===t?L-64:64);x.style.left=(w.x+550)/11+'%';x.style.top=(w.y+490)/10.3+'%'}x.classList.toggle('on','s'+x.dataset.i===t)});
 p.forEach(function(x){x.hidden=x.dataset.p!==t});ko.value=kol?t:'';zp.hidden=!t;
 if(t&&!kol&&!spo&&cesta[cesta.length-1]!==t)cesta.push(t);if(!t)cesta=[];krok();
 var d=o.dilo&&D[o.dilo];mod.hidden=!d;if(d){mod.textContent='Přišli jste ze stránky „'+d[0]+'“.'+(innerWidth>759?' Čára, která k tomu patří, je na mapě silnější.':'')}znac(d?o.dilo:'');
 if(o.klik){if(!spo){try{var h=t?'#'+R[t]:location.pathname+location.search;history.pushState(null,'',h)}catch(e){}}
  if(t&&!kol&&!spo&&window.T&&T.mer)T.mer('mapa_tema',R[t].replace('tema-',''));
  if(innerWidth<1200){var e=t?g('mp'):m;if(t||innerWidth<760)e.scrollIntoView({behavior:klid.matches?'auto':'smooth',block:'start'})}}}
function jdi(t,z){ukaz(t,{klik:1});if(z){var n=p.filter(function(x){return !x.hidden})[0].querySelector('h2');n.tabIndex=-1;n.focus({preventScroll:true})}}
b.forEach(function(x){x.addEventListener('click',function(){jdi(x.dataset.t===ted?'':x.dataset.t)})});
ko.addEventListener('change',function(){jdi(ko.value)});
zp.addEventListener('click',function(){var t=ted;jdi('');var x=b.filter(function(y){return y.dataset.t===t})[0];if(x)x.focus({preventScroll:true})});
m.addEventListener('click',function(e){var a=e.target.closest('[data-jdi]');if(a)jdi(a.dataset.jdi,1)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&ted&&e.target!==ko)jdi('')});
$('[data-d]',g('mp')).forEach(function(l){['mouseenter','focusin'].forEach(function(u){l.addEventListener(u,function(){znac(l.dataset.d)})});['mouseleave','focusout'].forEach(function(u){l.addEventListener(u,function(){znac('')})})});
$('.mso button,.mq button',m).forEach(function(x){['mouseenter','focus'].forEach(function(u){x.addEventListener(u,function(){b.forEach(function(y){y.classList.toggle('uk',y.dataset.t===x.dataset.jdi)})})});['mouseleave','blur'].forEach(function(u){x.addEventListener(u,function(){b.forEach(function(y){y.classList.remove('uk')})})})});
function zh(){var h=decodeURIComponent(location.hash.slice(1)),i=h.indexOf('dilo-')===0&&h.slice(5);if(i&&D[i])ukaz(D[i][1],{dilo:i});else ukaz(A[h]||'')}
zh();addEventListener('popstate',zh);addEventListener('hashchange',zh)})();
