/* ===== OnWise page (v2: agentic messenger) ===== */
(function(){
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=id=>document.getElementById(id);
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const NS='http://www.w3.org/2000/svg';
const B64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
const cipher=n=>{let s='';for(let i=0;i<n;i++)s+=B64[Math.random()*64|0];return s};
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function onVis(el,fn,th){if(!el)return;let v=false;new IntersectionObserver(es=>es.forEach(e=>{const w=v;v=e.isIntersecting;if(v!==w)fn(v)}),{threshold:th||.25}).observe(el)}

/* chat helpers */
function msg(m){
  if(m.act){const d=document.createElement('div');d.className='we-act'+(m.done?' done':'');d.innerHTML=`<span class="we-t">${esc(m.act)}</span><b>${esc(m.btn)}</b>`;return d}
  const d=document.createElement('div');d.className='we-m'+(m.me?' me':'')+(m.ag?' ag':'')+(m.o?' ox':'');
  const av=m.ag?`<span class="we-av a${m.o?' o':''}"><b class="wl"></b></span>`:`<span class="we-av">${m.i||m.n[0]}</span>`;
  d.innerHTML=`${av}<div class="we-b"><span class="we-n">${esc(m.n)}${m.ag?'<span class="wtg">AGENT</span>':''}<em>${m.t||''}</em></span><span class="we-t">${esc(m.x)}</span></div>`;
  return d;
}
function typing(box,ag,o){const d=document.createElement('div');d.className='we-m'+(ag?' ag':'')+(o?' ox':'');d.innerHTML=`<span class="we-av a${o?' o':''}">·</span><div class="we-b we-typing"><i></i><i></i><i></i></div>`;box.appendChild(d);trim(box);return d}
function trim(box,max){max=max||8;while(box.children.length>max)box.firstElementChild.remove();
  const cs=getComputedStyle(box),pad=parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom),gap=parseFloat(cs.rowGap)||0;
  const need=()=>[...box.children].reduce((a,c)=>a+c.offsetHeight,0)+gap*(box.children.length-1)+pad;
  while(box.children.length>1&&need()>box.clientHeight)box.firstElementChild.remove()}
async function play(box,list,gen,getGen,pace){pace=pace||1;
  for(const m of list){if(getGen()!==gen)return false;
    if(m.ag&&!RM){const ty=typing(box,1,m.o);await sleep(750*pace);ty.remove();if(getGen()!==gen)return false}
    box.appendChild(msg(m));trim(box);if(!RM)await sleep(950*pace)}
  return true}

/* ===== v3 shared: waves, people, typing ===== */
const PERSON='<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><ellipse cx="50" cy="42" rx="16.5" ry="19.5" fill="rgba(214,224,255,.80)"/><path d="M12 100c2.5-21 18-33 38-33s35.5 12 38 33z" fill="rgba(214,224,255,.58)"/><path d="M33 36c3-12 31-12 34 0" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="2"/></svg>';
document.querySelectorAll('#wee .vt-p').forEach(p=>p.innerHTML=PERSON);
function wave(cv,getLv){ // returns {start,stop}
  const ctx=cv.getContext('2d');let raf=0,t=0;
  function fr(){const w=cv.width,h=cv.height,lv=getLv();ctx.clearRect(0,0,w,h);t+=.06;
    [[.95,'rgba(157,180,255,.95)',1],[.6,'rgba(44,85,240,.8)',1.7],[.35,'rgba(123,151,255,.45)',2.6]].forEach(([a,c,f])=>{ctx.beginPath();ctx.strokeStyle=c;ctx.lineWidth=2.2;
      for(let x=0;x<=w;x+=4){const k=x/w,env=Math.sin(Math.PI*k);const y=h/2+Math.sin(k*Math.PI*2*f*2+t*f*1.6)*env*(h*.42)*a*lv*(.75+.25*Math.sin(t*3+f));x?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()});
    raf=requestAnimationFrame(fr)}
  return{start(){if(raf)return;fr();if(RM){cancelAnimationFrame(raf);raf=0}},stop(){cancelAnimationFrame(raf);raf=0}}
}
async function typeTo(el,text,g,getGen,ms){el.innerHTML='';const w=text.split(' ');
  if(RM){el.textContent=text;return}
  for(let i=0;i<w.length;i++){if(getGen()!==g)return;el.innerHTML=esc(w.slice(0,i+1).join(' '))+'<span class="cur"></span>';await sleep(ms||95)}
  el.textContent=text}
function wm(m){const d=document.createElement('div');
  if(m.ok){d.className='wm-ok';d.innerHTML=`<i>✓</i><span>${esc(m.ok)}</span>`;return d}
  d.className='wm'+(m.me?' me':'')+(m.ag?' ag':'')+(m.o?' ox':'');
  d.innerHTML=`<span class="av">${m.ag?'<b class="wl"></b>':esc(m.i||m.n[0])}</span><div class="bb"><em>${esc(m.n)}</em>${esc(m.x)}</div>`;return d}
function wmTyping(ag,o){const d=document.createElement('div');d.className='wm'+(ag?' ag':'')+(o?' ox':'');d.innerHTML='<span class="av">·</span><div class="bb wm-ty"><i></i><i></i><i></i></div>';return d}
function fitBox(box){
  const cs=getComputedStyle(box),gap=parseFloat(cs.rowGap)||0;const need=()=>[...box.children].reduce((a,c)=>a+c.offsetHeight,0)+gap*(box.children.length-1);
  while(box.children.length>1&&need()>box.clientHeight)box.firstElementChild.remove()}

/* --- Hero sky: drifting constellation --- */
const sky=$('weSky');
if(sky&&!RM){
  const ctx=sky.getContext('2d');let W,H,P=[],raf=0,on=false;
  function size(){const r=sky.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;if(!W)return;sky.width=W*d;sky.height=H*d;ctx.setTransform(d,0,0,d,0,0);
    const n=Math.round(Math.min(90,W*H/16000));P=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.18,vy:(Math.random()-.5)*.18,r:Math.random()*1.3+.4}))}
  function fr(){ctx.clearRect(0,0,W,H);
    for(const p of P){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1}
    for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j],dx=a.x-b.x,dy=a.y-b.y,d=dx*dx+dy*dy;if(d<13000){ctx.strokeStyle=`rgba(123,151,255,${.16*(1-d/13000)})`;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()}}
    for(const p of P){ctx.fillStyle='rgba(190,205,255,.65)';ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,7);ctx.fill()}
    raf=requestAnimationFrame(fr)}
  addEventListener('resize',()=>{if(on)size()});addEventListener('viewchange',()=>setTimeout(()=>{if(on)size()},50));
  onVis(sky,v=>{on=v;cancelAnimationFrame(raf);if(v){size();fr()}},.05);
}

