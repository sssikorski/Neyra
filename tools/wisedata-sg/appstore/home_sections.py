"""Sections of the Wise Store page (/apps/) below the app directory, following the apps-page audit and copy brief
of 19 December 2026: use cases, one workflow explained, configuration, deployment / control / cost, one call to
action, and a short FAQ. Rendered by build_apps.py.

Every example is illustrative and labelled so on the page. Claims follow the Trust Center and the plan table:
a node on hardware the customer owns; dedicated nodes and private models with Enterprise and Sovereign; keys on
users' devices; the relay sees connection metadata; set actions wait for a person; outside AI only if connected."""
import html

e = lambda t: html.escape(t, quote=True)  # noqa: E731

USES = [
    ('Finance', 'Reconcile this month’s accounts and explain the unmatched items.',
     'A reconciliation pack with exceptions, variance notes and source records.', ('drive', 'docs', 'agents')),
    ('Legal', 'Review this supplier agreement against our contract playbook.',
     'Clause-level findings, proposed changes and references to the relevant wording.', ('docs', 'agents', 'sign')),
    ('Executive', 'Turn this quarter’s reports into a board briefing.',
     'A concise brief covering material changes, open decisions and action owners.', ('drive', 'docs', 'agents')),
    ('Revenue', 'Prepare me for tomorrow’s meeting with this client.',
     'A client brief with relevant history, open items and proposed next steps.', ('crm', 'drive', 'agents')),
    ('Operations', 'Route this request through our approval procedure.',
     'A prepared request with assigned reviewers, required checks and a decision record.', ('agents', 'sign', 'radar')),
]

# (tab, title, steps[(icon, label, text)], output, control)
FLOWS = [
    ('Contract review', 'Contract review against your playbook',
     [('drive', 'Collect', 'Bring together the contract and the reference documents the reviewer is allowed to use.'),
      ('agents', 'Compare', 'Check key clauses against your firm’s positions and flag departures or missing terms.'),
      ('docs', 'Prepare', 'Create review notes with the relevant contract wording linked to each finding.'),
      ('person', 'Approve', 'The responsible lawyer checks the findings and decides what, if anything, is sent to the counterparty.')],
     'Review pack: flagged clauses, proposed wording and source references, ready for lawyer review.',
     'Nothing is sent to the counterparty before the responsible person approves it.'),
    ('Account reconciliation', 'Month-end account reconciliation',
     [('drive', 'Collect', 'Bring together the bank statements and ledger exports the finance team is allowed to use.'),
      ('agents', 'Compare', 'Match bank lines against the ledger and list the items that do not match.'),
      ('docs', 'Prepare', 'Draft variance notes for each exception, with the source records linked.'),
      ('person', 'Approve', 'The finance manager checks the pack and decides what is posted or followed up.')],
     'Reconciliation pack: exceptions, variance notes and source records, ready for review.',
     'Nothing is posted before the finance manager approves it.'),
    ('Board briefing', 'Quarterly board briefing',
     [('drive', 'Collect', 'Bring together this quarter’s reports and the last minutes, within each reader’s access.'),
      ('agents', 'Compare', 'Identify material changes against the previous quarter and the open decisions.'),
      ('docs', 'Prepare', 'Draft a concise brief with action owners, each point linked to its source.'),
      ('person', 'Approve', 'The responsible executive reviews the brief and decides when it is shared with the board.')],
     'Board brief: material changes, open decisions and action owners, ready for review.',
     'Nothing is shared with the board before the responsible executive approves it.'),
]

CONFIG = [('Map the work', 'We identify the recurring task, its inputs, current systems, owners and approval points.'),
          ('Configure the workflow', 'We set up the relevant assistants, app capabilities, access rules and human checks around your process.'),
          ('Test against a baseline', 'We run the agreed workflow and compare it with the current process using measures set before the pilot.')]

