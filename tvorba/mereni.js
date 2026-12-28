/* Otevření díla: jedno místo pro Tvorbu, stránky děl, Knihovnu i Vaše otázky. Odkaz na dílo má data-dale s jeho id (sestav.py). Souhlas s cookies řídí GTM (Consent Mode), bez něj se otevření v přehledech GA4 nezapočítá. */
(function(){function otevreni(e){if(e.type==='auxclick'&&e.button!==1)return;var a=e.target.closest('a[href]');if(!a)return;
 var i=a.dataset.dale;if(!i){if(!a.closest('#dal,#studium,.vse-t'))return;i=a.pathname.replace(/^\/|\/$/g,'').split('/').pop()||a.hostname}
 (function(){(window.dataLayer=window.dataLayer||[]).push(arguments)})('event','tvorba_otevreni',{send_to:'G-Z7SW8MS2JL',content_type:'tvorba',content_id:i})}
document.addEventListener('click',otevreni);document.addEventListener('auxclick',otevreni)})();
