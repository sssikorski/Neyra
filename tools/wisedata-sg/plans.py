"""The Wise Office plans and order form, laid out like onwise.ai/office, in the Wise Data look.
One block shared by the Apps page, the Wise Office page and the pricing page.
Prices are written in US$; apply_currency.py turns them into S$ with a switch."""
import base64
import os
import re
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
FORM_KEY = re.search(r"KEY='([0-9a-f-]+)'", open(os.path.join(HERE, 'seed', 'seed.js'), encoding='utf8').read()).group(1)
ICON = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(HERE, 'wise-office-icon.webp'), 'rb').read()).decode()

PLANS = [
    {'name': 'Team', 'out': 'Your day back.', 'price': 'US$39', 'unit': 'per person a month',
     'bill': ('Billed yearly, or', 'US$49', 'month to month'), 'fit': '10 to 50 people',
     'facts': ['For 10 to 50 people', 'All apps and agents', 'OnWise for each person'],
     'sum': ('10 people, a month', 'US$390'), 'setup': 'US$1,500',
     'do': ['Your company and roles', 'Your AI departments', 'OnWise for each person']},
    {'name': 'Business', 'out': 'AI that works your way.', 'price': 'US$49', 'unit': 'per person a month', 'main': True,
     'bill': ('Billed yearly',), 'fit': '25 people and up',
     'facts': ['For 25 people and up', 'Agents that follow your workflows', 'Approval rules for each team', 'Can run on your own node'],
     'sum': ('25 people, a month', 'US$1,225'), 'setup': 'US$4,900',
     'do': ['Your company, roles and AI departments', 'Your first workflow, with agents set up around it', 'Approval rules for each team', 'Your own node']},
    {'name': 'Enterprise', 'out': 'Full control.', 'price': 'US$5,900', 'from': 'from', 'unit': 'a month for the company',
     'bill': ('Billed yearly, by order form',), 'fit': '100 people and up',
     'facts': ['For 100 people and up', 'Your own nodes and AI models', 'Set up with your IT team', 'Own terms and DPA'],
     'sum': ('Company price', 'By order form'), 'setup': '',
     'do': ['Your own nodes and AI models', 'Setup together with your IT team', 'Files moved, approval rules set, teams trained']},
]

# Public US list prices per person a month, paid yearly, December 2026. They stay in US dollars.
OTHERS = [('Microsoft 365 with Copilot', 'US$23.50'), ('Slack Business+', 'US$15'), ('ChatGPT Business', 'US$20')]
OTHERS_SUM = 'US$58.50'

