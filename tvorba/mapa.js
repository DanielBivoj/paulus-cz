(function(){var m=document.querySelector('.mpl'),b=[].slice.call(m.querySelectorAll('button')),c=[].slice.call(m.querySelectorAll('path')),p=[].slice.call(document.querySelectorAll('#mp>section')),l=[].slice.call(document.querySelectorAll('.mlg button')),ted='';
function ukaz(t,posun){if(t===ted)t='';ted=t;var kol=/^k\d$/.test(t),s={};
 c.forEach(function(x){var q=x.dataset.t.split('|'),z=kol?x.dataset.k.split(' ').indexOf(t)>-1:q.indexOf(t)>-1;x.classList.toggle('zap',!!t&&z);if(t&&z)q.forEach(function(y){s[y]=1})});
 m.classList.toggle('vyb',!!t);
 b.forEach(function(x){var n=x.dataset.t;x.setAttribute('aria-pressed',n===t);x.classList.toggle('sou1',!!s[n])});
 l.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.k===t)});
 p.forEach(function(x){x.hidden=x.dataset.p!==t;if(!x.hidden)try{history.replaceState(null,'',t?'#'+x.id:location.pathname)}catch(e){}});
 if(posun&&innerWidth<1000)document.getElementById('mp').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'nearest'})}
b.forEach(function(x){x.addEventListener('click',function(){ukaz(x.dataset.t,1)})});
l.forEach(function(x){x.addEventListener('click',function(){ukaz(x.dataset.k,1)})});
document.addEventListener('click',function(e){var a=e.target.closest('[data-jdi]');if(a)ukaz(a.dataset.jdi,1)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&ted)ukaz(ted)});
p.forEach(function(s){s.querySelectorAll('li').forEach(function(li){['mouseenter','focusin'].forEach(function(u){li.addEventListener(u,function(){c.forEach(function(x){x.classList.toggle('na',x.dataset.d===li.dataset.d)})})});['mouseleave','focusout'].forEach(function(u){li.addEventListener(u,function(){c.forEach(function(x){x.classList.remove('na')})})})})});
function zh(){var h=location.hash.slice(1),z=h&&p.filter(function(x){return x.id===h})[0];if(z&&z.dataset.p!==ted)ukaz(z.dataset.p)}zh();addEventListener('hashchange',zh)})();
