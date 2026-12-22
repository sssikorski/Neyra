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
  onwise:['OnWise','Business communication for teams, agents and companies.','/onwise/']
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
var BUILD={"Contract review": ["Your playbook turned into review rules: preferred clauses, fallbacks and red lines.", "An agent that marks up each incoming draft in your template and explains every deviation.", "Routing to the responsible lawyer for approval, with a record of each decision."], "Month-end and reporting": ["Checks that match your ledgers, bank data and supporting documents line by line.", "Variance notes drafted in your reporting format, linked to the figures behind them.", "A month-end checklist showing what is done, what is waiting and who approves it."], "Client engagements": ["A per-client intake that collects and files the documents you need each period.", "First drafts of schedules and working papers in your firm's templates.", "Reviewer queues, so every draft is signed off before it reaches the client."], "Leadership briefings": ["A weekly brief assembled from each team's updates, decisions and open actions.", "Tracking on every decision, with owners and due dates.", "Delivered in your format, visible only to the people who should see it."], "Finding information": ["Your approved files organised by client, matter or department, with your access rules mirrored.", "Answers that cite the exact document and version they came from.", "Outdated and duplicate versions flagged, so people find the current one."], "Sales and proposals": ["Account briefs prepared from your past work and notes before each meeting.", "Proposal drafts in your template, using your pricing and past proposals.", "Next steps logged after each call, with owners and reminders."], "Internal requests": ["Your recurring requests mapped into clear steps with owners.", "Agents that prepare each request and stop where a person must approve.", "One view of what is open, late or blocked."], "Follow-ups": ["Meeting notes turned into actions with owners and dates.", "Reminders until each follow-up is closed.", "Client threads from email and chat in one place (OnWise)."], "Sensitive data": ["Access rules defined by role, client or matter.", "Encryption keys held on your devices, not ours.", "Alerts for leaked passwords, new devices and unusual access."]};
var BUILD_NONE=['A step-by-step map of your process, made with your team.','A split of which steps AI prepares and where a person decides.','A written scope and price before anything is built.'];
var SYS=/\b(erp|crm|api|database|portal|core banking|emr|ehr|excel|spreadsheets?|website|accounting software|accounting system|hris|ticketing)\b/ig;
var PAIN=/hours?|slow|manual|takes|lost|delay|error|mistake|bottleneck|can.?t find|scattered|by hand|repetitive|backlog|too long|waste|copy.?paste|chas/i;

var PROMPT=['I want a short, accurate description of my company\'s current operations to send to an AI workflow provider.',
'Using what you know about my work from our conversations and anything I have shared with you, write a plain-text brief of 150 to 300 words under these three headings:',
'1. Company and team: what we do, industry, number of people, the department this is about, and any rules on where our data must stay.',
'2. Where time is lost: the specific tasks, manual steps, delays or errors, with rough hours or volumes where you know them.',
'3. Goals: what we want to achieve in the next 6 to 12 months, and which process we would change first.',
'Describe how things work today, not how we would like them to be. If you do not know something, write [to confirm] instead of guessing.',
'Do not include passwords, client or employee personal data, or confidential figures.',
'Output only the brief, ready to paste.'].join('\n');

var txt=document.getElementById('dgText'),err=document.getElementById('dgErr'),out=document.getElementById('dgOut'),scan=document.getElementById('dgScan'),
    tip=document.getElementById('dgTip'),result=null;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function go(n){root.querySelectorAll('.dg-pane').forEach(function(p){p.hidden=p.getAttribute('data-step')!==String(n)});
  }

/* voice input, where the browser offers speech recognition */
var SR=window.SpeechRecognition||window.webkitSpeechRecognition,mic=document.getElementById('dgMic'),rec=null,base='';
function micOff(){if(rec){rec.onend=null;rec.stop();rec=null}mic.setAttribute('aria-pressed','false');mic.setAttribute('aria-label','Dictate')}
mic.addEventListener('click',function(){
  if(rec){micOff();return}
  if(!SR){tip.textContent='Voice input is not supported in this browser.';return}
  rec=new SR();rec.continuous=true;rec.interimResults=true;rec.lang=document.documentElement.lang||'en-US';
  base=txt.value?txt.value.replace(/\s*$/,' '):'';
  rec.onresult=function(e){var fin='',tmp='';for(var i=e.resultIndex;i<e.results.length;i++){var r=e.results[i];if(r.isFinal)fin+=r[0].transcript;else tmp+=r[0].transcript}
    if(fin){base+=fin.trim()+' '}txt.value=base+tmp};
  rec.onerror=function(e){tip.textContent=e.error==='not-allowed'?'Microphone access is blocked.':'';micOff()};
  rec.onend=function(){micOff()};
  try{rec.start();mic.setAttribute('aria-pressed','true');mic.setAttribute('aria-label','Stop dictation');tip.textContent=''}
  catch(_){micOff()}});