CSS = """
.wz{margin-top:8px;text-align:start}
.wz *{box-sizing:border-box}
.wz-head{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-end;justify-content:space-between}
.wz-head>div:first-child{max-width:40rem}
.wz-eye{margin:0;font-size:14px;font-weight:500;color:var(--muted)}
.wz-h{margin:10px 0 0;font:600 clamp(28px,4.4vw,44px)/1.12 var(--f-display);letter-spacing:-.04em;color:var(--fg)}
.wz-lead{margin:14px 0 0;font-size:clamp(16px,1.5vw,19px);line-height:1.5;color:var(--muted)}
.wz-head .cur-tg{margin:0}
.wz-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px;align-items:stretch}
.wz-card{display:flex;flex-direction:column;min-width:0;padding:30px;border-radius:32px;background:#0D111F;box-shadow:inset 0 0 0 1px var(--line)}
.wz-card.wz-main{background:radial-gradient(100% 70% at 100% 0,#2C55F0 0,rgba(44,85,240,0) 70%),#111729;box-shadow:inset 0 0 0 1px rgba(123,151,255,.45),0 30px 70px -36px rgba(44,85,240,.9)}
.wz-name{display:flex;justify-content:space-between;align-items:center;gap:10px;min-height:28px;margin:0;font-size:16px;font-weight:600;color:var(--blue-hi)}
.wz-main .wz-name{color:#fff}
.wz-tag{padding:5px 11px;border-radius:99px;background:#fff;color:#0a0b0f;font-size:12px;font-weight:700}
.wz-out{margin:8px 0 0;font:600 1.6rem/1.1 var(--f-display);letter-spacing:-.04em;color:var(--fg)}
.wz-price{margin:26px 0 0;font:600 clamp(2.7rem,4.6vw,4rem)/1 var(--f-display);letter-spacing:-.055em;white-space:nowrap;color:var(--fg)}
.wz-price small{font-size:17px;letter-spacing:-.01em}
.wz-unit{margin:8px 0 0;font-size:16px;font-weight:600;color:var(--fg)}
.wz-bill{margin:2px 0 0;font-size:14px;color:var(--muted)}
.wz-card .btn{width:100%;justify-content:center;margin-top:20px;border-radius:28px;min-height:50px}
.wz-main .btn-primary{background:#fff;color:#0a0b0f}
.wz-facts{list-style:none;display:grid;gap:11px;margin:24px 0 0;padding:0;font-size:16px;line-height:1.4;color:var(--fg)}
.wz-facts li{display:flex;gap:10px}
.wz-facts svg{flex:none;width:16px;height:16px;margin-top:3px}
.wz-facts circle{fill:rgba(123,151,255,.18)}
.wz-facts path{fill:none;stroke:var(--blue-hi);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.wz-main .wz-facts circle{fill:rgba(255,255,255,.18)}
.wz-main .wz-facts path{stroke:#fff}
.wz-sum{margin:0;padding-top:24px;font-size:15px}
.wz-facts+.wz-sum{margin-top:auto}
.wz-sum div{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-top:1px solid var(--line-strong)}
.wz-sum dt{color:var(--muted)}
.wz-sum dd{margin:0;font-weight:600;white-space:nowrap;color:var(--fg)}
.wz-more{border-top:1px solid var(--line-strong)}
.wz-more summary{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:56px;padding-top:10px;cursor:pointer;list-style:none;font-size:15px;color:var(--fg)}
.wz-more summary::-webkit-details-marker{display:none}
.wz-more summary b{display:block;font-weight:600}
.wz-more summary small{display:block;font-size:13.5px;color:var(--muted)}
.wz-more summary i{flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:99px;background:rgba(255,255,255,.08);font-style:normal;font-size:20px;line-height:1;transition:transform .2s}
.wz-more[open] summary i{transform:rotate(45deg)}
.wz-more .wz-sum{padding-top:10px}
.wz-why{display:inline-flex;align-items:center;gap:7px;padding:0;border:0;background:none;color:inherit;font:inherit;text-align:start;cursor:pointer}
.wz-why::after{content:"i";display:grid;place-items:center;width:16px;height:16px;border-radius:99px;border:1.5px solid currentColor;font-size:10px;font-weight:700}
.wz-pop{width:min(460px,calc(100vw - 24px));padding:28px;border:1px solid var(--line-strong);border-radius:28px;background:#0D111F;color:var(--fg)}
.wz-pop::backdrop{background:rgba(2,3,8,.7)}
.wz-pop .wz-opt{margin:0;font-size:13px;font-weight:700;color:var(--blue-hi)}
.wz-pop h3{margin:6px 0 0;font:600 24px/1.15 var(--f-display)}
.wz-pop .wz-amt{margin:12px 0 0;font:600 22px/1.3 var(--f-display)}
.wz-pop p{margin:12px 0 0;font-size:15px;line-height:1.5;color:var(--muted)}
.wz-pop b.wz-k{display:block;margin-top:18px;font-size:14px}
.wz-pop ul{margin:8px 0 0;padding-inline-start:18px;display:grid;gap:6px;font-size:15px}
.wz-pop .btn{width:100%;justify-content:center;margin-top:22px}
.wz-bank{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;margin-top:16px;padding:20px 26px;border-radius:24px;background:#0D111F;box-shadow:inset 0 0 0 1px var(--line)}
.wz-bank p{margin:0;font-size:16px;color:var(--fg)}
.wz-bank div{display:flex;flex-wrap:wrap;gap:8px}
.wz-pill{min-height:38px;padding:0 16px;border-radius:99px;border:1px solid var(--line-strong);background:none;color:var(--fg);font:600 14px/1 var(--f-body);cursor:pointer}
.wz-note{margin:20px 0 0;font-size:13px;line-height:1.5;color:var(--dim)}
.wz-cmp{display:grid;grid-template-columns:1.2fr 1fr;gap:16px;margin-top:56px}
.wz-box{padding:32px;border-radius:32px;background:#0D111F;box-shadow:inset 0 0 0 1px var(--line)}
.wz-box h3{margin:0 0 14px;font:600 22px/1.2 var(--f-display);color:var(--fg)}
.wz-box dl{margin:0}
.wz-box dl div{display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding:12px 0;border-top:1px solid var(--line)}
.wz-box dl div:first-child{border-top:0}
.wz-box dt{color:var(--muted)}
.wz-box dd{margin:0;font-weight:600;white-space:nowrap;color:var(--fg)}
.wz-box .wz-total dd{font:600 32px/1 var(--f-display);letter-spacing:-.03em}
.wz-big{margin:0;font:600 clamp(3.4rem,7vw,5.5rem)/1 var(--f-display);letter-spacing:-.055em;color:var(--blue-hi)}
.wz-box p{margin:8px 0 0;color:var(--muted)}
.wz-box .wz-unit{color:var(--fg)}
.wz-box .wz-big{margin:0;color:var(--blue-hi)}
.wz-order{max-width:760px;margin:88px auto 0;scroll-margin-top:90px}
.wz-ohead{text-align:center}
.wz .wz-ohead .wz-h{max-width:none;margin-inline:auto;text-align:center}
.wz-ohead img{width:56px;height:56px;margin:0 auto 18px;display:block}
.wz-ohead .wz-lead{max-width:34rem;margin-inline:auto}
.wz .wz-form{display:grid;gap:18px;grid-template-columns:minmax(0,1fr);max-width:none;margin:36px 0 0;padding:36px;border:0;border-radius:32px;background:#0D111F;box-shadow:inset 0 0 0 1px var(--line);backdrop-filter:none}
.wz fieldset{min-width:0;margin:0;padding:0;border:0}
.wz legend,.wz-form label.wz-l>span{display:block;margin-bottom:6px;padding:0;font-size:14px;font-weight:600;color:var(--fg)}
.wz-form label.wz-l{display:block;margin:0;min-width:0}
.wz-form label.wz-l em{font-style:normal;font-weight:400;color:var(--muted)}
.wz-aud{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;padding:5px;border-radius:22px;background:rgba(255,255,255,.06)}
.wz-aud label,.wz-pl{position:relative;display:block;margin:0;cursor:pointer}
.wz-aud input,.wz-pl input{position:absolute;opacity:0;pointer-events:none}
.wz-aud span{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 6px;border-radius:17px;font-size:14.5px;font-weight:600;color:var(--muted);text-align:center}
.wz-aud input:checked+span{background:#fff;color:#0a0b0f}
.wz-aud input:focus-visible+span,.wz-pl input:focus-visible+span{outline:2px solid var(--blue-hi);outline-offset:2px}
.wz-pls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.wz-pl>span{display:grid;gap:6px;align-content:start;height:100%;padding:14px;border-radius:16px;background:rgba(255,255,255,.05);box-shadow:inset 0 0 0 1px transparent;font-size:13px;line-height:1.4;color:var(--muted)}
.wz-pl b{font-size:16px;color:var(--fg)}
.wz-pl input:checked+span{box-shadow:inset 0 0 0 2px var(--blue-hi);background:rgba(44,85,240,.12)}
.wz-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 16px}
.wz .wz-form .wz-field{width:100%;min-width:0;min-height:48px;margin:0;padding:12px 16px;border:0;border-radius:16px;background:#05070D;box-shadow:inset 0 0 0 1px var(--line-strong);color:var(--fg);font:400 16px/1.45 var(--f-body)}
.wz .wz-form textarea.wz-field{min-height:104px;resize:vertical}
.wz .wz-form .wz-field:focus{outline:none;box-shadow:inset 0 0 0 2px var(--blue-hi)}
.wz .wz-form .wz-field[aria-invalid="true"]{box-shadow:inset 0 0 0 2px #E5484D}
.wz-iso{margin:0;padding:14px 16px;border-radius:16px;background:rgba(44,85,240,.12);font-size:14.5px;color:var(--muted)}
.wz-iso b{display:block;color:var(--fg)}
.wz-group{display:grid;gap:18px}
.wz-group[hidden]{display:none}
.wz-hp{position:absolute!important;width:1px;height:1px;opacity:0;clip-path:inset(50%);pointer-events:none}
.wz-send{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.wz-send p{margin:0;font-size:13px;color:var(--muted)}
.wz-send a,.wz-q a{color:var(--blue-hi);text-decoration:underline}
.wz-send .btn{border-radius:28px}
.wz-say{margin:0;font-size:14px;font-weight:600;color:#FF8A8E}
.wz-say:empty{display:none}
.wz-say.ok{color:#5FE0A0}
.wz-q{margin:20px 0 0;text-align:center;font-size:13px;color:var(--muted)}
.wz-card.wz-hit{outline:2px solid var(--blue-hi);outline-offset:3px}
@media (max-width:900px){.wz-grid,.wz-cmp{grid-template-columns:minmax(0,1fr)}.wz-card{padding:26px}}
@media (max-width:600px){.wz .wz-form{padding:22px}.wz-two,.wz-pls{grid-template-columns:minmax(0,1fr)}.wz-aud span{font-size:13px}.wz-box{padding:24px}}
"""

