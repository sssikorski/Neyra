/* ===== Data centre page ===== */
(function(){
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=id=>document.getElementById(id);
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function isoMaker(S,OX,OY){
  const P=(x,y,z)=>[+(OX+(x-y)*.866*S).toFixed(1),+(OY+(x+y)*.5*S-z*S).toFixed(1)];
  const pts=a=>a.map(p=>P(...p).join(',')).join(' ');
  const poly=(a,c)=>`<polygon class="${c}" points="${pts(a)}"/>`;
  const line=(a,b,c)=>{const A=P(...a),B=P(...b);return`<line class="${c}" x1="${A[0]}" y1="${A[1]}" x2="${B[0]}" y2="${B[1]}"/>`};
  const box=(x,y,z,w,d,h)=>poly([[x,y,z+h],[x+w,y,z+h],[x+w,y+d,z+h],[x,y+d,z+h]],'f-t')+poly([[x,y+d,z],[x+w,y+d,z],[x+w,y+d,z+h],[x,y+d,z+h]],'f-l')+poly([[x+w,y,z],[x+w,y+d,z],[x+w,y+d,z+h],[x+w,y,z+h]],'f-r');
  const ell=(x,y,z,r,c)=>{const p=P(x,y,z);return`<ellipse class="${c}" cx="${p[0]}" cy="${p[1]}" rx="${(r*S*1.2247).toFixed(1)}" ry="${(r*S*.7071).toFixed(1)}"/>`};
  const path=(a,c,extra)=>`<path class="${c}" ${extra||''} d="M${a.map(p=>P(...p).join(',')).join(' L')}"/>`;
  return{P,poly,line,box,ell,path};
}
const DEFS='<defs><filter id="isoGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';

/* --- Hero campus --- */
const camp=$('dcCampus');
let campVis=false,campGen=0;
if(camp){
  const I=isoMaker(26,255,72);
  let s=DEFS;
  // plate
  const T=.35;
  s+=I.poly([[0,10,-T],[13,10,-T],[13,10,0],[0,10,0]],'pl-l')+I.poly([[13,0,-T],[13,10,-T],[13,10,0],[13,0,0]],'pl-r')+I.poly([[0,0,0],[13,0,0],[13,10,0],[0,10,0]],'pl-t');
  for(let i=1;i<13;i++)s+=I.line([i,0,0],[i,10,0],'gl');
  for(let j=1;j<10;j++)s+=I.line([0,j,0],[13,j,0],'gl');
  // grid cable in + fibre out
  s+=I.path([[-5,1.6,4.2],[-1.5,1.6,2.2],[.9,1.6,1.25]],'cable')+I.path([[-5,1.6,4.2],[-1.5,1.6,2.2],[.9,1.6,1.25]],'cable-p');
  s+=I.path([[13,5.2,0],[17.4,5.2,0]],'cable')+I.path([[13,5.2,0],[17.4,5.2,0]],'cable-p');
  // modules spec
  const W=3.6,D=1.35,H=1.3,XS=[4.4,8.6],YS=[.8,3.1,5.4,7.7];
  const mods=[];XS.forEach(x=>YS.forEach((y,r)=>mods.push({x,y,r})));
  mods.forEach(m=>m.k=(m.x+W/2)+(m.y+D/2));mods.sort((a,b)=>a.k-b.k);
  // ground: shadows + buses
  let ground='';
  s+=I.path([[3.1,1.7,0],[3.6,1.7,0],[3.6,8.4,0]],'bus','id="bus-t"');
  mods.forEach((m,i)=>{const yc=m.y+D/2;
    ground+=`<polygon class="shadow" id="sh${i}" points="${[[m.x-.15,m.y-.15,0],[m.x+W+.15,m.y-.15,0],[m.x+W+.15,m.y+D+.15,0],[m.x-.15,m.y+D+.15,0]].map(p=>I.P(...p).join(',')).join(' ')}"/>`;
    const g=m.y-.47>0?m.y-.47:.33;
    const pth=m.x<6?[[3.6,yc,0],[m.x,yc,0]]:[[3.6,g,0],[8.3,g,0],[8.3,yc,0],[m.x,yc,0]];
    ground+=I.path(pth,'bus',`id="bus${i}"`)});
  s+=ground;
  // substation
  s+='<g class="sub">'+I.box(.7,.7,0,2.4,2.1,.75)+I.box(1,1,.75,.6,.6,.55)+I.box(1.9,1,.75,.6,.6,.55)+I.box(1,1.9,.75,.6,.6,.55)+'</g>';
  // modules
  mods.forEach((m,i)=>{
    let g=I.box(m.x,m.y,0,W,D,H);
    for(let k=.3;k<W;k+=.3)g+=I.line([m.x+k,m.y+D,.06],[m.x+k,m.y+D,H-.06],'rib');
    g+=I.path([[m.x+.3,m.y+D,H*.72],[m.x+W-.3,m.y+D,H*.72]],'led','stroke-dasharray="5 3"');
    g+=I.path([[m.x+W,m.y+.25,H*.72],[m.x+W,m.y+D-.25,H*.72]],'led','stroke-dasharray="4 3"');
    for(let f=0;f<3;f++){const fx=m.x+W*(f+.5)/3,fy=m.y+D/2;g+=I.ell(fx,fy,H,.42,'fan')+I.ell(fx,fy,H,.12,'fan-c')}
    s+=`<g class="mod" id="md${i}">${g}</g>`});
  // labels
  const lab=(x,y,z,t,c,dx,dy)=>{const p=I.P(x,y,z);return`<text class="lbl ${c||''}" x="${p[0]+(dx||0)}" y="${p[1]+(dy||0)}">${t}</text>`};
  s+=lab(-4.2,1.6,4.2,'GRID','',4,-8)+lab(.7,2.8,0,'SUBSTATION','',-78,14)+lab(17.4,5.2,0,'FIBRE','b',-46,-14)+lab(0,10,0,'PREPARED SITE','',-6,26);
  camp.innerHTML=s;
  const hud=document.querySelector('.hud'),hN=$('hudN'),hMW=$('hudMW'),hS=$('hudSt');
  const all=f=>mods.forEach((m,i)=>f(i));
  function setHud(n){hN.textContent=n+' / 8';hMW.textContent=(n*.5).toFixed(1)+' MW'}
  function reset(){all(i=>{$('md'+i).classList.remove('lit','gone','live');$('sh'+i).classList.remove('lit');$('bus'+i).classList.remove('lit')});$('bus-t').classList.remove('lit');hud.classList.remove('live');setHud(0)}
  function full(){all(i=>{$('md'+i).classList.add('lit','live');$('sh'+i).classList.add('lit');$('bus'+i).classList.add('lit')});$('bus-t').classList.add('lit');hud.classList.add('live');setHud(8);hS.textContent='Live'}
  async function run(){const g=++campGen;reset();hS.textContent='Preparing site';await sleep(900);if(g!==campGen)return;
    $('bus-t').classList.add('lit');hS.textContent='Installing modules';
    for(let i=0;i<mods.length;i++){if(g!==campGen)return;$('md'+i).classList.add('lit');$('sh'+i).classList.add('lit');
      setTimeout(()=>{if(g!==campGen)return;$('md'+i).classList.add('live');$('bus'+i).classList.add('lit');setHud(i+1)},650);await sleep(620)}
    await sleep(800);if(g!==campGen)return;hud.classList.add('live');hS.textContent='Live';
    await sleep(4800);if(g!==campGen)return;all(i=>$('md'+i).classList.add('gone'));await sleep(700);if(g!==campGen||!campVis)return;run()}
  if(RM)full();
  else new IntersectionObserver(es=>es.forEach(e=>{const was=campVis;campVis=e.isIntersecting;if(campVis&&!was)run();else if(!campVis)campGen++}),{threshold:.2}).observe(camp);
}

/* --- Module, exploded --- */
const modS=$('dcModule');
if(modS){
  const I=isoMaker(32,262,190);
  const W=7,D=2.2,H=2.3;
  let s=DEFS;
  // ground shadow
  s+=I.poly([[-.4,-.4,0],[W+.4,-.4,0],[W+.4,D+.4,0],[-.4,D+.4,0]],'pl-t');
  // back edges of shell
  s+=I.line([0,0,0],[0,0,H],'lead')+I.line([0,0,H],[W,0,H],'lead')+I.line([0,0,H],[0,D,H],'lead')+I.line([0,0,0],[W,0,0],'lead')+I.line([0,0,0],[0,D,0],'lead');
  // racks
  let r='';for(const ry of [.25,1.3])for(let k=0;k<8;k++)r+=I.box(.35+k*.8,ry,0,.62,.62,1.85);
  s+=`<g class="rack" id="xRack">${r}</g>`;
  // translucent shell front
  s+='<g class="shell">'+I.poly([[0,D,0],[W,D,0],[W,D,H],[0,D,H]],'f-l')+I.poly([[W,0,0],[W,D,0],[W,D,H],[W,0,H]],'f-r')+'</g>';
  s+=I.line([0,D,H],[W,D,H],'lead')+I.line([W,0,H],[W,D,H],'lead');
  // power skid (exploded left/back)
  let pw=I.box(-2.9,.1,0,1.9,2,1.6);for(let k=0;k<3;k++)pw+=I.path([[-2.7+k*.6,2.1,.5],[-2.7+k*.6,2.1,1.3]],'led');
  s+=`<g class="xp" id="xPow">${pw}</g>`;
  // cooling (exploded up)
  let cl=I.box(.5,.2,H+1.1,6,1.8,.55);for(let k=0;k<4;k++)cl+=I.ell(1.25+k*1.5,1.1,H+1.65,.5,'fan')+I.ell(1.25+k*1.5,1.1,H+1.65,.14,'fan-c');
  s+=`<g class="xp" id="xCool">${cl}</g>`;
  // labels with leaders
  const L=(a,sx,sy,t,anc)=>{const A=I.P(...a);const tx=anc==='end'?sx-6:sx+6;return`<path class="lead" d="M${A} L${sx},${sy}"/><circle cx="${A[0]}" cy="${A[1]}" r="2.6" fill="#9DB4FF"/><text class="lbl b" x="${tx}" y="${sy+4}" text-anchor="${anc||'start'}">${t}</text>`};
  s+=L([6.5,1.1,H+1.4],440,96,'01 COOLING')+L([2.4,2.2,1.1],150,330,'02 COMPUTE RACKS','end')+L([-2.9,1.1,.9],96,96,'03 POWER','end');
  modS.innerHTML=s;
  const parts={cool:'xCool',rack:'xRack',pow:'xPow'},cards=[...document.querySelectorAll('.mp2')];
  let i=0,auto=true,tm;
  function hot(k){cards.forEach(c=>c.classList.toggle('hot',c.dataset.p===k));Object.entries(parts).forEach(([p,id])=>$(id).classList.toggle('hl',p===k))}
  function cyc(){if(!auto)return;hot(['cool','rack','pow'][i++%3]);tm=setTimeout(cyc,2600)}
  cards.forEach(c=>{c.addEventListener('mouseenter',()=>{auto=false;clearTimeout(tm);hot(c.dataset.p)})});
  // gentle explode/settle
  const cool=$('xCool'),pow=$('xPow');
  function breathe(t){if(RM)return;const k=(Math.sin(t/1400)+1)/2;cool.style.transform=`translateY(${-k*14}px)`;pow.style.transform=`translate(${-k*12}px,${-k*7}px)`;requestAnimationFrame(breathe)}
  let started=false;
  new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!started){started=true;cyc();if(!RM)requestAnimationFrame(breathe)}}),{threshold:.3}).observe(modS);
}

