(function(){
var toast=document.getElementById('sdToast'),modal=document.getElementById('sdModal'),form=document.getElementById('wlForm');
if(!toast||!modal||!form)return;
var KEY='b84ed68e-46ee-4709-a0e0-4530f626387f';
var LIVE=location.protocol.indexOf('http')===0&&!/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);
/* Shown on every page load and on every switch between product pages. Nothing is stored in the browser. */
var tmr=null;
function hideToast(){toast.hidden=true;toast.classList.remove('in');clearTimeout(tmr)}
function showSoon(ms){clearTimeout(tmr);tmr=setTimeout(function(){if(modal.hidden){toast.hidden=false;toast.classList.remove('in');void toast.offsetWidth;toast.classList.add('in')}},ms)}
showSoon(2200);
addEventListener('viewchange',function(){showSoon(1600)});
document.getElementById('sdToastX').addEventListener('click',hideToast);

var last=null;
function open(kind){
  last=document.activeElement;hideToast();
  var sel=form.elements.interest;if(kind==='seed')sel.value='seed';else if(kind==='onwise')sel.value='access';
  modal.hidden=false;modal.classList.add('in');document.body.classList.add('sd-lock');
  setTimeout(function(){form.elements.name.focus()},60);
}
function close(){modal.hidden=true;modal.classList.remove('in');document.body.classList.remove('sd-lock');if(last&&last.focus)last.focus();showSoon(5000)}
document.addEventListener('click',function(e){
  var t=e.target.closest('[data-waitlist]');if(t){e.preventDefault();open(t.getAttribute('data-waitlist'));return}
  if(e.target.closest('[data-sd-close]'))close();
});
document.addEventListener('keydown',function(e){
  if(modal.hidden)return;
  if(e.key==='Escape'){close();return}
  if(e.key==='Tab'){var f=[].slice.call(modal.querySelectorAll('button,input:not(.sd-hp),select,textarea,a[href]')).filter(function(x){return!x.disabled&&x.offsetParent});
    if(!f.length)return;var a=f[0],z=f[f.length-1];
    if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}
});

var note=document.getElementById('sdNote');
function say(t,ok){note.textContent=t;note.className='sd-note'+(ok?' ok':'')}
form.addEventListener('submit',async function(e){
  e.preventDefault();e.stopImmediatePropagation();
  var n=form.elements.name,m=form.elements.email,bad=null;
  [n,m].forEach(function(i){var b=!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value.trim()));i.style.borderColor=b?'#E5484D':'';if(b&&!bad)bad=i});
  if(bad){bad.focus();say('Please add your name and a valid email.');return}
  var sel=form.elements.interest;
  var data={access_key:KEY,subject:'Wise Data waitlist: '+sel.options[sel.selectedIndex].text,from_name:'Wise Data website',
    name:n.value.trim(),email:m.value.trim(),replyto:m.value.trim(),'Interested in':sel.options[sel.selectedIndex].text,
    Company:form.elements.company.value.trim(),Message:form.elements.message.value.trim(),page:location.href};
  if(form.elements.botcheck.checked)data.botcheck=true;
  var btn=form.querySelector('button[type="submit"]'),txt=btn.textContent;
  if(!LIVE){say('Preview: on wisedata.sg this goes to be@wisedata.sg.');return}
  btn.disabled=true;btn.textContent='Sending…';
  try{
    var r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data)});
    var j=await r.json().catch(function(){return{}});
    if(!r.ok||j.success===false)throw new Error('send failed');
    form.reset();say('Thanks. You are on the list, and we will write to you first.',true);
  }catch(_){say('We could not send this just now. Please write to be@wisedata.sg.')}
  finally{btn.disabled=false;btn.textContent=txt}
},true);
})();