/* --- Hero phone: chat / voice / video / agents --- */
const stage=$('weStage');
if(stage){
  const scs=[...stage.querySelectorAll('.wp-sc')],segs=[...stage.querySelectorAll('#wpSeg span')],cards=[...stage.querySelectorAll('.wc')],beams=$('weBeams'),tilt=$('weTilt'),phone=$('wePhone');
  const DEF={mi:'Partner company',yo:'Your Wise Office',mo:'Their Wise Office',tm:'Specialist team'};
  function setCards(m){cards.forEach(c=>{const k=c.dataset.c,v=m[k];c.classList.toggle('on',!!v);c.classList.toggle('spk',!!(v&&v[1]==='spk'));c.querySelector('.wc-s').textContent=v?v[0]:DEF[k]});drawBeams(Object.keys(m))}
  /* beams */
  let bpaths={},act=[],praf=0,parts=[];
  function drawBeams(a){if(a)act=a;if(getComputedStyle(beams).display==='none'||!stage.offsetWidth)return;
    const S=stage.getBoundingClientRect(),P=phone.getBoundingClientRect();let s='';
    cards.forEach((c,i)=>{const r=c.getBoundingClientRect(),x1=P.right-S.left-6,y1=P.top-S.top+P.height*(.3+i*.14),x2=r.left-S.left,y2=r.top-S.top+r.height/2,mx=(x1+x2)/2;
      s+=`<path class="wbm${act.includes(c.dataset.c)?' on':''}" data-c="${c.dataset.c}" d="M${x1.toFixed(1)},${y1.toFixed(1)} C${mx.toFixed(1)},${y1.toFixed(1)} ${mx.toFixed(1)},${y2.toFixed(1)} ${x2.toFixed(1)},${y2.toFixed(1)}"/>`});
    beams.innerHTML=s;bpaths={};beams.querySelectorAll('path').forEach(p=>bpaths[p.dataset.c]=p)}
  let lastSpawn=0;
  function partLoop(t){praf=requestAnimationFrame(partLoop);if(t-lastSpawn>420&&act.length){lastSpawn=t;const k=act[Math.random()*act.length|0],p=bpaths[k];if(p){const c=document.createElementNS(NS,'circle');c.setAttribute('r','3');c.setAttribute('class','wbp');c.style.filter='drop-shadow(0 0 6px #9DB4FF)';beams.appendChild(c);parts.push({c,p,L:p.getTotalLength(),t0:t,rev:Math.random()<.45})}}
    parts=parts.filter(o=>{const k=(t-o.t0)/900;if(k>=1||!o.p.isConnected){o.c.remove();return false}const pt=o.p.getPointAtLength((o.rev?1-k:k)*o.L);o.c.setAttribute('cx',pt.x);o.c.setAttribute('cy',pt.y);o.c.setAttribute('opacity',Math.sin(Math.PI*k));return true})}
  /* tilt */
  if(!RM&&matchMedia('(pointer:fine)').matches){stage.addEventListener('pointermove',e=>{const r=stage.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;tilt.style.setProperty('--ry',(10+x*16).toFixed(2)+'deg');tilt.style.setProperty('--rx',(2-y*12).toFixed(2)+'deg')});stage.addEventListener('pointerleave',()=>{tilt.style.removeProperty('--ry');tilt.style.removeProperty('--rx')})}
  /* scenes */
  let gen=0,vis=false;const G=()=>gen;
  const chat=$('wpChat'),oo=$('wpOo'),cap=$('wpCap'),who=$('wpWho'),route=$('wpRoute'),orb=$('wpOrb'),tm=$('wpTm'),notes=$('wpNotes'),vcap=$('wpVcap');
  let lv=.25;const vw=wave($('wpWave'),()=>lv);
  function show(i,dur){scs.forEach((s,j)=>s.classList.toggle('on',j===i));segs.forEach((s,j)=>{s.classList.toggle('on',j===i);s.classList.toggle('done',j<i);const bar=s.querySelector('i');bar.getAnimations().forEach(a=>a.cancel());if(j===i&&!RM)bar.animate([{width:'0%'},{width:'100%'}],{duration:dur,easing:'linear',fill:'forwards'})})}
  async function add(box,m,g){if(m.ag&&!RM){const t=wmTyping(1,m.o);box.appendChild(t);fitBox(box);await sleep(650);t.remove();if(g!==gen)return}box.appendChild(wm(m));fitBox(box);if(!RM)await sleep(900)}
  let lvTimer;function talk(on,base){clearInterval(lvTimer);if(!on){lv=base||.15;orb.style.setProperty('--lv',1);return}lvTimer=setInterval(()=>{lv=base+Math.random()*.6;orb.style.setProperty('--lv',(1+lv*.12).toFixed(3))},120)}
  const S=[
    {dur:8200,run:async g=>{chat.innerHTML='';setCards({mi:['Typing…','on']});
      await add(chat,{n:'Partner',i:'P',x:'Can we move the call to Thursday?'},g);if(g!==gen)return;
      setCards({});await add(chat,{n:'You',i:'Y',me:1,x:'@office sort it out with the partner.'},g);if(g!==gen)return;
      setCards({yo:['Working on it','on'],mo:['Checking Daniel\'s calendar','on']});
      await add(chat,{n:"Your office",ag:1,x:"On it. Asking the partner office now."},g);if(g!==gen)return;
      await add(chat,{n:"Your office",ag:1,x:'Thursday 15:00 works for both. Booked.'},g);if(g!==gen)return;
      chat.appendChild(wm({ok:'Call moved · Thursday 15:00'}));fitBox(chat);setCards({yo:['Done','on'],mi:['Notified','on']})}},
    {dur:9000,run:async g=>{cap.textContent=' ';route.innerHTML='';who.textContent='You';setCards({yo:['On a call with you','spk']});vw.start();
      let sec=0;tm.textContent='00:00';const ti=setInterval(()=>{if(g!==gen){clearInterval(ti);return}sec++;tm.textContent='00:'+String(sec).padStart(2,'0')},1000);
      talk(true,.25);await typeTo(cap,'Send Daniel the final deck before Thursday, with the new pricing.',g,G,105);if(g!==gen)return;talk(false,.12);await sleep(500);if(g!==gen)return;
      who.textContent="Your office";setCards({yo:['Speaking','spk'],tm:['Updating the pricing','on']});talk(true,.55);
      await typeTo(cap,'Sending it now. An agent is adding the updated pricing.',g,G,95);if(g!==gen)return;talk(false,.15);
      for(const r of ['Agent 1','Agent 2','Daniel']){if(g!==gen)return;const s=document.createElement('span');s.innerHTML='<i>→</i> '+r;route.appendChild(s);await sleep(RM?0:320)}
      await sleep(900);clearInterval(ti)}},
    {dur:9800,run:async g=>{const tiles=[...stage.querySelectorAll('#wpGrid .vt')];notes.innerHTML='';const sp=v=>tiles.forEach(t=>t.classList.toggle('spk',t.dataset.v===v));const cb=vcap.querySelector('b'),cs=vcap.querySelector('span');
      const L=[['mi','Partner','We can sign this month if the cap stays at 4%.',{mi:['On video','spk'],mo:['In the call','on'],yo:['Taking notes','on']}],
               ['al','You','Office, does 4% still hold our margin?',{mo:['In the call','on'],yo:['Listening','on'],mi:['On video','on']}],
               ['yo',"Your office",'Yes. Margin stays at 31%.',{yo:['Answering in the call','spk'],mi:['On video','on'],mo:['In the call','on']}]];
      for(const [v,n,t,c] of L){if(g!==gen)return;sp(v);setCards(c);cb.textContent=n;const tile=stage.querySelector('#wpGrid .vt[data-v="yo"] .vt-o');let iv;if(v==='yo'&&!RM)iv=setInterval(()=>tile.style.setProperty('--lv',(1+Math.random()*.12).toFixed(3)),110);
        await typeTo(cs,t,g,G,90);clearInterval(iv);tile.style.setProperty('--lv',1);await sleep(RM?0:450)}
      if(g!==gen)return;sp('');
      for(const [b,t] of [['Decision','Discount capped at 4%'],['Task','Send v4 to Daniel today']]){if(g!==gen)return;const d=document.createElement('div');d.className='wnote';d.innerHTML=`<b>${b}</b><span>${t}</span>`;notes.appendChild(d);fitBox(notes);await sleep(RM?0:600)}}},
    {dur:8600,run:async g=>{oo.innerHTML='';setCards({yo:['Talking to partner','spk'],mo:['Talking to your office','spk']});
      await add(oo,{n:"Your office",ag:1,x:'Anna needs a signature on v4 by Friday.'},g);if(g!==gen)return;
      await add(oo,{n:"Partner office",ag:1,o:1,i:'N',x:'Daniel signs after a legal review. Thursday?'},g);if(g!==gen)return;
      setCards({yo:['Talking to partner','spk'],mo:['Talking to your office','spk'],tm:['An agent sends the redline','on']});
      await add(oo,{n:"Your office",ag:1,x:'Thursday works. Sending the redline now.'},g);if(g!==gen)return;
      oo.appendChild(wm({ok:'Agreed · Anna and Daniel notified'}));fitBox(oo);setCards({mi:['Notified','on'],yo:['Done','on'],mo:['Done','on']})}}
  ];
  async function loop(){const g=++gen;let i=0;
    while(g===gen){const sc=S[i];show(i,sc.dur);const t0=performance.now();await sc.run(g);if(g!==gen)break;const rest=sc.dur-(performance.now()-t0);if(rest>0)await sleep(rest);if(g!==gen)break;vw.stop();talk(false);i=(i+1)%S.length}}
  function full(){show(1,0);who.textContent="Your office";cap.textContent='Sending it now. An agent is adding the updated pricing.';setCards({yo:['On a call with you','spk'],tm:['Updating the pricing','on']});lv=.5;vw.start()}
  addEventListener('resize',()=>drawBeams());addEventListener('viewchange',()=>setTimeout(()=>drawBeams(),60));
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>drawBeams());
  if(RM)full();else onVis(stage,v=>{vis=v;if(v){drawBeams();loop();if(!praf)praf=requestAnimationFrame(partLoop)}else{gen++;vw.stop();talk(false);cancelAnimationFrame(praf);praf=0}},.15);
}