/* --- Region map --- */
const map=$('dcMap');
if(map){
  const X=lon=>(lon-102.8)*285,Y=lat=>(2.1-lat)*287;
  const LAND={
    jb:[[102.8,2.1],[102.8,1.95],[103.1,1.72],[103.4,1.52],[103.52,1.42],[103.62,1.47],[103.78,1.5],[103.95,1.47],[104.08,1.43],[104.24,1.37],[104.3,1.5],[104.26,1.78],[104.18,2.1]],
    sg:[[103.62,1.31],[103.7,1.4],[103.8,1.43],[103.97,1.4],[104.03,1.35],[103.98,1.3],[103.85,1.27],[103.74,1.27],[103.66,1.27]],
    bt:[[103.9,1.18],[103.98,1.2],[104.1,1.19],[104.15,1.12],[104.1,1.03],[104.0,1.0],[103.92,1.05],[103.89,1.12]],
    bn:[[104.3,1.18],[104.5,1.2],[104.65,1.15],[104.62,.98],[104.45,.92],[104.32,1.0],[104.27,1.1]],
    rp:[[104.04,.98],[104.15,.98],[104.2,.86],[104.1,.8],[104.02,.88]],
    km:[[103.33,1.07],[103.45,1.09],[103.48,.98],[103.37,.95]],
    su:[[102.8,.6],[102.8,1.22],[102.98,1.06],[103.18,.9],[103.32,.75],[103.38,.6]]
  };
  const polys=Object.entries(LAND).map(([k,a])=>({k,p:a.map(([lo,la])=>[X(lo),Y(la)])}));
  const inside=(x,y,p)=>{let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const[xi,yi]=p[i],[xj,yj]=p[j];if(((yi>y)!==(yj>y))&&(x<(xj-xi)*(y-yi)/(yj-yi)+xi))c=!c}return c};
  let s='<defs><filter id="mapGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';
  let dots='';const st=7.5;
  for(let y=st/2;y<430;y+=st)for(let x=st/2;x<600;x+=st){const hit=polys.find(o=>inside(x,y,o.p));if(hit)dots+=`<circle class="land ${hit.k==='jb'?'jb':''}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="1.7"/>`}
  s+=`<g>${dots}</g>`;
  const T=(lo,la,t,a)=>`<text class="maplbl" x="${X(lo)}" y="${Y(la)}" ${a?`text-anchor="${a}"`:''}>${t}</text>`;
  s+=T(103.05,1.98,'JOHOR · MALAYSIA')+T(102.86,.98,'SUMATRA')+T(104.62,.84,'RIAU ISLANDS · INDONESIA','end')+T(102.86,2.05,'↑ KUALA LUMPUR');
  const M={sg:[103.83,1.35,'Singapore','HQ'],jb:[103.72,1.66,'Johor','SCALE'],bt:[104.03,1.1,'Batam','EXPANSION']};
  const pt=k=>[X(M[k][0]),Y(M[k][1])];
  const curve=(a,b,bend)=>{const[x1,y1]=pt(a),[x2,y2]=pt(b),mx=(x1+x2)/2+bend,my=(y1+y2)/2;return`M${x1},${y1} Q${mx},${my} ${x2},${y2}`};
  const L1=curve('sg','jb',-40),L2=curve('sg','bt',40);
  s+=`<path class="mlk" d="${L1}"/><path class="mlk" d="${L2}"/><path class="mlk-p" d="${L1}"/><path class="mlk-p" d="${L2}" style="animation-delay:-1s"/>`;
  {const[x1,y1]=pt('sg'),[x2,y2]=pt('bt');s+=`<text class="maplbl" x="${(x1+x2)/2+34}" y="${(y1+y2)/2+4}">SUBSEA CABLES</text>`}
  Object.entries(M).forEach(([k,[lo,la,n,t]])=>{const x=X(lo),y=Y(la),right=k!=='jb';
    s+=`<g class="mk" data-k="${k}" tabindex="-1"><circle class="p" cx="${x}" cy="${y}" r="9"/><circle class="c" cx="${x}" cy="${y}" r="7"/><text x="${right?x+14:x-14}" y="${y-2}" text-anchor="${right?'start':'end'}">${n}</text><text class="s" x="${right?x+14:x-14}" y="${y+12}" text-anchor="${right?'start':'end'}">${t}</text></g>`});
  map.innerHTML=s;
  const items=[...document.querySelectorAll('.rg-i')],mks=[...map.querySelectorAll('.mk')];
  let auto=true,idx=0,tm;
  function sel(k){items.forEach(b=>b.setAttribute('aria-selected',String(b.dataset.k===k)));mks.forEach(m=>m.classList.toggle('lit',m.dataset.k===k))}
  function stop(){auto=false;clearTimeout(tm)}
  items.forEach(b=>b.addEventListener('click',()=>{stop();sel(b.dataset.k)}));
  mks.forEach(m=>m.addEventListener('click',()=>{stop();sel(m.dataset.k)}));
  sel('sg');
  function cyc(){if(!auto)return;idx=(idx+1)%3;sel(['sg','jb','bt'][idx]);tm=setTimeout(cyc,4200)}
  if(!RM)new IntersectionObserver(es=>es.forEach(e=>{clearTimeout(tm);if(e.isIntersecting&&auto)tm=setTimeout(cyc,4200)}),{threshold:.3}).observe(map);
}

