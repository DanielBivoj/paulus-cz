(function(){var T0=Date.now();var $=function(i){return document.getElementById(i)},D='';try{D=new URLSearchParams(location.hash.slice(1)).get('k')||''}catch(e){}
if(D){$('kd').hidden=false;$('kd').firstChild.textContent='Zpráva se týká: '+D;$('polozit').scrollIntoView();$('ot').focus({preventScroll:true})}
$('kx').onclick=function(){D='';$('kd').hidden=true;$('ot').focus()};
$('ot').oninput=function(){this.style.height='auto';this.style.height=this.scrollHeight+'px'};
function hotovo(t){var p=document.createElement('p');p.className='dik';p.textContent=t;$('fo').replaceChildren(p);p.tabIndex=-1;p.focus()}
$('fo').onsubmit=function(e){e.preventDefault();var v=function(i){return $(i).value.trim()};if($('we').value)return;
var z={dilo:D,zprava:v('ot'),jmeno:v('jm'),email:v('em'),zverejnit:$('sv').checked?'ano, bez jména':'ne',past:$('we').value,sekund:Math.round((Date.now()-T0)/1000)};
if(NAHLED)return hotovo('Děkujeme, odpoví vám jeden z nás. (Tohle je náhled, zpráva se neodeslala.)');
if(!URL_ODESLANI){location.href='mailto:info@paulus.yoga?subject='+encodeURIComponent('Vaše otázky'+(D?': '+D:''))+'&body='+encodeURIComponent(z.zprava+'\n\n'+z.jmeno+'\nZveřejnit: '+z.zverejnit);return}
$('od').disabled=true;$('hot').textContent='Odesílá se.';
fetch(URL_ODESLANI,{method:'POST',body:new URLSearchParams(z),signal:window.AbortSignal&&AbortSignal.timeout?AbortSignal.timeout(25000):undefined}).then(function(r){return r.json()}).then(function(r){if(!r.ok)throw 0;hotovo('Děkujeme, odpoví vám jeden z nás.');try{(function(){(window.dataLayer=window.dataLayer||[]).push(arguments)})('event','tvorba_zprava',{send_to:'G-Z7SW8MS2JL',content_type:'tvorba',content_id:D})}catch(x){}}).catch(function(){$('od').disabled=false;$('hot').textContent='Zprávu se nepodařilo odeslat. Zkuste to prosím znovu, nebo nám napište na info@paulus.yoga.'})}})();
