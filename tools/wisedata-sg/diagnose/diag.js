/* Workflow check on the home page: describe, three questions, first match. The match is computed in the browser
   from the product catalogue below; nothing is sent until the visitor submits the short form. */
(function(){
var root=document.getElementById('dg');if(!root)return;
var KEY='b84ed68e-46ee-4709-a0e0-4530f626387f';
var LIVE=location.protocol.indexOf('http')===0&&!/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);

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
  {t:'Contracts and legal review',rx:/contract|clause|\bnda\b|legal|lawyer|playbook|agreement|lease|litigation|terms|redline/i,
   apps:['terminal','docs','agents','sign'],wf:'First-pass review against your playbook, with deviations flagged for a lawyer to approve.',link:['Law firms','/office/for/law-firms/']},
  {t:'Finance and reporting',rx:/reconcil|invoice|month.?end|variance|ledger|payable|receivable|budget|forecast|financ|audit|\btax|bookkeep|expense|management report|close/i,
   apps:['terminal','docs','agents'],wf:'Reconciliations, variance notes and report drafts prepared from approved records, then reviewed by your team.',link:['Finance teams','/office/for/finance/']},
  {t:'Accounting practice',rx:/accounting firm|our clients.{0,20}(books|accounts)|bookkeeping clients|client accounts/i,
   apps:['terminal','docs','drive'],wf:'Client documents gathered and first drafts prepared per engagement, with a reviewer sign-off.',link:['Accounting firms','/office/for/accounting/']},
  {t:'Leadership briefings',rx:/board|briefing|leadership|\bceo\b|executive|decision|weekly update|status report|management/i,
   apps:['terminal','docs','meet'],wf:'One briefing with updates, decisions and open actions, assembled for leadership review.',link:['Executives','/office/for/executives/']},
  {t:'Company knowledge',rx:/find|search|scattered|knowledge|polic|procedure|\bsop|onboarding|archive|version|where is|files|documents|records/i,
   apps:['gd','terminal','drive'],wf:'Approved files and records made searchable, with answers that point back to the source.',link:['Ghostdrive Enterprise','/ghostdrive/']},
  {t:'Sales and client work',rx:/sales|deal|lead|proposal|\bcrm\b|pipeline|account research|\brfp|tender|quote|prospect/i,
   apps:['terminal','docs','agents','sign'],wf:'Account research, deal context and proposal drafts brought together around each opportunity.',link:['Team workflows','/office/#teams']},
  {t:'Operations and requests',rx:/request|approv|procure|purchase|\bhr\b|leave|hiring|recruit|ticket|vendor|supplier|logistic|invent|process/i,
   apps:['agents','city','terminal'],wf:'Repeatable requests turned into tracked steps with clear owners and approval points.',link:['Team workflows','/office/#teams']},
  {t:'Follow-ups and coordination',rx:/follow.?up|meeting|minutes|inbox|email|chat|message|call|coordinat|next steps/i,
   apps:['meet','terminal','onwise'],wf:'Meeting notes and next steps captured and assigned, so follow-ups stay visible.',link:['OnWise','/onwise/']},
  {t:'Sensitive data',rx:/confidential|sensitive|privacy|\bpdpa|gdpr|secur|password|leak|patient|medical|clinic|personal data/i,
   apps:['drive','vault','radar'],wf:'Access, encryption and alerts set up for the data you name as sensitive.',link:['Healthcare','/office/for/healthcare/']}
];
var SYS=/\b(erp|crm|api|database|portal|core banking|emr|ehr|excel|spreadsheet|website|accounting software|accounting system|hris|ticketing)\b/ig;
var PLAN={s:['Team','up to 25 people'],m:['Business','up to 100 people'],l:['Enterprise','up to 500 people, own node and private models'],xl:['Enterprise or Sovereign','scoped by order form']};
var DATA={own:'Deployed on hardware your company owns.',iso:'An isolated deployment is scoped as Sovereign.',flex:'We recommend a deployment pattern in the first conversation.',ns:'We help you choose. See the deployment patterns.'};
var WHEN={q:'This quarter',h:'Within six months',x:'Exploring'};

var ans={},result=null,txt=document.getElementById('dgText'),err=document.getElementById('dgErr'),out=document.getElementById('dgOut'),scan=document.getElementById('dgScan');
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function go(n){root.querySelectorAll('.dg-pane').forEach(function(p){p.hidden=p.getAttribute('data-step')!==String(n)});
  root.querySelectorAll('.dg-steps span').forEach(function(s,i){s.classList.toggle('dg-on',i<n)})}

function match(text){
  var hits=DOMAINS.map(function(d){var m=text.match(new RegExp(d.rx.source,'ig'));return{d:d,n:m?m.length:0}}).filter(function(h){return h.n}).sort(function(a,b){return b.n-a.n}).slice(0,3);
  var apps=[];hits.forEach(function(h){h.d.apps.forEach(function(a){if(apps.indexOf(a)<0)apps.push(a)})});
  if(!hits.length)apps=['terminal','agents'];
  var sys=[];(text.match(SYS)||[]).forEach(function(s){s=s.toLowerCase();if(/^(erp|crm|api|emr|ehr|hris)$/.test(s))s=s.toUpperCase();if(sys.indexOf(s)<0)sys.push(s)});
  return{hits:hits,apps:apps.slice(0,5),sys:sys}}