/* --- Graph + five ways --- */
const G2=$('weGraph');
if(G2){
  const sv=$('wgSv'),body=$('wvBody'),title=$('wvT'),mode=$('wvMode'),chips=[...document.querySelectorAll('#wvChips button')];
  const E=[['you','mi'],['you','yo'],['you','mo','d'],['yo','mo','d'],['yo','yc'],['yo','yl'],['yo','yf'],['mo','mf'],['mo','ml'],['mo','ms'],['yf','mf','d']];
  const key=(a,b)=>a<b?a+'-'+b:b+'-'+a;let lines={};
  function centre(id){const r=$('wn-'+id).getBoundingClientRect(),g=G2.getBoundingClientRect();return[r.left-g.left+r.width/2,r.top-g.top+r.height/2]}
  function draw(){if(!G2.offsetWidth)return;let s='';E.forEach(([a,b,d])=>{const A=centre(a),B=centre(b);s+=`<line data-k="${key(a,b)}" class="${d||''}" x1="${A[0].toFixed(1)}" y1="${A[1].toFixed(1)}" x2="${B[0].toFixed(1)}" y2="${B[1].toFixed(1)}"/>`});
    const on=[...sv.querySelectorAll('line.on')].map(l=>l.dataset.k);sv.innerHTML=s;lines={};sv.querySelectorAll('line').forEach(l=>{lines[l.dataset.k]=l;if(on.includes(l.dataset.k))l.classList.add('on')})}
  function pulse(a,b){const A=centre(a),B=centre(b),c=document.createElementNS(NS,'circle');c.setAttribute('r','4.5');c.setAttribute('class','pl');sv.appendChild(c);const t0=performance.now();
    (function f(t){const k=Math.min(1,(t-t0)/750),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;c.setAttribute('cx',A[0]+(B[0]-A[0])*e);c.setAttribute('cy',A[1]+(B[1]-A[1])*e);if(k<1)requestAnimationFrame(f);else c.remove()})(t0)}
  const T=[
    {t:'You · Partner',m:'Video call',k:'video',e:[['you','mi']],L:[['mi','Partner','Ready for Tuesday?'],['al','You','Yes. Proposal v4 is in the room.'],['mi','Partner','Perfect. I\'ll bring Maya from legal.']]},
    {t:"You · Your office",m:'Voice call',k:'voice',e:[['you','yo'],['yo','yc'],['yo','yl'],['yo','yf']],L:[[0,'You','Prepare a one-page brief on the partner company for tomorrow.'],[1,"Your office",'On it. Three of your agents are on it. Ready in about ten minutes.'],[0,'You','Add two questions I should ask.'],[1,"Your office",'Done. I\'ll post it in the room.']]},
    {t:"You · Partner office",m:'Chat',k:'chat',e:[['you','mo']],L:[{n:'You',i:'Y',me:1,t:'14:05',x:'Can Daniel sign off on the revised terms today?'},{n:"Partner office",ag:1,o:1,i:'N',t:'14:05',x:'Daniel is in meetings until 17:00. I can hold 17:30 for ten minutes.'},{n:'You',i:'Y',me:1,t:'14:06',x:'Book it.'},{n:"Partner office",ag:1,o:1,i:'N',t:'14:06',x:'Booked. Invites sent to both of you.'}]},
    {t:"Your office · Partner office",m:'Agents talking',k:'chat',e:[['yo','mo']],L:[{n:"Your office",ag:1,i:'A',t:'02:14',x:'Requesting a 45-minute call next week to walk through the proposal.'},{n:"Partner office",ag:1,o:1,i:'N',t:'02:14',x:'Tuesday 15:00 or Wednesday 10:00 work on our side.'},{n:"Your office",ag:1,i:'A',t:'02:15',x:'Tuesday 15:00 confirmed. Agenda attached.'},{act:'Call booked · Anna and Daniel notified',btn:'Done',done:1}]},
    {t:"Your agent · Partner agent",m:'Agents talking',k:'chat',e:[['yf','mf']],L:[{n:"Your agent",ag:1,i:'F',t:'11:20',x:'Revised pricing attached. Shared under the NDA terms Anna approved.'},{n:"Partner agent",ag:1,o:1,i:'F',t:'11:21',x:'Received. Our procurement limit is US$250k. Anything above needs Daniel.'},{n:"Your agent",ag:1,i:'F',t:'11:22',x:'Understood. Splitting it into two phases under the limit.'},{act:'Revised quote ready · waiting for Anna',btn:'Review'}]}
  ];
  let cur=0,gen=0,auto=true,vis=false,pt,wv2=null;
  function light(tp){G2.querySelectorAll('.wn.hot').forEach(n=>n.classList.remove('hot'));sv.querySelectorAll('line.on').forEach(l=>l.classList.remove('on'));
    tp.e.forEach(([a,b])=>{const l=lines[key(a,b)];l&&l.classList.add('on');$('wn-'+a).classList.add('hot');$('wn-'+b).classList.add('hot')});
    clearInterval(pt);if(!RM){let flip=false;const go=()=>{tp.e.forEach(([a,b])=>flip?pulse(b,a):pulse(a,b));flip=!flip};go();pt=setInterval(go,1200)}}
  async function show(i){const g=++gen;cur=i;const tp=T[i];
    chips.forEach((c,j)=>{c.classList.toggle('on',j===i);c.setAttribute('aria-selected',String(j===i));const s=c.querySelector('s');s.getAnimations().forEach(a=>a.cancel());s.style.width='0'});
    title.textContent=tp.t;mode.textContent=tp.m;mode.classList.toggle('call',tp.k!=='chat');draw();light(tp);if(wv2){wv2.stop();wv2=null}
    body.innerHTML='';
    if(tp.k==='chat'){const box=document.createElement('div');box.className='we-msgs';body.appendChild(box);await play(box,tp.L,g,()=>gen,.9)}
    else if(tp.k==='video'){const w=document.createElement('div');w.className='wvc';w.innerHTML=`<div class="wvc-g"><div class="vt" data-v="mi"><div class="vt-p" data-h="0">${PERSON}</div><span class="vt-n">Partner</span></div><div class="vt" data-v="al"><div class="vt-p" data-h="1">${PERSON}</div><span class="vt-n">You</span></div></div><div class="wvc-t"></div>`;body.appendChild(w);
      const tiles=[...w.querySelectorAll('.vt')],tr=w.querySelector('.wvc-t');
      for(const [v,n,x] of tp.L){if(g!==gen)return;tiles.forEach(t=>t.classList.toggle('spk',t.dataset.v===v));const p=document.createElement('p');p.innerHTML=`<b>${esc(n)}</b>${esc(x)}`;tr.appendChild(p);fitBox(tr);if(!RM)await sleep(1700)}
      tiles.forEach(t=>t.classList.remove('spk'))}
    else{const w=document.createElement('div');w.className='wvc';w.innerHTML=`<div class="wvc-o"><div class="wp-orb"><b class="wl"></b></div><b>Your office</b><span class="wp-tm">On a call</span></div><canvas width="520" height="90"></canvas><div class="wvc-t"></div>`;body.appendChild(w);
      let l2=.2;const o=w.querySelector('.wp-orb');wv2=wave(w.querySelector('canvas'),()=>l2);wv2.start();const tr=w.querySelector('.wvc-t');
      for(const [a,n,x] of tp.L){if(g!==gen)return;let iv;if(!RM)iv=setInterval(()=>{l2=(a?.45:.22)+Math.random()*.5;o.style.setProperty('--lv',(1+(a?l2*.12:.02)).toFixed(3))},120);
        const p=document.createElement('p');if(a)p.className='ag';p.innerHTML=`<b>${esc(n)}</b>${esc(x)}`;tr.appendChild(p);fitBox(tr);if(!RM)await sleep(2000);clearInterval(iv);l2=.12}}
    if(g!==gen||!auto||!vis||RM)return;const s=chips[i].querySelector('s');const a=s.animate([{width:'0%'},{width:'100%'}],{duration:2600,fill:'forwards'});await a.finished.catch(()=>{});if(g===gen&&auto&&vis)show((cur+1)%T.length)}
  chips.forEach(c=>c.addEventListener('click',()=>{auto=false;show(+c.dataset.t)}));
  addEventListener('resize',draw);addEventListener('viewchange',()=>setTimeout(draw,50));
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(draw);
  if(RM){draw();show(0)}else onVis(G2,v=>{vis=v;if(v)show(cur);else{gen++;clearInterval(pt);if(wv2)wv2.stop()}},.25);
}

