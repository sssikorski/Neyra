"""Sections of the home page (the Wise Store page served at /): use cases, the configuration story with its
motion visual, cost and control, and how to start. Rendered by build_apps.py below the product and its apps.

Every example here is illustrative and labelled so on the page. Claims follow the Trust Center: hardware the
customer owns, keys on the device, set actions wait for a person, outside AI only if the customer connects it."""
import html

e = lambda t: html.escape(t, quote=True)  # noqa: E731

USES = [
    ('Finance', 'Explain the variances in this month’s management accounts.',
     'Variance notes with the figures behind each one.', 'Finance controller', ('drive', 'docs', 'agents')),
    ('Legal', 'Compare this supplier contract with our playbook.',
     'Clause-by-clause review notes, departures flagged.', 'Responsible lawyer', ('docs', 'agents', 'sign')),
    ('Executive', 'Turn this week’s updates into a board briefing.',
     'A two-page brief with owners and open actions.', 'Chief of staff', ('drive', 'notes', 'agents')),
    ('Revenue', 'Prepare me for tomorrow’s meeting with this client.',
     'A one-page brief: history, open items, next steps.', 'Account owner', ('mail', 'drive', 'agents')),
    ('Operations', 'Route this request through our approval procedure.',
     'The request prepared, with owners and review points.', 'Process owner', ('agents', 'sign', 'mail')),
]

# (tab, request, inputs[(label, text)], steps[(icon, kind, title, text)], run rows, waiting, approved, done)
FIT = [
    ('Law firm', 'Compare the Tan supply agreement with our playbook.',
     [('Documents', 'Matter files and the firm’s clause playbook'), ('Systems', 'Mail and the document store'),
      ('People', 'Associate prepares, partner approves'), ('Rules', 'Nothing leaves the firm without a lawyer')],
     [('drive', 'Input', 'Collect', 'Matter files, by access rights'), ('agents', 'Assistant', 'Extract', 'Key clauses and obligations'),
      ('agents', 'Assistant', 'Compare', 'Against the firm’s playbook'), ('person', 'Approval', 'Approve', 'Partner reviews the notes'),
      ('docs', 'Output', 'Deliver', 'Review notes, sources linked')],
     ['12 documents collected', '48 clauses extracted', '6 departures flagged'],
     'Waiting for the partner', 'Approved by the partner', 'Review notes ready. Nothing was sent before approval.'),
    ('Accounting firm', 'Prepare the March reconciliations for Lim Holdings.',
     [('Documents', 'Ledger exports and bank statements'), ('Systems', 'Accounting export and shared drive'),
      ('People', 'Senior prepares, manager approves'), ('Rules', 'Nothing is posted without a reviewer')],
     [('drive', 'Input', 'Collect', 'Statements and the ledger export'), ('agents', 'Assistant', 'Match', 'Bank lines against the ledger'),
      ('agents', 'Assistant', 'Explain', 'Notes on unmatched items'), ('person', 'Approval', 'Approve', 'Manager checks the figures'),
      ('docs', 'Output', 'Deliver', 'The reconciliation pack')],
     ['3 bank accounts matched', '14 unmatched items listed', 'Variance notes drafted'],
     'Waiting for the manager', 'Approved by the manager', 'Pack ready for the client file.'),
    ('Family office', 'Turn this quarter’s reports into a board brief.',
     [('Documents', 'Manager reports, minutes and mandates'), ('Systems', 'Mail and Drive'),
      ('People', 'Analyst prepares, principal approves'), ('Rules', 'Payments always wait for a person')],
     [('drive', 'Input', 'Collect', 'Reports and the last minutes'), ('agents', 'Assistant', 'Summarise', 'Positions, changes and risks'),
      ('docs', 'Assistant', 'Draft', 'A two-page board brief'), ('person', 'Approval', 'Approve', 'Principal reviews the brief'),
      ('mail', 'Output', 'Share', 'Sent to the board after approval')],
     ['9 reports read', 'Open actions listed with owners', 'Brief drafted'],
     'Waiting for the principal', 'Approved by the principal', 'Brief shared with the board.'),
]