/* prompt for the visitor's own AI assistant */
document.getElementById('dgPrompt').addEventListener('click',async function(){
  var ok=false;try{await navigator.clipboard.writeText(window.DG_PROMPT||PROMPT);ok=true}catch(_){}
  if(!ok){var a=document.createElement('textarea');a.value=window.DG_PROMPT||PROMPT;a.setAttribute('readonly','');a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();
    try{ok=document.execCommand('copy')}catch(_){}a.remove()}
  this.querySelector('span').textContent=ok?'Copied':'Copy failed';var b=this;setTimeout(function(){b.querySelector('span').textContent='Ask your LLM, copy prompt'},2000)});

var KW=window.DG_KW;
function either(a,b,t){return a.test(t)||b.test(t)}
function teamSize(t){var m=t.match(/(\d[\d,]*)\s*(?:-|to)?\s*(?:\d+\s*)?(?:-?person|people|staff|employees|lawyers|accountants|doctors|members|fte)/i)||t.match(/team of (\d[\d,]*)/i)||t.match(KW.people);
  return m?parseInt(m[1].replace(/[.,]/g,''),10):0}
var TIERS=['Team','Business','Enterprise','Sovereign'],TIER_WHY=['up to 25 people','up to 100 people','up to 500 people','isolated deployment, by order form'];
function plan(n,t){var k=-1,why='';
  if(n){k=n<=25?0:n<=100?1:n<=500?2:3;why=k<3?TIER_WHY[k]:'over 500 people, scoped by order form'}
  if((/\b(own|private|local) (models?|llms?|gpus?)\b|\bgpu|dedicated node|on.?prem|own (server|hardware|infrastructure)/i.test(t||'')||KW.own.test(t||''))&&k<2){k=2;why='own node and private models'}
  if(either(/air.?gap|isolated|offline|no internet|sovereign|government|ministry|central bank|defen[cs]e/i,KW.iso,t||'')&&k<3){k=3;why=TIER_WHY[3]}
  return k<0?null:[TIERS[k],why]}
function deploy(t){if(either(/air.?gap|isolated|offline|no internet|no outside/i,KW.iso,t))return['Isolated deployment (Sovereign).',0];
  if(either(/on.?prem|premises|own (server|hardware|infrastructure)|in.?house|must stay|singapore/i,KW.own,t))return['On hardware you own.',0];
  return['Deployment to be chosen with you.',1]}