JS = """(function(){
function root(){return document.querySelector('.wz')}
function form(){return document.querySelector('.wz-form')}
var suggested='';
function audience(v){var f=form();if(!f)return;var r=f.querySelector('input[name="audience"][value="'+v+'"]');if(r)r.checked=true;
f.querySelectorAll('.wz-group').forEach(function(g){var on=g.getAttribute('data-for')===v;g.hidden=!on;g.querySelectorAll('input,select,textarea').forEach(function(i){i.disabled=!on})});
var b=f.querySelector('button[type="submit"]');b.querySelector('.wz-b-order').hidden=v!=='company';b.querySelector('.wz-b-talk').hidden=v==='company'}
window.wzOrder=function(o){o=o||{};var f=form();if(!f)return;audience(o.audience||'company');
if(o.plan){var r=f.querySelector('input[name="plan"][value="'+o.plan+'"]');if(r)r.checked=true}
var g=f.querySelector('.wz-group:not([hidden])');
if(o.usecase&&g.querySelector('textarea'))g.querySelector('textarea').value=o.usecase;
if(o.people&&g.querySelector('[name="people"]'))g.querySelector('[name="people"]').value=o.people;
suggested=o.summary||'';
document.getElementById('order').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})};
document.addEventListener('click',function(ev){var t=ev.target.closest('[data-wz-plan],[data-wz-aud],[data-wz-pop],[data-wz-close]');if(!t)return;
if(t.hasAttribute('data-wz-plan'))window.wzOrder({plan:t.getAttribute('data-wz-plan')});
else if(t.hasAttribute('data-wz-aud'))window.wzOrder({audience:t.getAttribute('data-wz-aud')});
else if(t.hasAttribute('data-wz-pop'))document.getElementById(t.getAttribute('data-wz-pop')).showModal();
else t.closest('dialog').close()});
document.addEventListener('change',function(ev){if(ev.target.name==='audience'&&ev.target.closest('.wz-form'))audience(ev.target.value)});
document.addEventListener('submit',function(ev){var f=ev.target.closest('.wz-form');if(!f)return;ev.preventDefault();
var note=f.querySelector('.wz-say'),bad=null;function say(t,ok){note.textContent=t;note.className='wz-say'+(ok?' ok':'')}
var g=f.querySelector('.wz-group:not([hidden])');
g.querySelectorAll('[required]').forEach(function(i){var b=!i.value.trim()||(i.type==='email'&&!/^\\S+@\\S+\\.\\S+$/.test(i.value.trim()));i.setAttribute('aria-invalid',String(b));if(b&&!bad)bad=i});
if(bad){bad.focus();say('Please fill in the marked fields with a valid work email.');return}
var aud=f.querySelector('input[name="audience"]:checked').value,p=f.querySelector('input[name="plan"]:checked');
var label='Wise Office '+(aud==='company'?(p?p.value:''):'for '+aud);
var data={access_key:f.getAttribute('data-key'),subject:'Wise Store order: '+label,from_name:'Wise Store',Order:label,page:location.href};
g.querySelectorAll('input:not([type="radio"]),select,textarea').forEach(function(i){data[i.name]=i.value.trim()});
data.replyto=data.email;if(suggested)data['Suggested setup']=suggested;if(f.elements.botcheck.checked)data.botcheck=true;
if(location.protocol.indexOf('http')!==0||/claude\\.ai|claudeusercontent|anthropic|localhost|127\\.0\\.0\\.1/.test(location.hostname)){say('Preview: on wisedata.sg this order goes to be@wisedata.sg.',true);return}
var btn=f.querySelector('button[type="submit"]');btn.disabled=true;
fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data)})
.then(function(r){return r.json().catch(function(){return{}}).then(function(j){if(!r.ok||j.success===false)throw new Error('send failed')})})
.then(function(){f.reset();audience('company');say('Thanks. We will reply from be@wisedata.sg.',true)})
.catch(function(){say('We could not send this just now. Please write to be@wisedata.sg.')})
.then(function(){btn.disabled=false})});
})();"""