CONTROL = [('Deployment', 'Every plan runs on a node on hardware your company owns. Dedicated nodes and private models come with the Enterprise and Sovereign plans.'),
           ('Approvals and access', 'Define which information each workflow can use, who reviews its output and which actions require a person’s approval.'),
           ('Cost model', 'The Wise Office subscription is priced per company. Hardware, implementation and optional external AI services are scoped separately.')]

START = ['Tell us what work your team repeats.',
         'Agree the scope, data access and success measures.',
         'Review the pilot results and decide what to expand.']

FAQ = [('Where does Wise Office run?',
        'On a node installed on hardware your company owns, with encryption keys created and kept on your users’ devices. '
        'Enterprise and Sovereign add dedicated nodes and private models; Sovereign is an isolated deployment agreed in an order form. '
        '<a href="/deployment/">Deployment options</a>.'),
       ('Can we use our existing documents and systems?',
        'Your approved documents, yes. Which sources, access rights and integrations a workflow uses is reviewed during scoping, '
        'and each connection is confirmed before it is part of the proposal. We do not assume ready-made connectors.'),
       ('Can an agent send messages or make payments on its own?',
        'No. Paying, sending to a new recipient, signing in and deleting outside the vault stop for a person’s approval every time. '
        'You can add other actions to that list for each workflow.'),
       ('Can Wise Data read our files?',
        'Files and messages are encrypted on the user’s device before they move. Wise Data’s relay carries sealed traffic only and does not store their content, '
        'but it does see connection metadata: identifiers, IP addresses, times and size classes. If you connect an outside AI model, that provider reads what is sent to it. '
        'The <a href="/trust/">Trust Center</a> sets out the exact scope.'),
       ('What does a pilot cost and how long does it take?',
        'Scope, duration and fees depend on the workflow and its integrations. They are confirmed in writing after discovery, before any work starts.')]


def head(k: str, h2: str, lede: str, hid: str) -> str:
    return '<span class="aps-k ah-k">%s</span><h2 class="ah-h2" id="%s">%s</h2><p class="ah-lede">%s</p>' % (e(k), hid, e(h2), e(lede))


def uses(glyph) -> str:
    cards = ''.join(
        '<li class="ah-uc"><span class="ah-dep">{d}</span><p class="ah-q">{q}</p><p class="ah-out">{o}</p>'
        '<span class="ah-apps" aria-hidden="true">{i}</span></li>'.format(
            d=e(d), q=e(q), o=e(o), i=''.join('<i>%s</i>' % glyph(x) for x in ic))
        for d, q, o, ic in USES)
    return ('<section class="ah-sec" aria-labelledby="ah-uses">%s<ul class="ah-ucs">%s</ul>'
            '<p class="ah-fine">Your team defines the workflow and approval rules. Illustrative requests only; '
            'each workflow is scoped and configured with your team.</p></section>') % (
        head('Wise Office in practice', 'Start with the work your team repeats.',
             'Wise Office turns recurring tasks into controlled workflows. It uses the information and rules your company approves, '
             'prepares the work for review, and leaves consequential decisions with your people.', 'ah-uses'),
        cards)


def flow_panel(i: int, fl: tuple, glyph) -> str:
    _, title, steps, out, ctrl = fl
    li = ''.join('<li class="fx wf-s%s" style="--d:%.2fs"><span class="wf-i">%s</span><span class="wf-n">%d</span>'
                 '<b>%s</b><span>%s</span></li>' % (' wf-gate' if n == 3 else '', 0.2 + n * 0.45, glyph(ic), n + 1, e(lb), e(tx))
                 for n, (ic, lb, tx) in enumerate(steps))
    return f"""<div class="fit-ex wfp" id="fit-p{i}" role="tabpanel" aria-labelledby="fit-t{i}"{'' if i == 0 else ' hidden'}>
      <p class="wf-title">{e(title)}</p>
      <ol class="wf-steps"><span class="wf-line" aria-hidden="true"></span>{li}</ol>
      <div class="wf-out fx" style="--d:2.2s"><span class="aps-k">Output</span><p>{e(out)}</p></div>
      <p class="wf-ctl fx" style="--d:2.6s">{e(ctrl)}</p>
    </div>"""


