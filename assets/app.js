(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const mb=$('.menu');mb&&mb.addEventListener('click',()=>{const n=$('nav');n.classList.toggle('open');mb.setAttribute('aria-expanded',n.classList.contains('open'))});
const h=$('header.site');let tick=false;const sc=()=>{h&&h.classList.toggle('sc',scrollY>20);tick=false};sc();addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(sc)}},{passive:true});
// reveal on scroll
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.1,rootMargin:'0px 0px -5% 0px'});
$$('.rv,.steps').forEach(el=>io.observe(el));
// pause heavy animations when off-screen
const pio=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('off',!e.isIntersecting)),{rootMargin:'120px'});
$$('.net,.marq,.band,.radar,.art,.orb,.bb').forEach(el=>pio.observe(el));
// count up
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,end=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,pre=el.dataset.pre||'',suf=el.dataset.suf||'';
if(calm){el.textContent=pre+end.toFixed(dec)+suf;return}
const t0=performance.now(),d=1500;(function f(t){const p=Math.min((t-t0)/d,1),v=end*(1-Math.pow(1-p,4));el.textContent=pre+v.toFixed(dec)+suf;if(p<1)requestAnimationFrame(f)})(t0)}),{threshold:.5});
$$('[data-count]').forEach(el=>cio.observe(el));
// pointer glow on cards (rAF throttled, delegated)
let gp=null,gx=0,gy=0,gt=null;document.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('.card,.bb');if(!c)return;gt=c;gx=e.clientX;gy=e.clientY;if(!gp)gp=requestAnimationFrame(()=>{gp=null;const r=gt.getBoundingClientRect();gt.style.setProperty('--mx',(gx-r.left)+'px');gt.style.setProperty('--my',(gy-r.top)+'px')})},{passive:true});
// hero parallax
const net=$('.net');if(net&&!calm&&matchMedia('(hover:hover)').matches){let q=null,px=0,py=0;addEventListener('pointermove',e=>{px=(e.clientX/innerWidth-.5)*2;py=(e.clientY/innerHeight-.5)*2;if(!q)q=requestAnimationFrame(()=>{q=null;net.style.transform=`perspective(900px) rotateY(${px*6}deg) rotateX(${-py*5}deg)`})},{passive:true})}
// instant-style prefetch on hover / touch
const pf=new Set(),pre=a=>{if(!a||!a.href||a.origin!==location.origin||a.pathname===location.pathname||pf.has(a.href))return;pf.add(a.href);const l=document.createElement('link');l.rel='prefetch';l.href=a.href;document.head.appendChild(l)};
document.addEventListener('pointerover',e=>pre(e.target.closest&&e.target.closest('a[href]')),{passive:true});document.addEventListener('touchstart',e=>pre(e.target.closest&&e.target.closest('a[href]')),{passive:true});
// form -> mailto
const f=$('#avail');f&&f.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(f);
const body=`Name: ${d.get('name')}\nPhone: ${d.get('phone')}\nAddress: ${d.get('addr')} ${d.get('unit')||''}\nZIP: ${d.get('zip')}\nType: ${d.get('type')}\nConsent to be contacted about this request: yes`;
location.href='mailto:info@localinternet.online?subject='+encodeURIComponent('Availability request')+'&body='+encodeURIComponent(body);$('.ok',f).style.display='block'});
const z=new URLSearchParams(location.search).get('zip');if(z&&$('#zip'))$('#zip').value=z.replace(/\D/g,'').slice(0,5);
// cookie
try{const c=$('#cookie');if(c){if(!localStorage.getItem('li_cookie'))setTimeout(()=>c.hidden=false,1200);c.addEventListener('click',e=>{const v=e.target.dataset.c;if(v){localStorage.setItem('li_cookie',v);c.hidden=true;if(v==='y'&&window.gtag)gtag('consent','update',{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'})}})}}catch(e){}
// lazy-load the availability pop-up (css + js) only on marketing pages, when the browser is idle
if(!/contact|privacy|terms|disclosure|cookie|telephone|accessibility|404|logo/.test(location.pathname)){
 const load=()=>{const l=document.createElement('link');l.rel='stylesheet';l.href='assets/popup.css';document.head.appendChild(l);const s=document.createElement('script');s.src='assets/popup.js';document.body.appendChild(s)};
 addEventListener('load',()=>('requestIdleCallback' in window)?requestIdleCallback(load,{timeout:6000}):setTimeout(load,4000));
}
})();