/* --- Calls section --- */
const CW=$('weCall');
if(CW){
  const tiles=[...CW.querySelectorAll('.vt')],cap=$('vwCap'),cb=cap.querySelector('b'),cs=cap.querySelector('span'),notes=$('vwNotes'),tmEl=$('vwTm'),orb=CW.querySelector('.vt.ag .vt-o');
  let lv=.1;const wv=wave(CW.querySelector('.vt-wave'),()=>lv);
  const L=[['mi','Partner','If the cap stays at 4%, we can sign this month.',null],
           ['al','You','Office, does 4% still hold our margin?',null],
           ['yo',"Your office",'Yes. Margin stays at 31%. At 5% it drops to 29%.',['Answer','Margin 31% at a 4% cap']],
           ['sa','Partner 2','We need the redline by Thursday.',null],
           ['yo',"Your office",'Noted. I\'ll send it to you on Wednesday.',['Task','Redline to Maya · Wednesday · your office']]];
  let gen=0,vis=false,sec=18*60+22,ti;
  async function run(){const g=++gen;notes.innerHTML='';
    clearInterval(ti);ti=setInterval(()=>{sec++;tmEl.textContent=Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')},1000);
    const addN=(b,t,ok)=>{const d=document.createElement('div');d.className='vnote'+(ok?' ok':'');d.innerHTML=`<b>${b}</b><span>${esc(t)}</span>`;notes.appendChild(d);while(notes.children.length>4)notes.firstElementChild.remove()};
    for(const [v,n,t,note] of L){if(g!==gen)return;tiles.forEach(x=>x.classList.toggle('spk',x.dataset.v===v));cb.textContent=n;let iv;
      if(v==='yo'&&!RM){wv.start();iv=setInterval(()=>{lv=.45+Math.random()*.55;orb.style.setProperty('--lv',(1+lv*.1).toFixed(3))},110)}
      await typeTo(cs,t,g,()=>gen,85);clearInterval(iv);lv=.08;orb.style.setProperty('--lv',1);if(g!==gen)return;
      if(v==='mi'){addN('Decision','Discount capped at 4%')}
      if(note)addN(note[0],note[1]);if(!RM)await sleep(700)}
    if(g!==gen)return;tiles.forEach(x=>x.classList.remove('spk'));addN('Done','Summary and tasks posted to the Deal room',1);
    if(!RM){await sleep(3800);if(g===gen&&vis)run()}}
  wv.start();
  onVis(CW,v=>{vis=v;if(v)run();else{gen++;clearInterval(ti);wv.stop()}},.25);
}

/* --- Delegate plan --- */
const go=$('wePlGo');
if(go){
  const lis=[...document.querySelectorAll('#wePlS li')],st=$('wePlSt'),note=$('wePlNote');let busy=false,done=false;
  function reset(){lis.forEach(l=>l.className='');st.textContent='READY';st.className='st t-beta';note.textContent='About 20–30 min of agent work';go.textContent='Approve & run';go.classList.remove('ghost');done=false}
  go.addEventListener('click',async()=>{if(busy)return;if(done){reset();return}busy=true;go.disabled=true;st.textContent='RUNNING';st.className='st t-beta';note.textContent='Agents at work. You can close the app.';
    // finance + legal in parallel, then the rest
    lis[0].className='run';lis[1].className='run';await sleep(RM?0:1100);lis[0].className='done';await sleep(RM?0:400);lis[1].className='done';
    for(const l of lis.slice(2)){l.className='run';await sleep(RM?0:900);l.className='done'}
    st.textContent='DONE';st.className='st t-ok';note.textContent='Proposal sent. Call booked for Tuesday 15:00.';go.textContent='Replay';go.classList.add('ghost');go.disabled=false;busy=false;done=true});
}

/* --- Office to office --- */
const obox=$('weO2o');
if(obox){
  const chain=[...document.querySelectorAll('#weChain span')],out=$('weOut');
  const hot=ks=>chain.forEach(c=>c.classList.toggle('hot',ks.includes(+c.dataset.k)));
  const L=[
    {k:[0,1],m:{n:'You',i:'Y',me:1,t:'16:02',x:'Set up a call with Daniel next week about the proposal.'}},
    {k:[1,2],m:{n:"Your office",ag:1,i:'A',t:'16:02',x:'Anna would like a 45-minute call on the proposal next week.'}},
    {k:[1,2],m:{n:"Partner office",ag:1,o:1,i:'N',t:'16:03',x:'Daniel has Tuesday 15:00 or Wednesday 10:00. I share free/busy only.'}},
    {k:[1,2],m:{n:"Your office",ag:1,i:'A',t:'16:03',x:'Tuesday 15:00. Uploading the agenda and the signed NDA to the deal folder.'}},
    {k:[1,2,3],m:{n:"Partner office",ag:1,o:1,i:'N',t:'16:04',x:'Received and filed. Invites sent.'}}
  ];
  let gen=0,vis=false;
  async function run(){const g=++gen;obox.innerHTML='';out.innerHTML='<p class="we-wait">Waiting for the offices…</p>';hot([]);
    for(const s of L){if(g!==gen)return;hot(s.k);
      if(s.m.ag&&!RM){const ty=typing(obox,1,s.m.o);await sleep(800);ty.remove();if(g!==gen)return}
      obox.appendChild(msg(s.m));trim(obox);if(!RM)await sleep(1200)}
    if(g!==gen)return;hot([0,3]);out.innerHTML='';
    [['Y','You','Call with Daniel booked. Tuesday, 15:00. Agenda attached.'],['P','Partner','Call with Anna booked. Tuesday, 15:00. NDA on file.']].forEach(([i,n,t],j)=>{setTimeout(()=>{if(g!==gen)return;const d=document.createElement('div');d.className='we-note2';d.innerHTML=`<span class="we-av">${i}</span><div><b>${n}</b><span>${t}</span></div>`;out.appendChild(d)},RM?0:j*500)});
    if(!RM){await sleep(5200);if(g===gen&&vis)run()}}
  onVis(obox,v=>{vis=v;if(v)run();else gen++},.3);
}

/* --- Room chips --- */
const rx=$('weRx');
if(rx){
  const A={
    legal:['Check the liability clause.','Clause 7 caps liability at 2× fees. Your playbook says 1×. Want a redline?','L'],
    finance:['What does a 4% discount do to margin?','At 4%, margin holds at 31%. At 6%, it drops to 27%.','F'],
    research:['What changed at the partner this quarter?','New CFO since September and a cost review under way. Two sources added to the room.','R'],
    calendar:['Find time for all three of us.','Tuesday 15:00 or Wednesday 10:00. Hold Tuesday?','C'],
    drive:['Where is the signed NDA?',"Found it, plus last quarter's pricing deck. Both pinned to the room.",'D'],
    office:['Take it from here.','On it. Plan ready for your approval.','O']
  };
  const chips=[...document.querySelectorAll('#weChips button')];let gen=0;
  async function ask(k){const g=++gen;chips.forEach(c=>c.classList.toggle('on',c.dataset.a===k));const [q,a,i]=A[k];
    rx.appendChild(msg({n:'You',i:'Y',me:1,x:'@'+k+' '+q}));trim(rx,4);
    if(!RM){const ty=typing(rx,1);await sleep(800);ty.remove();if(g!==gen)return}
    rx.appendChild(msg({n:'@'+k,ag:1,i,x:a}));trim(rx,4)}
  chips.forEach(c=>c.addEventListener('click',()=>ask(c.dataset.a)));
  let once=false;onVis(rx,v=>{if(v&&!once){once=true;ask('legal')}},.4);
}

/* --- Ghostdrive cipher shimmer --- */
const gh=[0,1,2].map(i=>$('weGh'+i));
if(gh[0]&&!RM){let t;onVis(gh[0].closest('.we-ghv'),v=>{clearInterval(t);if(v)t=setInterval(()=>{const e=gh[Math.random()*3|0];e.textContent=cipher(e.textContent.length)},700)},.2)}

/* --- Form --- */
const F=$('weForm');
if(F)F.addEventListener('submit',e=>{e.preventDefault();
  const req=[$('weName'),$('weCo'),$('weEmail')];let ok=true;
  req.forEach(i=>{const bad=!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value));i.style.borderColor=bad?'#E5484D':'';if(bad)ok=false});
  if(!ok){(req.find(i=>i.style.borderColor))?.focus();return}
  $('weNote').outerHTML='<p class="we-sent" id="weNote">We could not send this just now. Please write to be@wisedata.sg.</p>'});
})();

