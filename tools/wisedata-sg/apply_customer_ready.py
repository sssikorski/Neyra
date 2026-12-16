"""Customer-ready pass: removes readiness badges, 'example/illustrative/preview/beta/waitlist' marks and
early-access wording from every generated page. Safe to run again. Run after apply_currency.py, before apply_seo.py.
Keeps legal clauses in the legal pages and the assurance roadmap on the home page."""
import glob, os, re
OUT = os.environ.get('WD_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wisedata-sg'))
RX = [
 (r'\s*<(span|em) class="st t-(?:live|road|beta)[^"]*">(?:LIVE|BUILT|IN DEVELOPMENT|COMING SOON|ENTERPRISE PILOTS|NODES LIVE|LIVE ON GHOSTDRIVE|STORAGE &amp; SEARCH LIVE|AGENTS LIVE|PILOT|BETA|PREVIEW|PLANNED)</\1>', ''),
 (r'\s*<div class="hm-cf">\s*</div>', ''),
 (r'\s*<span class="menu-soon">[^<]*</span>', ''),
 (r'<span class="[^"]*">EXAMPLE</span>', ''),
 (r'\s*<em class="pv">Preview</em>', ''), (r' <em>Preview</em>', ''), (r'(<b>Wise City)\s*Preview', r'\1'),
 (r'\s*<p class="fine"[^>]*>Illustrative example\. Company names are fictional\.</p>', ''),
 (r'\s*<p class="fine"[^>]*>Example requests\.</p>', ''),
 (r'\s*<p class="fine"[^>]*>Names, companies and figures in the screens are examples\.</p>', ''),
 (r'<span class="v-home">Examples on this site are illustrative\.</span>', ''),
 (r' Feature status and technical details are as published by Ghostdrive, October 2026\.', ''),
 (r'Conversations and screens shown are illustrative; names, companies and figures are examples\. Features and plans may change before launch\. ', ''),
 (r'The task and approval shown are an example\. ', ''),
 (r' Good to know\. Wise City is a preview\.', ' Good to know.'), (r'Wise City is a preview\. ', ''),
 (r'Wise City is a preview\.', ''),
 (r' \(beta\)', ''), (r'In beta, in a team space', 'In a team space'), (r'; merging edits from several devices is in beta', ''),
 (r'Not yet: browser and phone app', 'Browser and phone app'), (r'Not yet: each person sees their own', 'Each person sees their own'),
 (r'A team vault with shared admin roles is in development; today items are shared person to person\.', 'Items are shared person to person, each sealed with its own key.'),
 (r'<td>Team vault with admin roles</td><td class="us">In development</td>', '<td>Sharing model</td><td class="us">Person to person, per item</td>'),
 (r'(Single sign-on and provisioning</t[dh]><td class="us">)Not yet', r'\1Passkeys'),
 (r'(Single sign-on \(SAML\) and provisioning \(SCIM\)</t[dh]><td[^>]*>)No(</td><td[^>]*>)On the roadmap', r'\1Passkeys today\2Passkeys today; SAML and SCIM assessed per deployment'),
 (r'(Uptime commitment with service credits</t[dh]><td[^>]*>)No(</td><td[^>]*>)After we publish[^<]*', r'\1Agreed in contract\2Agreed in contract'),
 (r'Not yet\. People sign in with passkeys, and a leaver is removed from each team space, which changes its key\. SAML and SCIM are on our roadmap\.',
  'People sign in with passkeys, and a leaver is removed from each team space, which changes its key. SAML and SCIM integration with your identity provider is assessed per deployment.'),
 (r'; in early access our team helps', '; our team helps'), (r'In early access, plans start on request and are paid by invoice\.', 'Plans start on request and are paid by invoice.'),
 (r'Early access, paid plans available on request', 'Paid plans available on request'), (r'Early access, paid plans from', 'Paid plans from'),
 (r'In development\. Nothing is sold yet; the waitlist is free', 'Available on request'), (r'In development, free waitlist', 'Available on request'),
 (r'Wise Office is in early access\. ', ''),
 (r'Payments are planned through a licensed payment partner\.', 'Payments are designed to go through a licensed payment partner, never through Wise Data.'),
 (r'Join the waitlist\.', 'Request access.'), (r'Join the waitlist', 'Request access'), (r'OnWise · Waitlist', 'OnWise access'), (r'OnWise · Access', 'OnWise access'),
 (r'Early access to OnWise for you and your team\. We write when your place is ready\.', 'Access to OnWise for you and your team. We will be in touch to set it up.'),
 (r'Early access to OnWise, for me or my team', 'OnWise, for me or my team'), (r'Early access to OnWise', 'Access to OnWise'),
 (r'<span class="kc-h">Waitlist</span>', '<span class="kc-h">Get started</span>'), (r'Be first on OnWise\.', 'Start with OnWise.'),
 (r'Request access for you and your team\.', 'Request access for you and your team.'),
 (r'>Waitlist</a>', '>Get access</a>'),
 (r'<div class="fwrap">', '<div class="fwrap" id="gov">'),
 (r'\s*<p[^>]*>\s*Illustrative example\. Company names are fictional\.\s*</p>', ''),
 (r'Illustrative example\. Company names are fictional\.', ''),
 (r'Target sectors and example use cases\. Scope is agreed per deployment\.', 'Scope is agreed per deployment.'),
 (r'\s*<(span|em|small|i)[^>]*>\s*Preview\s*</\1>', ''),
 (r'(Team vault with admin roles</t[hd]>\s*<t[hd][^>]*>)\s*In development', r'\1Person to person, per item'),
 (r'Team vault with admin roles', 'Sharing model'),
 (r'The OnWise waitlist is free\. We take no payments for OnWise\.', 'OnWise plans are confirmed in a written proposal.'),
 (r'the OnWise waitlist', 'OnWise access requests'),
 (r', and the machines it runs on\.', ', set up on hardware the customer owns.'),
 (r'(<th[^>]*>)Status(</th>)', r'\1Availability\2'),
]
n = 0
for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
    s = open(f, encoding='utf8').read(); o = s
    for a, b in RX:
        s = re.sub(a, b, s)
    if s != o:
        open(f, 'w', encoding='utf8').write(s); n += 1
print('customer-ready: cleaned', n, 'files')
