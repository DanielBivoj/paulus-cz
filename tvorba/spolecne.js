var T=(function(){var m=[],c;try{m=JSON.parse(localStorage.getItem('srdce')||'[]')}catch(e){}
function gt(){(window.dataLayer=window.dataLayer||[]).push(arguments)}
function mer(a,i){gt('event','tvorba_'+a,{send_to:'G-Z7SW8MS2JL',content_type:'tvorba',content_id:i||''})}
function hlas(t){var e=document.getElementById('toast');e.textContent=t;e.className='on';clearTimeout(c);c=setTimeout(function(){e.className=''},3200)}
function kresli(){[].forEach.call(document.querySelectorAll('[data-srdce]'),function(b){b.setAttribute('aria-pressed',m.indexOf(b.dataset.srdce)>=0)})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-srdce]'),s=e.target.closest('[data-sdilet]'),n=e.target.closest('[data-napsat]'),z=e.target.closest('[data-zvuk]'),d=e.target.closest('.d h3 a');
 if(b){var i=b.dataset.srdce,u=m.indexOf(i)>=0;m=u?m.filter(function(x){return x!==i}):m.concat(i);try{localStorage.setItem('srdce',JSON.stringify(m))}catch(x){}mer(u?'srdce_zpet':'srdce',i);kresli();document.dispatchEvent(new Event('srdce'));hlas(u?'Odebráno.':'Uloženo. Najdete to na začátku Tvorby pod Co se mi líbí.')}
 if(s){mer('sdileni',s.dataset.i);var o={title:s.dataset.n,url:s.dataset.sdilet},k=function(){(navigator.clipboard?navigator.clipboard.writeText(o.url):Promise.reject()).then(function(){hlas('Odkaz je zkopírovaný.')},function(){prompt?hlas(o.url):0})};if(navigator.share)navigator.share(o).catch(function(x){if(x.name!=='AbortError')k()});else k()}
 if(n)mer('napsat',n.dataset.napsat);if(z)mer('poslech',z.dataset.zvuk);if(d)mer('otevreni',d.closest('.d').dataset.id);else{var a=e.target.closest('#dal a[href],#studium,.vse-t a,[data-dale],.nej a'),f=e.target.closest('[data-galerie]');if(a)mer('otevreni',a.pathname.replace(/^\/|\/$/g,'').split('/').pop()||a.hostname);if(f)mer('fotografie',f.dataset.galerie)}});
kresli();return{ma:function(i){return m.indexOf(i)>=0},kresli:kresli,mer:mer}})();