CURRENCY = ('<div class="cur-tg" role="group" aria-label="Currency"><button type="button" data-cur="sgd" aria-pressed="true">S$ SGD</button>'
            '<button type="button" data-cur="usd" aria-pressed="false">US$ USD</button></div>')
TICK = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8"/><path d="M4.8 8.2l2.1 2.1 4.3-4.5"/></svg>'


def _card(p: dict) -> str:
    n = p['name']
    key = n.lower()
    bill = ' '.join('<span>%s</span>' % e(x) for x in p['bill'])
    first = '<small>%s </small>' % e(p['from']) if p.get('from') else ''
    setup = e(p['setup']) if p['setup'] else 'Quoted'
    return (
        '<article class="wz-card{main}" data-plan="{n}"><p class="wz-name"><span>&#8288;{n}</span>{tag}</p><h3 class="wz-out">{out}</h3>'
        '<p class="wz-price">{first}{price}</p><p class="wz-unit">{unit}</p><p class="wz-bill">{bill}</p>'
        '<button type="button" class="btn {btn}" data-wz-plan="{n}">Get {n}</button>'
        '<ul class="wz-facts">{facts}</ul><dl class="wz-sum"><div><dt>{sl}</dt><dd>{sv}</dd></div></dl>'
        '<details class="wz-more"><summary><span><b>Optional extras</b><small>Setup and hardware</small></span><i aria-hidden="true">+</i></summary>'
        '<dl class="wz-sum"><div><dt><button type="button" class="wz-why" data-wz-pop="wz-pop-{key}" aria-haspopup="dialog">One-time setup</button></dt><dd>{setup}</dd></div>'
        '<div><dt><button type="button" class="wz-why" data-wz-pop="wz-pop-hw" aria-haspopup="dialog">NVIDIA DGX Spark</button></dt><dd>Quoted</dd></div></dl></details></article>'
    ).format(main=' wz-main' if p.get('main') else '', n=e(n), tag='<span class="wz-tag">Recommended</span>' if p.get('main') else '',
             out=e(p['out']), first=first, price=e(p['price']), unit=e(p['unit']), bill=bill,
             btn='btn-primary' if p.get('main') else 'btn-ghost', facts=''.join('<li>%s<span>%s</span></li>' % (TICK, e(x)) for x in p['facts']),
             sl=e(p['sum'][0]), sv=e(p['sum'][1]), key=key, setup=setup)


