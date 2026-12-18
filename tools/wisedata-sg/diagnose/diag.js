/* Operations diagnosis on the home page. The visitor describes the company as it is today (typing, voice, or by
   pasting a brief from their own AI assistant), gets a first diagnosis computed in the browser from the product
   catalogue below, and can send it to the team. Nothing is sent until the short form is submitted. */
(function(){
var root=document.getElementById('dg');if(!root)return;
var KEY='b84ed68e-46ee-4709-a0e0-4530f626387f';
var LIVE=location.protocol.indexOf('http')===0&&!/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

var APPS={
  terminal:['Wise Terminal','Ask your company files in plain language.','/office/terminal/'],
  agents:['Wise Agents','Agents with defined permissions. A person approves set actions.','/office/agents/'],
  city:['Wise City','Reusable skills built from your own procedures.','/office/city/'],
  docs:['Wise Docs','Edit Word, Excel and PDF, with redaction.','/office/docs/'],
  drive:['Wise Drive','Client-side encrypted file storage.','/office/drive/'],
  sign:['Wise Sign','Signature records with a verifiable trail.','/office/sign/'],
  meet:['Wise Meet','Encrypted video meetings.','/office/meet/'],
  vault:['Wise Vault','Passwords and secrets, each encrypted.','/office/vault/'],
  radar:['Wise Radar','Leaked-password and device alerts.','/office/radar/'],
  gd:['Ghostdrive Enterprise','Company files and knowledge, under defined access.','/ghostdrive/'],
  onwise:['OnWise','Business communication. In development, waitlist.','/onwise/']
};
var DOMAINS=[
  {t:'Contract review',rx:/contract|clause|\bnda\b|legal|lawyer|playbook|agreement|lease|litigation|redline|matter/i,apps:['terminal','docs','agents','sign'],
   wf:'Drafts checked against your playbook. A lawyer approves.',link:['Details →','/office/for/law-firms/']},
  {t:'Month-end and reporting',rx:/reconcil|invoice|month.?end|variance|ledger|payable|receivable|budget|forecast|financ|audit|\btax|bookkeep|expense|management report/i,apps:['terminal','docs','agents'],
   wf:'Reconciliations and report drafts, ready for review.',link:['Details →','/office/for/finance/']},
  {t:'Client engagements',rx:/accounting firm|our clients.{0,20}(books|accounts)|bookkeeping clients|engagement/i,apps:['terminal','docs','drive'],
   wf:'Documents collected and drafts prepared per client.',link:['Details →','/office/for/accounting/']},
  {t:'Leadership briefings',rx:/board|briefing|leadership|\bceo\b|executive|partners? meeting|weekly update|status report/i,apps:['terminal','docs','meet'],
   wf:'One weekly brief from every team.',link:['Details →','/office/for/executives/']},
  {t:'Finding information',rx:/find|search|scattered|knowledge|polic|procedure|\bsop|onboarding|archive|latest version|shared drive|where (is|are)/i,apps:['gd','terminal','drive'],
   wf:'Answers from your files, with the source.',link:['Details →','/ghostdrive/']},
  {t:'Sales and proposals',rx:/sales|deal|\bleads?\b|proposal|pipeline|\brfp|tender|quotation|prospect/i,apps:['terminal','docs','agents','sign'],
   wf:'Research and proposal drafts before every call.',link:['Details →','/office/#teams']},
  {t:'Internal requests',rx:/request|approv|procure|purchase|\bhr\b|leave|hiring|recruit|ticket|vendor|supplier|logistic|inventory/i,apps:['agents','city','terminal'],
   wf:'Requests tracked, with owners and approvals.',link:['Details →','/office/#teams']},
  {t:'Follow-ups',rx:/follow.?up|meeting|minutes|inbox|email|whatsapp|chat|calls?\b|next steps/i,apps:['meet','terminal','onwise'],
   wf:'Next steps captured and assigned.',link:['Details →','/onwise/']},
  {t:'Sensitive data',rx:/confidential|sensitive|privacy|\bpdpa|gdpr|secur|password|patient|medical|clinic|personal data/i,apps:['drive','vault','radar'],
   wf:'Encryption, access rules and alerts.',link:['Details →','/office/for/healthcare/']}
];
var COVER={
  team:/\b\d[\d,]*\s*(-|to)?\s*\d*\s*(-?person|people|staff|employees|lawyers|accountants|doctors|members|fte|headcount)|team of|we are an? |our (firm|company|team|department|practice)/i,
  work:/we (do|provide|handle|run|serve|offer|work|manage|advise)|our (clients|work|business)|day to day|daily|specialis|mostly|focus on/i,
  pain:/hours?|slow|manual|takes|lost|delay|error|mistake|bottleneck|can.?t find|scattered|by hand|repetitive|backlog|too long|waste|copy.?paste|chas/i,
  goal:/goal|want to|aim|would like|target|achieve|reduce|increase|grow|faster|improve|without hiring|cut /i,
  first:/first|priority|most important|start with|biggest|urgent/i,
  data:/data|confidential|on.?prem|premises|cloud|pdpa|gdpr|regulat|privacy|must stay|own server/i
};
var SYS=/\b(erp|crm|api|database|portal|core banking|emr|ehr|excel|spreadsheets?|website|accounting software|accounting system|hris|ticketing)\b/ig;
var PAIN=/hours?|slow|manual|takes|lost|delay|error|mistake|bottleneck|can.?t find|scattered|by hand|repetitive|backlog|too long|waste|copy.?paste|chas/i;

var PROMPT=['I want a short, accurate description of my company\'s current operations to send to an AI workflow provider.',
'Using what you know about my work from our conversations and anything I have shared with you, write a plain-text brief of 150 to 300 words under these headings:',
'1. Company and team: what we do, industry, location, number of people, and which department this is about.',
'2. Daily work: the main recurring tasks, and the tools and documents we use for them.',
'3. Where time and money are lost: specific bottlenecks, manual steps, delays or errors, with rough hours or volumes where you know them.',
'4. Goals: what we want to achieve in the next 6 to 12 months.',
'5. First priority: the one process we would change first, and why.',
'6. Data rules: where our data must stay, and any confidentiality or regulatory requirements.',
'Describe how things work today, not how we would like them to be. If you do not know something, write [to confirm] instead of guessing.',
'Do not include passwords, client or employee personal data, or confidential figures.',
'Output only the brief, ready to paste.'].join('\n');

var txt=document.getElementById('dgText'),err=document.getElementById('dgErr'),out=document.getElementById('dgOut'),scan=document.getElementById('dgScan'),
    tip=document.getElementById('dgTip'),meter=document.getElementById('dgMeter'),result=null;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function go(n){root.querySelectorAll('.dg-pane').forEach(function(p){p.hidden=p.getAttribute('data-step')!==String(n)});
  }

/* coverage checklist and meter, updated as the visitor types or dictates */
function covered(t){var c={};Object.keys(COVER).forEach(function(k){c[k]=COVER[k].test(t)});return c}
function cover(){var c=covered(txt.value),n=0;
  document.querySelectorAll('#dgCov li').forEach(function(li){var on=c[li.getAttribute('data-k')];li.classList.toggle('ok',on);if(on)n++});
  meter.querySelector('b').style.width=(n/6*100)+'%';meter.querySelector('span').textContent=n+'/6';meter.classList.toggle('full',n>=5)}
txt.addEventListener('input',cover);

/* voice input, where the browser offers speech recognition */
var SR=window.SpeechRecognition||window.webkitSpeechRecognition,mic=document.getElementById('dgMic'),rec=null,base='';
function micOff(){if(rec){rec.onend=null;rec.stop();rec=null}mic.setAttribute('aria-pressed','false');mic.querySelector('span').textContent='Dictate'}
mic.addEventListener('click',function(){
  if(rec){micOff();return}
  if(!SR){tip.textContent='Voice input is not supported in this browser.';return}
  rec=new SR();rec.continuous=true;rec.interimResults=true;rec.lang=document.documentElement.lang||'en-US';
  base=txt.value?txt.value.replace(/\s*$/,' '):'';
  rec.onresult=function(e){var fin='',tmp='';for(var i=e.resultIndex;i<e.results.length;i++){var r=e.results[i];if(r.isFinal)fin+=r[0].transcript;else tmp+=r[0].transcript}
    if(fin){base+=fin.trim()+' '}txt.value=base+tmp;cover()};
  rec.onerror=function(e){tip.textContent=e.error==='not-allowed'?'Microphone access is blocked.':'';micOff()};
  rec.onend=function(){micOff()};
  try{rec.start();mic.setAttribute('aria-pressed','true');mic.querySelector('span').textContent='Listening…';tip.textContent=''}
  catch(_){micOff()}});

/* prompt for the visitor's own AI assistant */
document.getElementById('dgPrompt').addEventListener('click',async function(){
  var ok=false;try{await navigator.clipboard.writeText(PROMPT);ok=true}catch(_){}
  if(!ok){var a=document.createElement('textarea');a.value=PROMPT;a.setAttribute('readonly','');a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();
    try{ok=document.execCommand('copy')}catch(_){}a.remove()}
  this.querySelector('span').textContent=ok?'Copied':'Copy failed';var b=this;setTimeout(function(){b.querySelector('span').textContent='Copy AI prompt'},2000)});

function teamSize(t){var m=t.match(/(\d[\d,]*)\s*(?:-|to)?\s*(?:\d+\s*)?(?:-?person|people|staff|employees|lawyers|accountants|doctors|members|fte)/i)||t.match(/team of (\d[\d,]*)/i);
  return m?parseInt(m[1].replace(/,/g,''),10):0}
function plan(n){if(!n)return null;if(n<=25)return['Team','up to 25 people'];if(n<=100)return['Business','up to 100 people'];if(n<=500)return['Enterprise','up to 500 people'];return['Enterprise or Sovereign','scoped by order form']}
function deploy(t){if(/air.?gap|isolated|offline|no internet|no outside/i.test(t))return['Isolated deployment (Sovereign).',0];
  if(/on.?prem|premises|own (server|hardware|infrastructure)|in.?house|must stay|singapore/i.test(t))return['On hardware you own.',0];
  return['Deployment to be chosen with you.',1]}
function quotes(t){return t.split(/(?<=[.!?])\s+|\n+/).filter(function(s){return PAIN.test(s)&&s.length>20}).slice(0,2).map(function(s){s=s.trim();return s.length>240?s.slice(0,237)+'…':s})}

function diagnose(t){
  var hits=DOMAINS.map(function(d){var m=t.match(new RegExp(d.rx.source,'ig'));return{d:d,n:m?m.length:0}}).filter(function(h){return h.n}).sort(function(a,b){return b.n-a.n}).slice(0,3);
  var apps=[];hits.forEach(function(h){h.d.apps.forEach(function(a){if(apps.indexOf(a)<0)apps.push(a)})});if(!hits.length)apps=['terminal','agents'];
  var sys=[];(t.match(SYS)||[]).forEach(function(s){s=s.toLowerCase();if(/^(erp|crm|api|emr|ehr|hris)$/.test(s))s=s.toUpperCase();if(sys.indexOf(s)<0)sys.push(s)});
  var n=teamSize(t);return{hits:hits,apps:apps.slice(0,5),sys:sys,size:n,plan:plan(n),dep:deploy(t),q:quotes(t)}}

function render(m){
  var i=0,h='';function st(){return' style="--i:'+(i++)+'"'}
  h+='<div class="dg-rh"'+st()+'><span class="hm-k">Your diagnosis</span><div class="dg-heard">'+(m.hits.length?m.hits.map(function(x){return'<span class="dg-tag">'+esc(x.d.t)+'</span>'}).join(''):'<span class="dg-tag">A process to look at closely</span>')+(m.size?'<span class="dg-tag dg-tag2">'+m.size+' people</span>':'')+'</div></div>';
  if(m.q.length)h+='<div class="dg-blk dg-k0"'+st()+'><h4>Where time is lost</h4>'+m.q.map(function(s){return'<blockquote>'+esc(s)+'</blockquote>'}).join('')+'</div>';
  h+='<div class="dg-blk dg-k2"'+st()+'><h4><i>Start here</i>What to automate</h4><ul>'+(m.hits.length?m.hits.map(function(x){return'<li><b>'+esc(x.d.t)+'.</b> '+esc(x.d.wf)+' <a href="'+x.d.link[1]+'">'+esc(x.d.link[0])+'</a></li>'}).join(''):'<li>No standard match yet. Send it to us and we will tell you if it fits.</li>')+'</ul></div>';
  h+='<div class="dg-blk dg-k1"'+st()+'><h4><i>Ready now</i>What runs today</h4><div class="dg-apps">'+m.apps.map(function(a){var p=APPS[a];return'<a class="dg-app" href="'+p[2]+'"><b>'+esc(p[0])+'</b><span>'+esc(p[1])+'</span></a>'}).join('')+'</div></div>';
  h+='<div class="dg-blk dg-k3"'+st()+'><h4><i>Custom</i>What we build</h4><ul>'+(m.sys.length?'<li>Connection to your '+esc(m.sys.join(', '))+'.</li>':'')+'<li>Anything beyond the standard apps. Quoted before work starts.</li></ul></div>';
  h+='<div class="dg-blk dg-k4"'+st()+'><h4><i>Setup</i>Plan and deployment</h4><ul>'+(m.plan?'<li><b>'+esc(m.plan[0])+'</b> plan, '+esc(m.plan[1])+'. <a href="/office/pricing/">Pricing →</a></li>':'<li>Plan depends on team size. <a href="/office/pricing/">Pricing →</a></li>')+'<li>'+esc(m.dep[0])+(m.dep[1]?' <a href="/deployment/">Options →</a>':'')+'</li></ul></div>';
  h+='<p class="dg-fine"'+st()+'>Automatic first match. Not a quote.</p>';
  h+='<div class="dg-cta"'+st()+'><button type="button" class="btn btn-primary" id="dgSend">Talk to our team <span aria-hidden="true">→</span></button><button type="button" class="dg-back" data-go="1">Edit</button></div>';
  out.innerHTML=h}

function summary(m){return['Areas: '+(m.hits.map(function(x){return x.d.t}).join(', ')||'none matched'),'Team size: '+(m.size||'not stated'),
  'Products: '+m.apps.map(function(a){return APPS[a][0]}).join(', '),'Systems mentioned: '+(m.sys.join(', ')||'none'),'Setup: '+(m.plan?m.plan[0]:'to confirm')+'. '+m.dep[0]].join('\n')}

root.addEventListener('click',function(e){
  var g=e.target.closest('[data-go]');if(g){go(1);txt.focus();return}
  if(e.target.closest('#dgRun')){var t=txt.value.trim();
    if(t.length<60){err.textContent='Tell us a bit more.';txt.focus();return}
    err.textContent='';micOff();go(2);result=diagnose(t);out.innerHTML='';scan.hidden=false;
    if(root.getBoundingClientRect().top<0)root.scrollIntoView({block:'start',behavior:RM?'auto':'smooth'});
    setTimeout(function(){scan.hidden=true;render(result)},RM?0:1600);return}
  if(e.target.closest('#dgSend'))openM()});

var modal=document.getElementById('dgModal'),form=document.getElementById('dgForm'),note=document.getElementById('dgNote'),last=null;
function openM(){last=document.activeElement;modal.hidden=false;document.body.classList.add('dg-lock');setTimeout(function(){form.elements.name.focus()},50)}
function closeM(){modal.hidden=true;document.body.classList.remove('dg-lock');if(last&&last.focus)last.focus()}
modal.addEventListener('click',function(e){if(e.target.closest('[data-dg-close]'))closeM()});
document.addEventListener('keydown',function(e){if(!modal.hidden&&e.key==='Escape')closeM()});
function say(t,ok){note.textContent=t;note.className='dg-note'+(ok?' ok':'')}
form.addEventListener('submit',async function(e){
  e.preventDefault();
  var n=form.elements.name,m=form.elements.email,bad=null;
  [n,m].forEach(function(i){var b=!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value.trim()));i.style.borderColor=b?'#E5484D':'';if(b&&!bad)bad=i});
  if(bad){bad.focus();say('Add your name and work email.');return}
  if(!LIVE){say('Preview: on wisedata.sg this goes to be@wisedata.sg.');return}
  var data={access_key:KEY,subject:'Wise Data: operations diagnosis',from_name:'Wise Data website',name:n.value.trim(),email:m.value.trim(),replyto:m.value.trim(),
    Company:form.elements.company.value.trim(),'Company today':txt.value.trim(),'First diagnosis':result?summary(result):'',page:location.href};
  if(form.elements.botcheck.checked)data.botcheck=true;
  var btn=form.querySelector('button[type="submit"]'),t=btn.innerHTML;btn.disabled=true;btn.textContent='Sending…';
  try{var r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data)});
    var j=await r.json().catch(function(){return{}});if(!r.ok||j.success===false)throw new Error('send failed');
    form.reset();say('Sent. We will reply by email.',true)}
  catch(_){say('Not sent. Write to be@wisedata.sg.')}
  finally{btn.disabled=false;btn.innerHTML=t}});
})();