/* a CJK or Korean character says about as much as two or three Latin letters */
function weight(s){return s.length+(s.match(/[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/g)||[]).length}
function quotes(t){return t.split(/(?<=[.!?؟])\s+|(?<=[。！？])|\n+/).filter(function(s){return either(PAIN,KW.pain,s)&&weight(s)>20}).slice(0,2).map(function(s){s=s.trim();return s.length>240?s.slice(0,237)+'…':s})}

function diagnose(t){
  var hits=DOMAINS.map(function(d,i){var m=t.match(new RegExp(d.rx.source+'|'+KW.d[i].source,'ig'));return{d:d,n:m?m.length:0}}).filter(function(h){return h.n}).sort(function(a,b){return b.n-a.n}).slice(0,3);
  var apps=[];hits.forEach(function(h){h.d.apps.forEach(function(a){if(apps.indexOf(a)<0)apps.push(a)})});if(!hits.length)apps=['terminal','agents'];
  var sys=[];(t.match(SYS)||[]).forEach(function(s){s=s.toLowerCase();if(/^(erp|crm|api|emr|ehr|hris)$/.test(s))s=s.toUpperCase();if(sys.indexOf(s)<0)sys.push(s)});
  var n=teamSize(t);return{hits:hits,apps:apps.slice(0,5),sys:sys,size:n,plan:plan(n,t),dep:deploy(t),q:quotes(t)}}

function render(m){
  var i=0,h='';function st(){return' style="--i:'+(i++)+'"'}
  h+='<div class="dg-rh"'+st()+'><span class="hm-k">Your diagnosis</span><div class="dg-heard">'+(m.hits.length?m.hits.map(function(x){return'<span class="dg-tag">'+esc(x.d.t)+'</span>'}).join(''):'<span class="dg-tag">A process to look at closely</span>')+(m.size?'<span class="dg-tag dg-tag2">'+m.size+' '+(KW.unit[document.documentElement.lang.slice(0,2)]||'people')+'</span>':'')+'</div></div>';
  if(m.q.length)h+='<div class="dg-blk dg-k0"'+st()+'><h4>Where time is lost</h4>'+m.q.map(function(s){return'<blockquote>'+esc(s)+'</blockquote>'}).join('')+'</div>';
  h+='<div class="dg-blk dg-k2"'+st()+'><h4><i>Start here</i>What to automate</h4><ul>'+(m.hits.length?m.hits.map(function(x){return'<li><b>'+esc(x.d.t)+'.</b> '+esc(x.d.wf)+' <a href="'+x.d.link[1]+'">'+esc(x.d.link[0])+'</a></li>'}).join(''):'<li>No standard match yet. Send it to us and we will tell you if it fits.</li>')+'</ul></div>';
  h+='<div class="dg-blk dg-k1"'+st()+'><h4><i>Ready now</i>What runs today</h4><div class="dg-apps">'+m.apps.map(function(a){var p=APPS[a];return'<a class="dg-app" href="'+p[2]+'"><b>'+esc(p[0])+'</b><span>'+esc(p[1])+'</span></a>'}).join('')+'</div></div>';
  var bl=m.hits.length?m.hits.slice(0,2):[];
  h+='<div class="dg-blk dg-k3"'+st()+'><h4><i>Custom</i>What we would build for you</h4>'+(bl.length?bl.map(function(x){return'<p class="dg-sub">'+esc(x.d.t)+'</p><ul>'+BUILD[x.d.t].map(function(l){return'<li>'+esc(l)+'</li>'}).join('')+'</ul>'}).join(''):'<ul>'+BUILD_NONE.map(function(l){return'<li>'+esc(l)+'</li>'}).join('')+'</ul>')+(m.sys.length?'<p class="dg-sub">Your systems</p><ul><li>Connection to your '+esc(m.sys.join(', '))+', reviewed in discovery.</li></ul>':'')+'<p class="dg-scope">Proposed scope. We confirm it with you and quote it before any work starts.</p></div>';
  h+='<div class="dg-blk dg-k4"'+st()+'><h4><i>Setup</i>Plan and deployment</h4><ul>'+(m.plan?'<li><b>'+esc(m.plan[0])+'</b> plan, '+esc(m.plan[1])+'. '+PLINK()+'</li>':'<li>Plan depends on team size. '+PLINK()+'</li>')+'<li>'+esc(m.dep[0])+(m.dep[1]?' <a href="/deployment/">Options →</a>':'')+'</li></ul></div>';
  h+='<p class="dg-fine"'+st()+'>Automatic first match. Not a quote.</p>';
  h+='<div class="dg-cta"'+st()+'><button type="button" class="btn btn-primary" id="dgSend">Talk to our team <span aria-hidden="true">→</span></button><button type="button" class="dg-back" data-go="1">Edit</button></div>';
  out.innerHTML=h;
  if(window.apsPickPlan&&m.plan)window.apsPickPlan(m.plan[0])}
function PLINK(){return window.apsPickPlan?'<a href="#plans">See the plan →</a>':'<a href="/apps/">Plans and prices →</a>'}

function summary(m){return['Areas: '+(m.hits.map(function(x){return x.d.t}).join(', ')||'none matched'),'Team size: '+(m.size||'not stated'),
  'Products: '+m.apps.map(function(a){return APPS[a][0]}).join(', '),'Systems mentioned: '+(m.sys.join(', ')||'none'),'Setup: '+(m.plan?m.plan[0]:'to confirm')+'. '+m.dep[0]].join('\n')}

root.addEventListener('click',function(e){
  var g=e.target.closest('[data-go]');if(g){go(1);txt.focus();return}
  if(e.target.closest('#dgRun')){var t=txt.value.trim();
    if(weight(t)<60){err.textContent='Tell us a bit more.';txt.focus();return}
    err.textContent='';micOff();go(2);result=diagnose(t);out.innerHTML='';scan.hidden=false;
    txt.blur();if(root.getBoundingClientRect().top<0)root.scrollIntoView({block:'start'});
    setTimeout(function(){scan.hidden=true;render(result)},RM?0:1600);return}
  if(e.target.closest('#dgSend'))toForm()});

/* hand over to the contact form at the bottom of the page, with the description and diagnosis filled in */
function toForm(){
  if(window.apsOrder){window.apsOrder(document.getElementById('dgRun'),{title:'Discuss your use case',usecase:txt.value.trim(),summary:result?summary(result):''});return}
  var biz=document.getElementById('tabBiz');if(biz)biz.click();
  var msg=document.getElementById('hmMsg'),dest=document.getElementById('hmForm')||document.getElementById('h-contact');
  if(msg)msg.value=txt.value.trim()+(result?'\n\nFirst diagnosis\n'+summary(result):'');
  if(dest)dest.scrollIntoView({block:'center'});
  var f=document.querySelector('#hmForm input');if(f&&matchMedia('(pointer: fine)').matches)setTimeout(function(){f.focus({preventScroll:true})},50)}
})();