def workflow(glyph) -> str:
    tabs = ''.join('<button type="button" role="tab" class="fit-t" id="fit-t%d" aria-controls="fit-p%d" aria-selected="%s"%s>%s</button>' % (
        i, i, 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', e(x[0])) for i, x in enumerate(FLOWS))
    panels = ''.join(flow_panel(i, x, glyph) for i, x in enumerate(FLOWS))
    return f"""<section class="ah-sec" id="workflow" aria-labelledby="ah-fit">
    {head('From request to review', 'See how one workflow works.',
          'A request starts the process. Wise Office gathers the approved information, applies your team’s rules and prepares an output for the right person to review.', 'ah-fit')}
    <div class="fit" data-fit>
      <div class="fit-tabs" role="tablist" aria-label="Example workflows">{tabs}</div>
      <div class="fit-stage">{panels}</div>
    </div>
    <p class="ah-fine">Illustrative examples. Your workflow is mapped and configured with your team during scoping.</p>
  </section>"""


def configured() -> str:
    li = ''.join('<li><span class="aps-n">%02d</span><b>%s</b><span>%s</span></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(CONFIG))
    return f"""<section class="ah-sec" id="configured" aria-labelledby="ah-cfg">
    {head('Built around your process', 'Your workflow. Your rules. Your environment.',
          'We start with how the work is done today. Then we configure the workflow around the information it uses, the people responsible and the decisions that require approval.', 'ah-cfg')}
    <ol class="ah-steps ah-s3">{li}</ol>
  </section>"""


def control() -> str:
    li = ''.join('<li class="ah-col"><span class="aps-n">%02d</span><b>%s</b><span>%s</span></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(CONTROL))
    return f"""<section class="ah-sec" aria-labelledby="ah-cc">
    {head('Control before scale', 'Know what runs, what it costs and who approves.',
          'Deployment is scoped around your team’s requirements. The operating model, infrastructure, external model use and implementation costs are made clear before deployment.', 'ah-cc')}
    <ul class="ah-cols">{li}</ul>
    <p class="ah-more"><a href="/deployment/">Explore deployment <span aria-hidden="true">→</span></a><a href="/trust/">Review security controls <span aria-hidden="true">→</span></a><a href="#plans">View plans <span aria-hidden="true">→</span></a></p>
  </section>"""


def start() -> str:
    li = ''.join('<li><span class="aps-n">%02d</span><b>%s</b></li>' % (i + 1, e(a)) for i, a in enumerate(START))
    return f"""<section class="ah-sec ah-start" aria-labelledby="ah-st">
    {head('Get started', 'Start with one workflow.',
          'Bring us one recurring task your team wants to improve. We will map the inputs, systems, roles and approval points, then agree how to measure the pilot before it begins.', 'ah-st')}
    <ol class="ah-steps ah-s3 ah-short">{li}</ol>
    <div class="ah-cta"><button type="button" class="btn btn-primary" data-buy="office">Discuss a workflow</button><a class="btn btn-ghost" href="#plans">View plans</a></div>
    <p class="ah-fine">Pilot scope, duration and fees are confirmed after discovery.</p>
  </section>"""


def faq() -> str:
    items = ''.join('<details class="ah-q1"><summary>%s</summary><p>%s</p></details>' % (e(q), a) for q, a in FAQ)
    return f"""<section class="ah-sec" aria-labelledby="ah-faq">
    <span class="aps-k ah-k">Questions</span><h2 class="ah-h2" id="ah-faq">Before you decide.</h2>
    <div class="ah-faq">{items}</div>
  </section>"""


def render(glyph, buy: str) -> str:
    return uses(glyph) + workflow(glyph) + configured() + control() + start() + faq()
