(function(){
const ph=document.getElementById('owPhone'),cap=document.getElementById('owCap');if(!ph)return;
const imgs=[...ph.querySelectorAll('img')],caps=cap?[...cap.children]:[];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let i=0,timer=null,vis=false;
function show(k){imgs.forEach((im,j)=>im.classList.toggle('on',j===k));caps.forEach((c,j)=>c.classList.toggle('on',j===k))}
function next(){i=(i+1)%imgs.length;show(i)}
function run(){if(timer||RM)return;imgs.forEach(im=>{im.loading='eager'});timer=setInterval(next,3200)}
function stop(){clearInterval(timer);timer=null}
function check(){if(vis&&document.body.dataset.view==='wee'&&!document.hidden)run();else stop()}
if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting;check()}),{threshold:.2}).observe(ph);else{vis=true;check()}
addEventListener('viewchange',()=>requestAnimationFrame(check));
document.addEventListener('visibilitychange',check);
if(!RM&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.remove('pre');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('.v-wee .ow-split,.v-wee .ow-tabs4,.v-wee .intg,.v-wee .wo-plans,.v-wee .caps').forEach(t=>{if(t.getBoundingClientRect().top>innerHeight){t.classList.add('up','pre');io.observe(t)}});
}
})();