function render(m){
  var i=0,h='';function st(){return' style="--i:'+(i++)+'"'}
  h+='<div class="dg-heard"'+st()+'><b>We heard</b>'+(m.hits.length?m.hits.map(function(x){return'<span class="dg-tag">'+esc(x.d.t)+'</span>'}).join(''):'<span class="dg-tag">A process we should read closely</span>')+'</div>';
  h+='<div class="dg-blk dg-k1"'+st()+'><h4><i>Fits today</i>Products you can start with</h4><div class="dg-apps">'+m.apps.map(function(a){var p=APPS[a];return'<a class="dg-app" href="'+p[2]+'"><b>'+esc(p[0])+'</b><span>'+esc(p[1])+'</span></a>'}).join('')+'</div></div>';
  h+='<div class="dg-blk dg-k2"'+st()+'><h4><i>Configured</i>Set up around your work</h4><ul>'+(m.hits.length?m.hits.map(function(x){return'<li>'+esc(x.d.wf)+' <a href="'+x.d.link[1]+'">'+esc(x.d.link[0])+' →</a></li>'}).join(''):'<li>Your description does not match a standard workflow yet. That is common. Our team reads it and suggests what to configure.</li>')+'</ul></div>';
  h+='<div class="dg-blk dg-k3"'+st()+'><h4><i>Scoped</i>Custom pieces, quoted before work starts</h4><ul>'+(m.sys.length?'<li>Connecting to your '+esc(m.sys.join(', '))+' is scoped in discovery. We do not assume a ready-made connector.</li>':'')+'<li>Anything beyond the standard apps is scoped and quoted first, then built only if you agree.</li></ul></div>';
  var p=PLAN[ans.size],d=DATA[ans.data];
  h+='<div class="dg-blk dg-k4"'+st()+'><h4><i>Indicative</i>Setup to discuss</h4><ul>'+(p?'<li>Plan: <b>'+esc(p[0])+'</b>, '+esc(p[1])+'. <a href="/office/pricing/">Pricing →</a></li>':'<li>Plan depends on team size. <a href="/office/pricing/">Pricing →</a></li>')+(d?'<li>'+esc(d)+(ans.data==='ns'||ans.data==='flex'?' <a href="/deployment/">Deployment →</a>':'')+'</li>':'')+'</ul></div>';
  h+='<p class="dg-fine"'+st()+'>Matched automatically against our product catalogue. This is a first match, not a quote or a promise of results. A person on our team reads every request.</p>';
  h+='<div class="dg-cta"'+st()+'><button type="button" class="btn btn-primary" id="dgSend">Send this to our team <span aria-hidden="true">→</span></button><button type="button" class="dg-back" data-go="1">Edit my description</button></div>';
  out.innerHTML=h}

function summary(){
  var m=result||{hits:[],apps:[],sys:[]};
  return['Areas: '+(m.hits.map(function(x){return x.d.t}).join(', ')||'none matched'),
    'Fits today: '+m.apps.map(function(a){return APPS[a][0]}).join(', '),
    'Systems mentioned: '+(m.sys.join(', ')||'none')].join('\n')}

root.addEventListener('click',function(e){
  var ex=e.target.closest('[data-ex]');if(ex){txt.value=ex.getAttribute('data-ex');txt.focus();err.textContent='';return}
  var o=e.target.closest('.dg-opts button');if(o){var q=o.parentNode.getAttribute('data-q');ans[q]=o.getAttribute('data-v');
    o.parentNode.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',String(b===o))});return}
  var g=e.target.closest('[data-go]');if(g){go(+g.getAttribute('data-go'));if(g.getAttribute('data-go')==='1')txt.focus();return}
  if(e.target.closest('#dgNext')){if(txt.value.trim().length<15){err.textContent='Add a sentence or two about the work.';txt.focus();return}err.textContent='';go(2);return}
  if(e.target.closest('#dgRun')){go(3);if(root.getBoundingClientRect().top<0)root.scrollIntoView({block:'start',behavior:RM?'auto':'smooth'});result=match(txt.value);out.innerHTML='';scan.hidden=false;
    setTimeout(function(){scan.hidden=true;render(result)},RM?0:1500);return}
  if(e.target.closest('#dgSend'))openM()});
document.querySelectorAll('.dg-opts button').forEach(function(b){b.setAttribute('aria-pressed','false')});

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
  if(bad){bad.focus();say('Please add your name and a valid work email.');return}
  if(!LIVE){say('Preview: on wisedata.sg this goes to be@wisedata.sg.');return}
  var data={access_key:KEY,subject:'Wise Data: workflow check',from_name:'Wise Data website',name:n.value.trim(),email:m.value.trim(),replyto:m.value.trim(),
    Company:form.elements.company.value.trim(),'Task described':txt.value.trim(),'Team size':(PLAN[ans.size]||['not given'])[0],
    'Data location':ans.data||'not given','Start':WHEN[ans.when]||'not given','First match':summary(),page:location.href};
  if(form.elements.botcheck.checked)data.botcheck=true;
  var btn=form.querySelector('button[type="submit"]'),t=btn.innerHTML;btn.disabled=true;btn.textContent='Sending…';
  try{var r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data)});
    var j=await r.json().catch(function(){return{}});if(!r.ok||j.success===false)throw new Error('send failed');
    form.reset();say('Thanks. We have your request and will reply by email.',true)}
  catch(_){say('We could not send this just now. Please write to be@wisedata.sg.')}
  finally{btn.disabled=false;btn.innerHTML=t}});
})();