/* --- Builder --- */
const R=$('bldR');
if(R){
  const tiles=$('bldTiles');for(let i=0;i<24;i++){const t=document.createElement('div');t.className='tile';tiles.appendChild(t)}
  const TS=[...tiles.children];let prev=0;
  const fmt=v=>'US$'+(Number.isInteger(v)?v:v.toFixed(1))+'M';
  function upd(){const n=+R.value;$('bldN').textContent=n;$('bldMW').textContent=(n*.5).toFixed(1)+' MW';$('bldRk').textContent=n*10;$('bldCap').textContent=fmt(n*1.5);
    TS.forEach((t,i)=>{const on=i<n;if(on&&!t.classList.contains('lit')){t.classList.remove('pop');void t.offsetWidth;t.classList.add('pop')}t.classList.toggle('lit',on)});prev=n;
    R.style.setProperty('--p',((n-1)/23*100)+'%');}
  R.addEventListener('input',upd);upd();
}

/* --- Reveal, counters, timeline --- */
const tween=(el)=>{const to=+el.dataset.to,dec=+(el.dataset.dec||0),pre=el.dataset.pre||'',suf=el.dataset.suf||'';if(RM){return}
  const t0=performance.now(),dur=1400;function f(t){const k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);el.textContent=pre+(to*e).toFixed(dec)+suf;if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');const n=el.querySelector('.dcs-n');if(n)tween(n);io.unobserve(el)}),{threshold:.2});
document.querySelectorAll('.dc-rv').forEach((el,i)=>{el.style.transitionDelay=((i%4)*90)+'ms';io.observe(el)});
const tl=$('dcTl');
if(tl){const lis=[...tl.children];
  new IntersectionObserver((es,o)=>es.forEach(e=>{if(!e.isIntersecting)return;o.disconnect();tl.style.setProperty('--tlw','100%');lis.forEach((li,i)=>setTimeout(()=>li.classList.add('lit'),RM?0:i*380))}),{threshold:.3}).observe(tl)}

/* --- Investor form --- */
const F=$('dcForm');
if(F)F.addEventListener('submit',e=>{e.preventDefault();
  const req=[$('dcName'),$('dcOrg'),$('dcEmail')];let ok=true;
  req.forEach(i=>{const bad=!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value));i.style.borderColor=bad?'#E5484D':'';if(bad)ok=false});
  if(!ok){(req.find(i=>i.style.borderColor))?.focus();return}
  $('dcNote').outerHTML='<div class="sent" id="dcNote">We could not send this just now. Please write to be@wisedata.sg.</div>'});
})();

