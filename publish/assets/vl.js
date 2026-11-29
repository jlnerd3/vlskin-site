(()=>{
const d=document,h=d.getElementById('hdr'),mb=d.getElementById('mbook'),inner=h.classList.contains('inner');
const onS=()=>{const y=scrollY;if(!inner)h.classList.toggle('solid',y>40);if(mb&&!inner)mb.classList.toggle('show',y>innerHeight*.8)};
addEventListener('scroll',onS,{passive:true});onS();
const b=d.getElementById('burger'),dr=d.getElementById('drawer');
const setM=o=>{d.body.classList.toggle('menu-open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');dr.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''};
b.addEventListener('click',()=>setM(!d.body.classList.contains('menu-open')));
dr.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>setM(false)));
addEventListener('keydown',e=>{if(e.key==='Escape')setM(false)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
d.querySelectorAll('.rise').forEach(el=>io.observe(el));
const t=d.getElementById('rvTrack');
if(t){const s=[...t.children],bars=[...d.getElementById('rvBar').children],c=d.getElementById('rvCount');let i=0,timer;
 const go=n=>{s[i].classList.remove('on');s[i].setAttribute('aria-hidden','true');bars[i].classList.remove('on');i=(n+s.length)%s.length;s[i].classList.add('on');s[i].setAttribute('aria-hidden','false');bars[i].classList.add('on');c.textContent=String(i+1).padStart(2,'0')+' / '+String(s.length).padStart(2,'0')};
 const auto=()=>{clearInterval(timer);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)timer=setInterval(()=>go(i+1),8000)};
 d.getElementById('rvPrev').onclick=()=>{go(i-1);auto()};d.getElementById('rvNext').onclick=()=>{go(i+1);auto()};
 bars.forEach((x,k)=>x.onclick=()=>{go(k);auto()});
 let sx=null;t.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
 t.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){go(i+(dx<0?1:-1));auto()}sx=null});
 auto();}
const y=d.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
const pf=new Set();const pre=a=>{if(!a||a.origin!==location.origin||pf.has(a.pathname)||a.pathname===location.pathname)return;pf.add(a.pathname);const l=d.createElement('link');l.rel='prefetch';l.href=a.pathname;d.head.appendChild(l)};
d.addEventListener('mouseover',e=>pre(e.target.closest&&e.target.closest('a[href^="/"]')),{passive:true});
d.addEventListener('touchstart',e=>pre(e.target.closest&&e.target.closest('a[href^="/"]')),{passive:true});
})();