STEPS = [('Map', 'How the work is done today: documents, systems, owners and the approvals it needs.'),
         ('Assemble', 'Assistants, apps, data access and approval points put together into one workflow.'),
         ('Run', 'On hardware your company owns. People approve the actions you choose.'),
         ('Measure', 'Compared with the baseline. Then the next workflow, team by team.')]

COSTS = [('Subscription', 'One price per company for the apps and workflows. Plans above.'),
         ('Hardware', 'Owned by your company, from a Mac mini to GPU servers.'),
         ('Outside AI', 'Optional. A provider you connect bills your own account.'),
         ('Implementation', 'Integration, migration and training, quoted after scoping.')]

CONTROLS = [('Keys stay with you', 'Files are encrypted on your devices. Wise Data cannot read them.'),
            ('A person approves', 'Sending, sharing, deleting and payments wait for a person, every time.'),
            ('One stop control', 'One control halts every assistant. Each step is recorded.'),
            ('Stated precisely', 'No certification is claimed. The Trust Center lists the exact scope.')]


def head(k: str, h2: str, lede: str, hid: str) -> str:
    return '<span class="aps-k ah-k">%s</span><h2 class="ah-h2" id="%s">%s</h2><p class="ah-lede">%s</p>' % (e(k), hid, h2, e(lede))


def uses(glyph) -> str:
    cards = ''.join(
        '<li class="ah-uc"><span class="ah-dep">{d}</span><p class="ah-q">{q}</p>'
        '<dl><dt>You get</dt><dd>{o}</dd><dt>Approved by</dt><dd>{a}</dd></dl>'
        '<span class="ah-apps" aria-hidden="true">{i}</span></li>'.format(
            d=e(d), q=e(q), o=e(o), a=e(a), i=''.join('<i>%s</i>' % glyph(x) for x in ic))
        for d, q, o, a, ic in USES)
    return ('<section class="ah-sec" aria-labelledby="ah-uses">%s<ul class="ah-ucs">%s</ul>'
            '<p class="ah-fine">Illustrative requests. Each workflow is configured and checked with your team before it is used.</p></section>') % (
        head('Use cases', 'What teams hand over first.',
             'Ask in plain words. Wise Office prepares the work from your company’s information, and the right person approves it.', 'ah-uses'),
        cards)


def fit_panel(i: int, ex: tuple, glyph) -> str:
    tab, req, inputs, steps, rows, wait, ok, done = ex
    src = ''.join('<li class="fx" style="--d:%.2fs"><b>%s</b><span>%s</span></li>' % (0.15 + n * 0.22, e(a), e(b)) for n, (a, b) in enumerate(inputs))
    flow = ''.join(
        '<li class="fx fs-%s" style="--d:%.2fs"><span class="fs-i">%s</span><div><span class="fs-k">%s</span><b>%s</b><span>%s</span></div></li>' % (
            'gate' if k == 'Approval' else 'n', 1.2 + n * 0.45, glyph(ic), e(k), e(t), e(x)) for n, (ic, k, t, x) in enumerate(steps))
    run = ''.join('<li class="fx" style="--d:%.2fs"><i></i>%s</li>' % (4.0 + n * 0.6, e(r)) for n, r in enumerate(rows))
    return f"""<div class="fit-ex" id="fit-p{i}" role="tabpanel" aria-labelledby="fit-t{i}"{'' if i == 0 else ' hidden'}>
      <div class="fit-col"><span class="fit-h">Your company</span><ul class="fit-src">{src}</ul></div>
      <div class="fit-col"><span class="fit-h">Assembled into a workflow</span><ol class="fit-flow"><span class="fit-line" aria-hidden="true"></span>{flow}</ol></div>
      <div class="fit-col"><span class="fit-h">Running on your hardware</span>
        <div class="fit-run fx" style="--d:3.5s">
          <p class="fit-req"><span class="aps-k">Request</span>{e(req)}</p>
          <span class="fit-bar" aria-hidden="true"><i></i></span>
          <ul class="fit-rows">{run}</ul>
          <div class="fit-gate fx" style="--d:5.9s"><span class="fg-w">{e(wait)}</span><span class="fg-ok">{e(ok)}</span></div>
          <p class="fit-done fx" style="--d:8.0s">{e(done)}</p>
        </div>
      </div>
    </div>"""