def _pop(pid: str, title: str, amount: str, text: str, head: str, items: list, foot: str) -> str:
    return ('<dialog class="wz-pop" id="%s"><p class="wz-opt">Optional</p><h3>%s</h3>%s<p>%s</p><b class="wz-k">%s</b><ul>%s</ul><p>%s</p>'
            '<button type="button" class="btn btn-primary" data-wz-close>Got it</button></dialog>') % (
        pid, e(title), '<p class="wz-amt">%s</p>' % e(amount) if amount else '', e(text), e(head),
        ''.join('<li>%s</li>' % e(x) for x in items), e(foot))


def _pops() -> str:
    out = [_pop('wz-pop-' + p['name'].lower(), 'One-time setup', p['setup'] or 'Priced for your company, in the order form.',
                'Optional. If you want us to do it, our team sets up your office before your people start. You pay for it once, separately from the monthly price.',
                'What we do', p['do'], 'Not included: hardware and outside AI providers you connect. You see their cost before you commit.')
           for p in PLANS]
    out.append(_pop('wz-pop-hw', 'NVIDIA DGX Spark', '', 'Optional. A compact AI computer that stands in your office and belongs to your company.',
                    'Why add it', ['AI models run on your own machine', 'Prompts and files stay in-house'],
                    'Priced separately. You see the cost before you commit.'))
    return ''.join(out)


