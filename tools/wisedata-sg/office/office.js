(function(){
const $=id=>document.getElementById(id);
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- HERO: an example run, then an approval ---------- */
(function(){
  const run=$('woRun');if(!run)return;
  const ask=$('woAsk'),clock=$('woClock'),score=$('woScore'),ap=$('woAp'),ok=$('woApprove');
  const steps=[...run.querySelectorAll('.wo-steps li')];
  const TASK='Summarise the Tan matter bundle and draft the client update.';
  let gen=0,vis=false,t0=0,ticking=false,running=false;
  const wait=(ms,g)=>new Promise((res,rej)=>setTimeout(()=>g===gen?res():rej(),ms));
  function tick(){if(!ticking)return;const s=Math.floor((performance.now()-t0)/1000);clock.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');setTimeout(tick,250)}
  function reset(){run.classList.remove('typed','ready');ask.textContent='';score.textContent='';steps.forEach(l=>l.className='');ap.classList.remove('on');ok.classList.remove('hit');clock.textContent='0:00';ticking=false}
  function final(){run.classList.add('typed','ready');ask.textContent=TASK;steps.forEach(l=>l.className='done');score.textContent='91/100';clock.textContent='0:14';ap.classList.add('on')}
  async function play(){
    const g=++gen;running=true;reset();
    try{
      await wait(500,g);
      for(let i=1;i<=TASK.length;i++){ask.textContent=TASK.slice(0,i);await wait(26,g)}
      run.classList.add('typed');await wait(400,g);
      t0=performance.now();ticking=true;tick();
      const plan=[[0,1],[2],[3],[4]];
      for(const grp of plan){
        grp.forEach(i=>steps[i].className='work');
        await wait(grp.length>1?1700:1400,g);
        grp.forEach(i=>steps[i].className='done');
        if(grp.includes(3))score.textContent='91/100';
        await wait(250,g);
      }
      ticking=false;run.classList.add('ready');
      await wait(900,g);ap.classList.add('on');
      await wait(2600,g);ok.classList.add('hit');
      await wait(5200,g);
      running=false;
      if(vis&&document.body.dataset.view==='office')play();
    }catch(_){}
  }
  function stop(){gen++;running=false;ticking=false}
  function check(){if(vis&&document.body.dataset.view==='office'){if(!running)play()}else if(running)stop()}
  if(RM){final();return}
  if('IntersectionObserver' in window){
    new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting;check()}),{threshold:.2}).observe(run);
  }else{vis=true;check()}
  addEventListener('viewchange',()=>requestAnimationFrame(check));
})();

/* ---------- ROLES: tabs ---------- */
(function(){
  const tabs=[...document.querySelectorAll('#roles [role="tab"]')];if(!tabs.length)return;
  function sel(t,focus){tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on});if(focus)t.focus()}
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{
    let j=null;if(e.key==='ArrowRight')j=(i+1)%tabs.length;else if(e.key==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=tabs.length-1;
    if(j!==null){e.preventDefault();sel(tabs[j],true)}})});
})();

/* ---------- REVEAL ---------- */
if(!RM&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.remove('pre');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('.v-office .caps,.wo-apps,.wo-wise,.wo-for,.wo-zones,.wo-plans,.wo-ent,.path,#form').forEach(t=>{if(t.getBoundingClientRect().top>innerHeight){t.classList.add('up','pre');io.observe(t)}});
}

/* ---------- FORM (preview fallback; live delivery is handled by the Web3Forms script) ---------- */
const copy=$('copy');
if(copy)copy.addEventListener('click',async e=>{try{await navigator.clipboard.writeText('be@wisedata.sg');e.target.textContent='Copied'}catch(_){const r=document.createRange();r.selectNodeContents($('mail'));const s=getSelection();s.removeAllRanges();s.addRange(r)}});
const form=$('form');
if(form)form.addEventListener('submit',e=>{e.preventDefault();const f=e.target;
  if(!f.name.value.trim()){f.name.focus();return}
  if(!/^\S+@\S+\.\S+$/.test(f.email.value.trim())){f.email.focus();return}
  $('fnote').outerHTML='<div class="sent" id="fnote">We could not send this just now. Please write to be@wisedata.sg.</div>'});
})();