def fit(glyph) -> str:
    tabs = ''.join('<button type="button" role="tab" class="fit-t" id="fit-t%d" aria-controls="fit-p%d" aria-selected="%s"%s>%s</button>' % (
        i, i, 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', e(x[0])) for i, x in enumerate(FIT))
    panels = ''.join(fit_panel(i, x, glyph) for i, x in enumerate(FIT))
    steps = ''.join('<li><span class="aps-n">%02d</span><b>%s</b><span>%s</span></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(STEPS))
    return f"""<section class="ah-sec" id="configured" aria-labelledby="ah-fit">
    {head('Configured around your company', 'Your way of working,<br>assembled into workflows.',
          'We start from how your team works today, not from a template. Your documents, systems, roles and approval rules become the workflow.', 'ah-fit')}
    <div class="fit" data-fit>
      <div class="fit-tabs" role="tablist" aria-label="Example companies">{tabs}</div>
      <div class="fit-stage">{panels}</div>
    </div>
    <p class="ah-fine">Illustrative examples. Your workflow is mapped and configured with your team during scoping.</p>
    <ol class="ah-steps">{steps}</ol>
  </section>"""


def cost_control() -> str:
    li = lambda xs: ''.join('<li><b>%s</b><span>%s</span></li>' % (e(a), e(b)) for a, b in xs)  # noqa: E731
    return f"""<section class="ah-sec" aria-labelledby="ah-cc">
    {head('Cost and control', 'Every cost line visible.<br>Every important action approved.',
          'You see the full cost before you deploy, and the controls are stated as precisely as the Trust Center states them.', 'ah-cc')}
    <div class="ah-cc">
      <div class="ah-pan"><span class="aps-k">What it costs</span><ul>{li(COSTS)}</ul>
        <p class="ah-more"><a href="/office/pricing/#cost">The full cost model <span aria-hidden="true">→</span></a><a href="/office/pricing/#calc">What does your workflow cost today? <span aria-hidden="true">→</span></a></p></div>
      <div class="ah-pan"><span class="aps-k">How it stays under control</span><ul>{li(CONTROLS)}</ul>
        <p class="ah-more"><a href="/deployment/">Deployment and security overview <span aria-hidden="true">→</span></a><a href="/trust/">Trust Center <span aria-hidden="true">→</span></a></p></div>
    </div>
  </section>"""


def start(buy: str) -> str:
    steps = [('A workflow conversation', 'One recurring task, its owner and how it is done today.'),
             ('A scoped pilot', 'One workflow, measured against criteria agreed in writing.'),
             ('Your decision', 'Baseline and pilot side by side, with the cost of the next step.')]
    li = ''.join('<li><span class="aps-n">%02d</span><b>%s</b><span>%s</span></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(steps))
    return f"""<section class="ah-sec ah-start" aria-labelledby="ah-st">
    {head('Start', 'Start with one workflow.<br>Measure what changes.',
          'Pilot duration is confirmed after workflow and integration scoping.', 'ah-st')}
    <ol class="ah-steps ah-s3">{li}</ol>
    <div class="ah-cta"><a class="btn btn-primary" href="/contact/">Discuss a workflow</a><button type="button" class="btn btn-ghost" data-buy="office">{e(buy)}</button>
      <a class="ah-link" href="/platform/">Read the full overview <span aria-hidden="true">→</span></a></div>
  </section>"""


def render(glyph, buy: str) -> str:
    return uses(glyph) + fit(glyph) + cost_control() + start(buy)