def _compare() -> str:
    rows = ''.join('<div><dt>%s</dt><dd><span data-nocur>%s</span></dd></div>' % (e(a), e(b)) for a, b in OTHERS)
    return ('<div class="wz-cmp"><div class="wz-box"><h3>Bought one by one</h3><dl>%s<div class="wz-total"><dt>Per person a month</dt><dd><span data-nocur>%s</span></dd></div></dl></div>'
            '<div class="wz-box"><h3>Wise Office</h3><p class="wz-big" data-nocur>US$39</p><p class="wz-unit">per person a month</p><p>Office, agents and OnWise, in one place.</p></div></div>'
            '<p class="wz-note">Public US list prices per person, paid yearly, December 2026: Microsoft 365 Business Standard with Copilot Business, Slack Business+, ChatGPT Business Standard seat. '
            'Features differ. Names are trademarks of their owners. Wise Office Team, from 10 people, optional setup and hardware not included.</p>') % (rows, e(OTHERS_SUM))


def _field(label: str, name: str, attrs: str = '', optional: bool = False) -> str:
    opt = ' <em>(optional)</em>' if optional else ''
    req = '' if optional else ' required'
    return '<label class="wz-l"><span>%s%s</span><input class="wz-field" name="%s"%s %s></label>' % (e(label), opt, name, req, attrs)


def _area(label: str, name: str, placeholder: str, optional: bool = False) -> str:
    opt = ' <em>(optional)</em>' if optional else ''
    return '<label class="wz-l"><span>%s%s</span><textarea class="wz-field" name="%s" maxlength="2000" placeholder="%s"%s></textarea></label>' % (
        e(label), opt, name, e(placeholder), '' if optional else ' required')


def _select(label: str, name: str, options: list) -> str:
    return '<label class="wz-l"><span>%s</span><select class="wz-field" name="%s" required><option value="">Choose</option>%s</select></label>' % (
        e(label), name, ''.join('<option>%s</option>' % e(o) for o in options))


