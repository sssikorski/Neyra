"""Wise Store: the use-case block under the app list.

Recurring, rule-based processes that end with a check by a person. Results are published industry
figures (2025-2026 deployments, from the AI agents research report), never Wise Data customer results.
"""
import html

e = lambda t: html.escape(t, quote=True)  # noqa: E731

# (tab, vertical, title, task, steps[(label, text)], result, result_label, impact)
# The last step is always the human decision.
CASES = [
    ('Finance', 'Finance teams', 'Supplier invoices, from inbox to approved payment',
     'Every invoice is opened, typed into the ledger, matched to its purchase order and delivery note, '
     'coded and chased for approval. It repeats hundreds of times a month and holds up the close when it piles up.',
     [('Read', 'The agent reads each invoice from the mailbox or upload: supplier, amounts, tax and lines.'),
      ('Match', 'It checks the invoice against the purchase order and goods receipt and proposes the ledger code.'),
      ('Route', 'Clean invoices go to approval. Mismatches go to the right person with the reason.'),
      ('Approve', 'Finance approves the payment. The agent never pays.')],
     '60–90%', 'of simple invoices processed with no manual touch, against about 20% with rule-based automation.',
     'The team works only the exceptions, and month-end close no longer waits for data entry.'),
    ('Insurance', 'Insurers and brokers', 'Simple claims, from first notice to a payout decision',
     'Storm, water and spoiled-goods claims arrive with photos, receipts and forms. Each one is checked for cover, '
     'screened for fraud and calculated by hand, which takes days.',
     [('Intake', 'The agent collects the claim, documents and photos and opens the file.'),
      ('Check cover', 'It reads the policy and confirms what is covered and what is not.'),
      ('Calculate', 'It flags fraud signals and calculates the proposed payout.'),
      ('Decide', 'A claims handler approves or changes the payout.')],
     'Days → hours', 'to handle simple claims in a published deployment, with a 50–80% shorter cycle on simple cases.',
     'Handlers spend their time on complex and disputed claims.'),
    ('Banking', 'Banks and lenders', 'Credit memos ready for the credit officer',
     'Before each credit decision an analyst gathers financials, account history, covenants and market data, '
     'then writes the memo. Dozens of small tasks per client.',
     [('Gather', 'The agent pulls statements, history and earlier memos from approved sources.'),
      ('Analyse', 'It computes ratios and checks covenants and policy limits.'),
      ('Draft', 'It writes the memo in the bank’s template, with every figure linked to its source.'),
      ('Review', 'The credit officer checks, edits and decides.')],
     '2×', 'faster memo processing reported by one bank, with agents doing more than 70 preparation tasks.',
     'The same bank reported serving 20% more high-net-worth clients.'),
    ('Healthcare', 'Clinics and hospitals', 'Clinical notes drafted while the doctor talks to the patient',
     'After each visit clinicians type notes, codes and letters, often in the evening. '
     'Documentation takes time away from patients and drives burnout.',
     [('Listen', 'With the patient’s consent, the visit is recorded and transcribed.'),
      ('Draft', 'The agent writes the note, codes and follow-up letter in the clinic’s format.'),
      ('File', 'Drafts go to the patient record and the referral queue.'),
      ('Sign', 'The clinician reviews, corrects and signs.')],
     '+23.5%', 'more time in direct contact with patients, in an evaluation of 17,000 hospital visits.',
     'Reported burnout fell from 51.9% to 38.8% in 30 days across six health systems, without a control group.'),
    ('Customer service', 'Online retail and services', 'First-line requests answered, the rest handed over',
     'Order status, returns, address changes and billing questions arrive all day by email and chat. '
     'Most of them follow a known policy.',
     [('Understand', 'The agent reads the request and the customer’s history.'),
      ('Act', 'It finds the order, starts the return or changes the details, within the policy.'),
      ('Hand over', 'Anything unclear, out of policy or sensitive goes to a person with a summary.'),
      ('Oversee', 'The team handles escalations and sets the rules.')],
     '40–70%', 'of requests resolved without a person in live deployments, and 15–30% lower support costs within one to two years.',
     'People take the complex and sensitive cases. Companies that tried to replace the whole team rolled it back.'),
    ('IT and HR', 'Any company over 50 people', 'Internal helpdesk without the queue',
     'Password resets, access requests, new-joiner setup and policy questions. '
     'Staff wait in a queue for answers that already exist.',
     [('Answer', 'The agent replies from the company’s own policies and guides.'),
      ('Do', 'It resets passwords, grants standard access and prepares accounts, within set rules.'),
      ('Triage', 'It routes everything else to the right person with the context.'),
      ('Approve', 'Sensitive access waits for a manager.')],
     '30–60%', 'of first-line tickets resolved without a person.',
     'One company reported 2.3 million hours saved in a year and moved 85% of the affected staff to other roles.'),
]


def panel(i: int, c: tuple) -> str:
    tab, vert, title, task, steps, res, res_l, impact = c
    last = len(steps) - 1
    li = ''.join('<li%s><b>%s</b><span>%s</span></li>' % (' class="auc-h"' if n == last else '', e(a), e(b))
                 for n, (a, b) in enumerate(steps))
    return f"""<div class="auc-p" id="auc-p{i}" role="tabpanel" aria-labelledby="auc-t{i}"{'' if i == 0 else ' hidden'}>
      <div class="auc-a">
        <span class="auc-v">{e(vert)}</span>
        <h3>{e(title)}</h3>
        <span class="auc-k">The task</span>
        <p>{e(task)}</p>
      </div>
      <div class="auc-b">
        <span class="auc-k">How it runs</span>
        <ol class="auc-s">{li}</ol>
      </div>
      <div class="auc-c">
        <span class="auc-k">Result</span>
        <b class="auc-n">{e(res)}</b>
        <p>{e(res_l)}</p>
        <span class="auc-k">What it changed</span>
        <p>{e(impact)}</p>
      </div>
    </div>"""


def render() -> str:
    tabs = ''.join('<button type="button" role="tab" class="auc-t" id="auc-t%d" aria-controls="auc-p%d" aria-selected="%s"%s>%s</button>' % (
        i, i, 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', e(c[0])) for i, c in enumerate(CASES))
    panels = ''.join(panel(i, c) for i, c in enumerate(CASES))
    return f"""<section class="auc" id="use-cases" aria-labelledby="auc-h">
    <span class="hm-k">Use cases</span>
    <h2 id="auc-h">Recurring work AI takes off your team.</h2>
    <p class="auc-lede">Processes that repeat every day, follow clear rules and end with a check by a person. This is where AI agents pay off first.</p>
    <div class="auc-tabs" role="tablist" aria-label="Use cases">{tabs}</div>
    <div class="auc-box">{panels}</div>
    <p class="auc-src">Results are published industry figures from 2025–2026 deployments, not Wise Data customer results. In a pilot we measure yours against your own baseline.</p>
  </section>"""
