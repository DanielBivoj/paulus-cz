
(function(){var v=document.querySelector('.vod[data-od]');if(!v||!(Date.now()>=Date.parse(v.dataset.od)))return;
var y=v.dataset.yt,h=document.createElement('h2'),b=document.createElement('button'),i=new Image,k=document.createElement('i'),p=document.createElement('p'),a=document.createElement('a');
h.textContent='Podívejte se na video';b.type='button';b.className='pre';b.setAttribute('aria-label','Přehrát video');i.src=v.dataset.obr;i.alt='';k.className='hr';b.append(i,k);
p.className='nayt';a.className='odk';a.href='https://www.youtube.com/watch?v='+y;a.textContent='Otevřít na YouTube';p.append(a);v.append(h,b,p);v.hidden=false;
b.onclick=function(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+y+'?autoplay=1&rel=0';f.referrerPolicy='strict-origin-when-cross-origin';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=document.querySelector('h1').textContent+', video';f.className='pre';b.replaceWith(f);T.mer('video',document.querySelector('[data-srdce]').dataset.srdce)}})();