def _order() -> str:
    name = _field('Name', 'name', 'autocomplete="name" maxlength="120"')
    mail = _field('Work email', 'email', 'type="email" autocomplete="email" maxlength="200"')
    plan_boxes = ''.join(
        '<label class="wz-pl"><input type="radio" name="plan" value="{n}"{chk}><span><b>&#8288;{n}</b><span>{first}<span>{price}</span> <span>{unit}</span></span><span>{fit}</span></span></label>'.format(
            n=e(p['name']), chk=' checked' if p.get('main') else '', first='<span>%s</span> ' % e(p['from']) if p.get('from') else '',
            price=e(p['price']), unit=e(p['unit']), fit=e(p['fit'])) for p in PLANS)
    where = _select('Where should it run?', 'deployment', ['Our own servers', 'A private cloud', 'Not decided yet'])

    def group(key, body):
        hidden = key != 'company'
        if hidden:
            body = re.sub(r'<(input|select|textarea)\b(?![^>]*type="radio")', r'<\1 disabled', body)
        return '<div class="wz-group" data-for="%s"%s>%s</div>' % (key, ' hidden' if hidden else '', body)

    company = ('<fieldset><legend>Plan</legend><div class="wz-pls">%s</div></fieldset><div class="wz-two">%s%s%s%s</div>%s' % (
        plan_boxes, name, mail, _field('Company', 'company', 'autocomplete="organization" maxlength="160"'),
        _field('People', 'people', 'inputmode="numeric" maxlength="20"', True),
        _area('About your office', 'about', 'For example: a 20-person law firm, we want agents to prepare chronologies.', True)))
    bank = ('<p class="wz-iso"><b>Your own isolated deployment</b><span>On your terms, quoted for your bank. No plan to pick.</span></p>'
            '<div class="wz-two">%s%s%s%s%s%s</div>%s') % (
        name, mail, _field('Bank or institution', 'company', 'autocomplete="organization" maxlength="160"'),
        _field('Your role', 'role', 'maxlength="80" placeholder="For example: head of operations"'), where,
        _select('Country', 'country', ['Singapore', 'Indonesia', 'Malaysia', 'Thailand', 'Vietnam', 'Philippines', 'Other']),
        _area('What should it help with?', 'goal', 'For example: prepare credit memos in our own template.'))
    gov = ('<p class="wz-iso"><b>Your own isolated deployment</b><span>On your terms, quoted for your agency. No plan to pick.</span></p>'
           '<div class="wz-two">%s%s%s%s%s%s</div>%s') % (
        name, mail, _field('Ministry or agency', 'company', 'autocomplete="organization" maxlength="160"'),
        _field('Department and role', 'role', 'maxlength="80" placeholder="For example: digital services, project lead"'), where,
        _select('How will you buy?', 'buying', ['Tender', 'Direct purchase', 'Start with a pilot', 'Not decided yet']),
        _area('What does your agency need?', 'goal', 'For example: a private AI workspace for 200 officers.'))
    aud = ''.join('<label><input type="radio" name="audience" value="%s"%s><span>%s</span></label>' % (v, ' checked' if v == 'company' else '', t)
                  for v, t in (('company', 'Company'), ('bank', 'Bank'), ('government', 'Government')))
    return ('<div class="wz-order" id="order"><div class="wz-ohead"><img src="{icon}" alt="" width="56" height="56"><p class="wz-eye">Order</p><h2 class="wz-h">Get Wise Office</h2>'
            '<p class="wz-lead">Choose a plan and tell us about your office. A person from Wise Data replies with the order form. No charge is made here.</p></div>'
            '<form class="wz-form" novalidate data-key="{key}"><fieldset><legend>Who is this for?</legend><div class="wz-aud">{aud}</div></fieldset>{groups}'
            '<input type="checkbox" name="botcheck" class="wz-hp" tabindex="-1" autocomplete="off" aria-hidden="true"><p class="wz-say" role="status"></p>'
            '<div class="wz-send"><p><span>We use your details only to reply about Wise Office.</span> <a href="/privacy/">Privacy Policy</a></p>'
            '<button type="submit" class="btn btn-primary"><span class="wz-b-order">Send order</span><span class="wz-b-talk" hidden>Talk to us</span></button></div></form>'
            '<p class="wz-q"><span>Questions first? Write to</span> <a href="mailto:be@wisedata.sg">be@wisedata.sg</a></p></div>').format(
        icon=ICON, key=FORM_KEY, aud=aud, groups=group('company', company) + group('bank', bank) + group('government', gov))


def cards() -> str:
    return ('<div class="wz"><div class="wz-head"><div><p class="wz-eye">Plans</p><h2 class="wz-h">Pay per person. Start with ten.</h2>'
            '<p class="wz-lead">All apps, all agents and OnWise Free in each plan. Setup by our team and hardware are optional.</p></div>{cur}</div>'
            '<div class="wz-grid">{cards}</div>{pops}'
            '<div class="wz-bank"><p>Bank or government? You get an isolated deployment on your own terms.</p><div>'
            '<button type="button" class="wz-pill" data-wz-aud="bank">I’m a bank</button><button type="button" class="wz-pill" data-wz-aud="government">I’m from government</button></div></div>'
            '<p class="wz-note">Billed in Singapore dollars. US dollar prices at <span data-nocur>US$1 = S$1.35</span>. Hardware and outside AI providers you connect are costed separately and stated before you commit.</p>'
            '{compare}{order}</div>').format(cur=CURRENCY, cards=''.join(_card(p) for p in PLANS), pops=_pops(), compare=_compare(), order=_order())
