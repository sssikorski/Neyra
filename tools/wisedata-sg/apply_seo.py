"""SEO layer for wisedata.sg: unique title, description, canonical, Open Graph, Twitter card and JSON-LD per indexable page.
Safe to run again. Run last, after apply_currency.py. Source of truth for the keyword-to-URL map: compliance/seo-keyword-map.md"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))
BASE = 'https://wisedata.sg'
SITE = 'Wise Data'
M = {
 '/': ('Wise Data | Private AI Workflows for Business Operations',
       'Wise Data designs private AI workflows for document-heavy business operations. Connect company information to research, document review, reporting and coordination with controls over access and deployment.'),
 '/office/': ('Wise Office | Private AI Workspace for Business Teams',
       'Turn recurring team work into controlled AI workflows. Wise Office helps teams prepare reports, review documents, research business questions and coordinate follow-ups, with people approving what matters.'),
 '/office/agents/': ('Wise Agents | AI agents with defined permissions and human approval',
       'Brief an agent like a colleague. It plans the work from your encrypted files, a reviewer checks it, and payments or deletions wait for a person.'),
 '/office/terminal/': ('Wise Terminal | Ask your company files in plain language',
       'One private command line for your office: ask questions across your own files, set tasks and reminders, answered by the model you choose.'),
 '/office/drive/': ('Wise Drive | Client-side encrypted file storage for teams',
       'Contracts, statements and board papers are encrypted on the device that adds them. Your node stores sealed blocks; the key never leaves your devices.'),
 '/office/docs/': ('Wise Docs | Edit Word, Excel and PDF with true redaction',
       'Open .docx and .xlsx files and edit them in place with version history, mark up PDFs and redact them. Every page is sealed on your device.'),
 '/office/sign/': ('Wise Sign | Electronic signature records with a verifiable trail',
       'Send a PDF for signature and get it back stamped, with a certificate and a signed record of every step. A signature record, not a qualified e-signature.'),
 '/office/meet/': ('Wise Meet | Encrypted video meetings for boards and clients',
       'Board calls, client calls and interviews encrypted frame by frame in the browser, so relay servers carry only what they cannot open.'),
 '/office/vault/': ('Wise Vault | Password and secrets manager with per-item encryption',
       'Logins, passkeys, cards, SSH keys and API secrets, each encrypted on its own. Share one with a colleague or send a link that opens once.'),
 '/office/radar/': ('Wise Radar | Leaked-password and device alerts in one queue',
       'Radar watches for leaked passwords, new devices on your vault, opened links and agents waiting for approval, and lists what needs you.'),
 '/office/city/': ('Wise City | Build and share reusable skills for your AI agents',
       'Give an agent a role and instructions, then build what it knows block by block, from your own procedures or a library of office skills.'),
 '/office/data/': ('Wise Office data handling | What is stored, where, and who can read it',
       'A plain account of what Wise Office stores, where AI runs, which parts are readable by whom, and how files, keys and metadata are treated.'),
 '/office/security/': ('Wise Office security | Encryption, key custody and AI agent controls',
       'Algorithms, key custody, approvals and limits, with the boundaries stated: what is protected, what servers can still see, and what is not claimed.'),
 '/office/enterprise/': ('Wise Office for enterprise IT | Deploy on nodes you own and control',
       'Run the private AI office on your own nodes and servers. Your IT starts them, Wise Data helps. Answers to the questions a security team asks first.'),
 '/office/pricing/': ('Wise Office pricing | Team, Business, Enterprise and Sovereign',
       'Wise Office plans, one price per company: Team, Business, Enterprise and Sovereign. The full cost model, a workflow cost calculator and how a scoped pilot works.'),
 '/ghostdrive/': ('Ghostdrive | Controlled Company Files and Knowledge',
       'Find the information your team needs and keep control of the files behind it. Ghostdrive stores, organises and shares business files under defined access, as context for approved workflows.'),
 '/onwise/': ('OnWise | Business Communication and Coordination',
       'OnWise keeps business conversations connected to the decisions, owners and follow-up actions they create. In development; early access by waitlist.'),
 '/apps/': ('Wise Office | Your own private AI and the whole office around it',
       'Your company\'s own private AI and a complete office around it: mail, files, documents, signatures, clients, calls and notes, with agents doing the routine work. Encrypted on your devices, with hybrid post-quantum key exchange in supported flows. Plans from Team to Sovereign.'),
 '/about/': ('About Wise Data | Singapore company building private AI infrastructure',
       'Wise Data Pte. Ltd. designs private AI workflows for document-heavy business operations, deployed on hardware the customer owns. Company details and contacts.'),
 '/contact/': ('Contact Wise Data | Business and government enquiries',
       'Request an enterprise architecture briefing, or government technical and legal documentation. Singapore office, email and phone.'), '/trust/': ('Trust Center | Wise Data architecture, cryptography, assurance',
       'Where Wise Data components run, what each can read, the cryptography and key handling, AI agent controls, known limits and the status of independent assurance.'),
 '/government/': ('Government and public sector | Wise Data private AI',
       'Device-side encryption and private AI for public institutions, designed for the post-quantum transition. Use cases, due-diligence documents, assessments.'),
 '/security/': ('Security and vulnerability disclosure | Wise Data',
       'Report a security vulnerability to Wise Data: what to include, response times, good-faith research and scope.'),
 '/subprocessors/': ('Subprocessors | Wise Data',
       'The third parties that may process personal data on behalf of Wise Data, with purpose, data and location.'),
 '/deployment/': ('Private AI Deployment and Security Overview | Wise Data',
       'Deployment patterns on hardware the customer owns, who runs what, where data is processed, separate cost lines, and plain answers to ten security and procurement questions.'),
 '/how-we-measure/': ('How We Measure AI Workflows | Wise Data',
       'How Wise Data baselines a workflow, evaluates a pilot against agreed criteria and reports the result, keeping released capacity separate from cash savings.'),
 '/dpa/': ('Data Processing Agreement | Wise Data',
       'What the Wise Data Processing Agreement covers under Singapore’s PDPA and the EU GDPR, and how to request the full template.'),
}
import i18n_pages as _ip
for _c, _L in _ip.LANGS.items():
    M['/%s/' % _c] = (_L['seo_title'], _L['desc'])
HREFLANG = {'/': 'en', **{'/%s/' % c: L['hreflang'] for c, L in _ip.LANGS.items()}}
HTML_LANG = {'/%s/' % c: L['native'] for c, L in _ip.LANGS.items()}
FOR = {'law-firms':('law firms','privilege, matter files and clause review'),'healthcare':('healthcare clinics','records, scheduling and billing admin'),
 'finance':('finance and family offices','reconciliations, mandates and approvals'),'accounting':('accounting firms','client workbooks and year-end checks'),
 'consulting':('consulting and agencies','research, decks and client files'),'agriculture':('agriculture and agribusiness','contracts, compliance records and field reports'),
 'executives':('founders and executives','board papers, briefs and follow-ups')}
for k,(n,w) in FOR.items():
    M['/office/for/%s/'%k] = ('Private AI for %s | Wise Office'%n,'Agents prepare %s from files kept encrypted on your own devices. A person approves what matters.'%w)
M['/office/for/law-firms/'] = ('Private AI Workflows for Law Firms | Wise Office', 'Search matter files, compare contract language with firm playbooks and prepare first-pass chronologies and review notes, with lawyers keeping control of legal analysis and approval.')
M['/office/for/accounting/'] = ('Private AI for the Monthly Close | Wise Office for Accounting', 'Assemble supporting records, investigate variances and prepare reporting drafts in one reviewable process, while finance professionals keep reconciliation checks and approval.')
CRUMB = {'office':'Wise Office','agents':'Wise Agents','terminal':'Wise Terminal','drive':'Wise Drive','docs':'Wise Docs','sign':'Wise Sign','meet':'Wise Meet','vault':'Wise Vault','radar':'Wise Radar','city':'Wise City','data':'Data handling','security':'Security','enterprise':'Enterprise','pricing':'Pricing','for':'Solutions','ghostdrive':'Ghostdrive Enterprise','onwise':'OnWise','about':'About','contact':'Contact','apps':'Wise Store','trust':'Trust Center','government':'Government','security':'Security','subprocessors':'Subprocessors','dpa':'DPA'}
APPS = {'/office/agents/':'Wise Agents','/office/terminal/':'Wise Terminal','/office/drive/':'Wise Drive','/office/docs/':'Wise Docs','/office/sign/':'Wise Sign','/office/meet/':'Wise Meet','/office/vault/':'Wise Vault','/office/radar/':'Wise Radar','/office/city/':'Wise City','/office/':'Wise Office','/ghostdrive/':'Ghostdrive Enterprise','/onwise/':'OnWise'}
esc = lambda t: t.replace('&','&amp;').replace('"','&quot;')
def put(s, pat, new):
    s2, n = re.subn(pat, lambda m: new, s, count=1, flags=re.S)
    return s2 if n else s.replace('</head>', new + '\n</head>', 1)
def ld(path):
    org = {'@type':'Organization','@id':BASE+'/#org','name':'Wise Data Pte. Ltd.','url':BASE+'/','logo':BASE+'/logo.png','email':'be@wisedata.sg','telephone':'+65 9021 4767',
           'address':{'@type':'PostalAddress','streetAddress':'883 North Bridge Road, #17-05, Southbank','addressLocality':'Singapore','postalCode':'198785','addressCountry':'SG'},'identifier':'UEN 202317584K'}
    g = []
    if path == '/':
        g += [org, {'@type':'WebSite','@id':BASE+'/#site','url':BASE+'/','name':SITE,'publisher':{'@id':BASE+'/#org'}}]
    if path in APPS:
        g.append({'@type':'SoftwareApplication','name':APPS[path],'applicationCategory':'BusinessApplication','operatingSystem':'Web, macOS','url':BASE+path,'publisher':{'@id':BASE+'/#org'}})
        if path != '/':
            g.insert(0, {'@type':'Organization','@id':BASE+'/#org','name':'Wise Data Pte. Ltd.','url':BASE+'/'})
    parts = [p for p in path.strip('/').split('/') if p]
    if parts:
        items, acc = [{'@type':'ListItem','position':1,'name':SITE,'item':BASE+'/'}], ''
        for i, p in enumerate(parts):
            acc += '/' + p
            items.append({'@type':'ListItem','position':i+2,'name':HTML_LANG.get('/%s/' % p) or CRUMB.get(p, p.replace('-',' ').title()),'item':BASE+acc+'/'})
        g.append({'@type':'BreadcrumbList','itemListElement':items})
    return '<script type="application/ld+json" id="wd-ld">%s</script>' % json.dumps({'@context':'https://schema.org','@graph':g}, ensure_ascii=False)
n = 0
for f in glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True):
    path = '/' + os.path.relpath(f, OUT).replace(os.sep, '/').replace('index.html', '')
    if path not in M:
        continue
    t, d = M[path]; url = BASE + path
    s = open(f, encoding='utf8').read(); o = s
    s = put(s, r'<title>.*?</title>', '<title>%s</title>' % esc(t))
    s = put(s, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(d))
    s = put(s, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url)
    for prop, val in (('og:title', t), ('og:description', d), ('og:url', url)):
        s = put(s, r'<meta property="%s" content="[^"]*">' % prop, '<meta property="%s" content="%s">' % (prop, esc(val)))
    s = put(s, r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="website">')
    s = re.sub(r'\n?<meta property="og:image:(?:width|height|alt)" content="[^"]*">', '', s)
    s = put(s, r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="%s/assets/og.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="Wise Data: private AI workflows for business operations">' % BASE)
    s = put(s, r'<meta property="og:site_name" content="[^"]*">', '<meta property="og:site_name" content="Wise Data">')
    s = put(s, r'<meta name="twitter:card" content="[^"]*">', '<meta name="twitter:card" content="summary_large_image">')
    s = put(s, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(t))
    s = put(s, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % esc(d))
    s = put(s, r'<script type="application/ld\+json" id="wd-ld">.*?</script>', ld(path))
    s = re.sub(r'\n?<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)
    if path in HREFLANG:
        alts = ''.join('\n<link rel="alternate" hreflang="%s" href="%s%s">' % (h, BASE, p) for p, h in HREFLANG.items())
        alts += '\n<link rel="alternate" hreflang="x-default" href="%s/">' % BASE
        s = s.replace('<link rel="canonical" href="%s">' % url, '<link rel="canonical" href="%s">' % url + alts, 1)
    if s != o:
        open(f, 'w', encoding='utf8').write(s); n += 1
print('seo: metadata on', n, 'pages')
