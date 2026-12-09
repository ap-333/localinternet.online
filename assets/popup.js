/* Lazy-loaded availability pop-up. Loaded by app.js only when needed. */
(function(){
const KEY='li_popup',TEL='tel:+18882316756';
const seen=()=>{try{return sessionStorage.getItem(KEY)||localStorage.getItem(KEY+'_until')>Date.now()}catch(e){return false}};
const mark=()=>{try{sessionStorage.setItem(KEY,'1');localStorage.setItem(KEY+'_until',Date.now()+6048e5)}catch(e){}};
if(seen())return;
let dlg,last,shown=false;
const ic=n=>`<svg class="ic" aria-hidden="true"><use href="#i-${n}"/></svg>`;
function build(){
 dlg=document.createElement('dialog');dlg.className='lipop';dlg.setAttribute('aria-labelledby','lipop-t');
 dlg.innerHTML=`<button class="lipop-x" aria-label="Close">${ic('close')}</button>
<div class="lipop-art" aria-hidden="true"><svg viewBox="0 0 200 200" width="200" height="200"><circle class="o1" cx="100" cy="100" r="84" fill="none" stroke="#7c5cff" stroke-opacity=".6" stroke-dasharray="3 8"/><g class="o1"><circle cx="100" cy="16" r="6" fill="#22d3ee"/></g><g class="o2"><circle cx="100" cy="100" r="60" fill="none" stroke="#22d3ee" stroke-opacity=".5"/><circle cx="40" cy="100" r="5" fill="#5dffb0"/></g><circle cx="100" cy="100" r="36" fill="#0b0d1f" stroke="url(#gg)" stroke-width="2.5"/><svg x="78" y="78" width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="url(#gg)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><use href="#i-pin"/></svg></svg></div>
<div class="lipop-body"><span class="eyebrow">Independent Support</span><h2 id="lipop-t">See what internet is <span class="grad">available at your address</span></h2>
<p>Enter your ZIP code and a specialist will confirm your options. Free, with no obligation.</p>
<form class="lipop-f" action="contact.html" method="get"><label for="lipop-zip" class="sr">ZIP code</label><input id="lipop-zip" name="zip" inputmode="numeric" pattern="[0-9]{5}" maxlength="5" required placeholder="ZIP code" autocomplete="postal-code"><button class="btn" type="submit">See my options ${ic('arrow')}</button></form>
<a class="lipop-call" href="${TEL}">${ic('phone')} Or call (888) 231-6756</a>
<p class="lipop-fine">LocalInternet.online is an independent service operated by STREAMLINX LLC. We are not an ISP and are not affiliated with any provider.</p></div>`;
 document.body.appendChild(dlg);
 dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('.lipop-x'))close()});
 dlg.addEventListener('cancel',e=>{e.preventDefault();close()});
}
function open(){
 if(shown||seen())return;if(document.querySelector('dialog[open]'))return;
 const ck=document.getElementById('cookie');if(ck&&!ck.hidden){setTimeout(open,4000);return}
 shown=true;last=document.activeElement;build();dlg.showModal();requestAnimationFrame(()=>dlg.classList.add('in'));mark();
 setTimeout(()=>dlg.querySelector('input')?.focus({preventScroll:true}),350);
}
function close(){if(!dlg)return;dlg.classList.remove('in');setTimeout(()=>{dlg.close();dlg.remove();last&&last.focus&&last.focus({preventScroll:true})},350)}
// triggers: scroll depth, time on page, desktop exit intent
const arm=()=>{removeEventListener('scroll',onS);document.removeEventListener('mouseout',onM);clearTimeout(tm)};
const onS=()=>{const d=document.documentElement;if(scrollY/(d.scrollHeight-innerHeight)>.45){arm();open()}};
const onM=e=>{if(e.clientY<=0&&!e.relatedTarget){arm();open()}};
const tm=setTimeout(()=>{arm();open()},25000);
addEventListener('scroll',onS,{passive:true});
if(matchMedia('(hover:hover)').matches)document.addEventListener('mouseout',onM);
})();
