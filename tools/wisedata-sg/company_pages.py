"""Company and commercial pages for wisedata.sg: Terms of Service, Refund and Cancellation Policy,
Contact and About. Rendered by build_pages.py with the same template as the legal pages.
These pages give a bank or payment provider (and any customer) the facts it checks on a business website:
who we are, what we sell, at what price, how payment, delivery, cancellation and refunds work, and how to reach us."""

CO = 'Wise Data Pte. Ltd.'
UEN = '202317584K'
ADDR = '883 North Bridge Road, #17-05, Southbank, Singapore 198785'
MAIL = 'be@wisedata.sg'
PHONE = '+65 9021 4767'
TEL = '+6590214767'
EFFECTIVE = '28 November 2026'

terms_service = [
 ('scope', 'Who we are and what these terms cover', f"""
<p>These Terms of Service ("<b>Terms</b>") apply when you buy or use a paid service from {CO} (UEN {UEN}), a company incorporated in Singapore with its registered office at {ADDR} ("<b>Wise Data</b>", "<b>we</b>", "<b>us</b>").</p>
<p>They cover <b>Wise Office</b> plans bought from us, online or by invoice. Other services, such as Ghostdrive Enterprise deployments, Enterprise plans and support, are supplied under a written proposal or order form; where an order form signed by both parties says something different, the order form applies.</p>
<p>Use of the website itself is covered by our <a href="/terms/">Terms of Use</a>. How we handle personal data is covered by our <a href="/privacy/">Privacy Policy</a>.</p>"""),

 ('services', 'What we sell', """
<div class="tw"><table>
<tr><th>Service</th><th>What it is</th><th>Status</th></tr>
<tr><td>Wise Office</td><td>Software as a service: a private AI office with agents, encrypted Drive, Docs, Sign, Meet, Vault, Radar and related apps, used on your own devices and your company's node</td><td>Early access, paid plans available on request</td></tr>
<tr><td>Ghostdrive Enterprise</td><td>Deployment, hardware sourcing and support for encrypted company storage and private AI on your own machines</td><td>Pilots under a written proposal</td></tr>
<tr><td>OnWise</td><td>A messenger for people, AI agents and companies</td><td>In development. Nothing is sold yet; the waitlist is free</td></tr>
<tr><td>Wise Data Centre</td><td>Data centre projects in development</td><td>Not offered for sale on this website. Information only</td></tr>
</table></div>
<p>We do not sell physical goods through the website, and we do not accept investments, deposits or payments for securities through it.</p>
<p>Wise Data does not hold money for customers or transfer money on their behalf. Payment features shown in our products, such as an OnWise wallet or payments in a deal room, are planned to be provided by licensed payment partners under their own terms.</p>"""),

 ('prices', 'Plans and prices', """
<div class="tw"><table>
<tr><th>Plan</th><th>Price</th><th>Billing</th></tr>
<tr><td>Wise Office Solo</td><td>US$369 for one person, for one year</td><td>Paid once a year in advance. Does not renew by itself</td></tr>
<tr><td>Wise Office Membership Plus</td><td>US$369 a month for one company, up to 369 people</td><td>Paid monthly in advance. Renews each month until cancelled</td></tr>
<tr><td>Wise Office Enterprise and larger companies</td><td>As agreed in an order form</td><td>Monthly in US dollars, under the order form</td></tr>
<tr><td>Ghostdrive Enterprise and support</td><td>As quoted in a written proposal</td><td>As set out in the proposal</td></tr>
</table></div>
<p>Prices are in US dollars. Taxes, including Singapore Goods and Services Tax where it applies, are added where the law requires them and shown on the invoice. Current prices are published on <a href="/office/pricing/">wisedata.sg/office/pricing</a>; a change in price applies only from your next billing period, and we tell you at least 30 days before.</p>
<p>AI model costs are not included when you use your own API key with another provider: that provider bills you directly under its own terms.</p>"""),

 ('payment', 'Payment', """
<p>You can pay by card through our payment processor, or by bank transfer against our invoice. Card payments are handled by the processor; we do not see or store your full card number. In early access, plans start on request and are paid by invoice.</p>
<p>Invoices are due within 14 days unless the invoice or order form says otherwise. If a payment is late, we may pause paid features after giving you notice; your encrypted data stays on your own devices and node.</p>"""),

 ('delivery', 'How the service is delivered', """
<p>Wise Office is a digital service. Nothing is shipped. After we receive payment, we activate your plan, usually within 2 business days, and email you the steps to sign in and, for Membership Plus, to start your company's node with your IT team.</p>
<p>The service runs on your devices, on your company's node and through our relay. Files are encrypted on your devices and we never hold the keys: if you lose your 24 recovery words and every signed-in device, no one, including us, can open your vault. Keeping your recovery words safe, and keeping a second copy of anything you cannot lose, is your responsibility.</p>"""),

 ('renewal', 'Renewal and cancellation', """
<ul>
<li><b>Solo</b> runs for the year you paid for and does not renew by itself. There is nothing to cancel.</li>
<li><b>Membership Plus</b> renews each month. You can cancel at any time by emailing us at be@wisedata.sg; it stays active until the end of the month you have paid for, and nothing more is charged.</li>
<li><b>Enterprise and proposals</b> renew and end as set out in the order form.</li>
</ul>
<p>Refunds are covered by our <a href="/refunds/">Refund and Cancellation Policy</a>.</p>"""),

 ('use', 'Your use of the service', """
<p>You must use the service lawfully and must not use it to send spam, to break the law or others' rights, to attack or probe systems without permission, or to process data you have no right to process. You are responsible for the people you invite into your workspace and for the rules you set for your agents.</p>
<p>Agents prepare work; a person approves what matters. Payments, sending to new recipients, signing in and deleting outside the vault always wait for a person. AI output can be wrong: review it before you rely on it, and do not use it as your only basis for legal, medical, financial or safety-critical decisions.</p>"""),

 ('availability', 'Availability and changes', """
<p>Wise Office is in early access. We work to keep it available but do not commit to an uptime level unless an order form says so. We may improve or change features; if we remove a feature that is central to a plan you have paid for, you may cancel and receive a refund of the unused part of your current period.</p>"""),

 ('liability', 'Liability', """
<p>To the fullest extent permitted by law, we are not liable for indirect or consequential loss, or loss of profit, revenue or data, and our total liability in connection with the service in any 12 months is limited to the fees you paid us for it in those 12 months. Nothing in these Terms limits liability that cannot be limited under Singapore law, including for fraud, or for death or personal injury caused by negligence.</p>"""),

 ('ending', 'Suspension and ending', """
<p>We may suspend or end the service if you seriously or repeatedly breach these Terms, or if the law requires it, after giving notice where we reasonably can. You may stop using the service at any time. When the service ends, your encrypted data stays on your devices and node; we keep invoices and billing records as the law requires.</p>"""),

 ('law', 'Governing law', """
<p>These Terms are governed by the laws of Singapore, and the courts of Singapore have jurisdiction over any dispute. A person who is not a party to these Terms has no right under the Contracts (Rights of Third Parties) Act 2001 to enforce them.</p>"""),

 ('contact', 'Contact', f"""
<div class="box"><p>{CO}<br>UEN {UEN}<br>{ADDR}<br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Phone: <a href="tel:{TEL}">{PHONE}</a></p></div>"""),
]

refunds = [
 ('summary', 'In short', """
<ul>
<li>Changed your mind? Ask within <b>14 days</b> of your first payment for a plan and we refund it in full.</li>
<li>Membership Plus can be cancelled at any time; it ends at the end of the month you paid for.</li>
<li>Charged twice or charged the wrong amount? We refund the difference in full, whenever you tell us.</li>
<li>The OnWise waitlist is free. We take no payments for OnWise or for the Wise Data seed round through this website.</li>
</ul>"""),

 ('plans', 'Refunds by plan', """
<div class="tw"><table>
<tr><th>Plan</th><th>Cancellation</th><th>Refund</th></tr>
<tr><td>Wise Office Solo (yearly, paid once)</td><td>No renewal, so nothing to cancel</td><td>Full refund if you ask within 14 days of payment. After 14 days, no refund for the rest of the year, unless the law requires one or we fail to provide the service</td></tr>
<tr><td>Wise Office Membership Plus (monthly)</td><td>Cancel at any time; the plan ends at the end of the paid month</td><td>Full refund of your first monthly payment if you ask within 14 days of it. Later months are not refunded for part of a month</td></tr>
<tr><td>Enterprise, Ghostdrive Enterprise and proposals</td><td>As set out in the order form</td><td>As set out in the order form. Where the order form is silent, this policy applies</td></tr>
</table></div>"""),

 ('ours', 'When we are at fault', """
<p>If we cannot provide a service you have paid for, if we remove a feature central to your plan, or if a technical problem on our side keeps you from using it for a significant part of a billing period, we refund the unused part of that period, or the whole of it where that is fair.</p>"""),

 ('how', 'How to ask for a refund or cancel', f"""
<ol>
<li>Email <a href="mailto:{MAIL}">{MAIL}</a> from the address on your account, with your company name, the plan and the invoice number.</li>
<li>We confirm within 3 business days.</li>
<li>Approved refunds are paid to the original payment method, or by bank transfer for invoices paid that way, within 10 business days. Your bank or card issuer may take a few more days to show it.</li>
</ol>
<p>Refunds are made in the currency of the payment. We do not charge a fee for refunds; we cannot control fees your own bank or card issuer may charge.</p>"""),

 ('law', 'Your rights under the law', """
<p>This policy does not take away any right you have under Singapore law, including under the Consumer Protection (Fair Trading) Act 2003 where it applies to you.</p>"""),

 ('contact', 'Contact', f"""
<div class="box"><p>{CO}<br>UEN {UEN}<br>{ADDR}<br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Phone: <a href="tel:{TEL}">{PHONE}</a></p></div>"""),
]

contact = [
 ('company', 'Company', f"""
<div class="box"><p><b>{CO}</b><br>Company registration number (UEN): {UEN}<br>Registered address: {ADDR}<br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Phone: <a href="tel:{TEL}">{PHONE}</a><br>Website: <a href="https://wisedata.sg/">wisedata.sg</a></p></div>
<p>We answer the phone and email on business days, Monday to Friday, 9:00 to 18:00 Singapore time (GMT+8). Email replies usually come within 2 business days.</p>"""),

 ('topics', 'Where to send what', f"""
<div class="tw"><table>
<tr><th>Topic</th><th>How to reach us</th></tr>
<tr><td>A Wise Office demo, plans and billing</td><td><a href="/office/#start">Book a demo</a>, or email <a href="mailto:{MAIL}">{MAIL}</a></td></tr>
<tr><td>Cancellation or a refund</td><td>Email <a href="mailto:{MAIL}">{MAIL}</a> with your invoice number. See the <a href="/refunds/">Refund and Cancellation Policy</a></td></tr>
<tr><td>A Ghostdrive Enterprise pilot</td><td><a href="/ghostdrive/#gd-pilot">Book a pilot</a></td></tr>
<tr><td>Early access to OnWise, and seed round news</td><td><a href="/onwise/#wee-beta">Join the waitlist</a></td></tr>
<tr><td>Wise Data Centre information for qualified investors</td><td><a href="/datacentre/#dc-brief">Request a briefing</a></td></tr>
<tr><td>Personal data and privacy requests</td><td>Our Data Protection Officer, at <a href="mailto:{MAIL}">{MAIL}</a>. See the <a href="/privacy/">Privacy Policy</a></td></tr>
<tr><td>A security issue</td><td>Email <a href="mailto:{MAIL}">{MAIL}</a> with "Security" in the subject</td></tr>
</table></div>"""),
]

about = [
 ('who', 'Who we are', f"""
<p>{CO} is a Singapore company (UEN {UEN}) that builds private AI infrastructure for businesses: software that lets a company use AI on its own data without handing that data to someone else, and the machines and data centres it runs on.</p>
<p>We serve companies in Singapore and Southeast Asia, from founders and professional firms to larger teams that need to keep client data under their own control.</p>"""),

 ('products', 'What we offer', """
<div class="tw"><table>
<tr><th>Product</th><th>What it does</th><th>Status</th></tr>
<tr><td><a href="/office/">Wise Office</a></td><td>A private AI office: agents research and draft from a company's encrypted files, and a person approves what matters</td><td>Early access, paid plans from US$369</td></tr>
<tr><td><a href="/ghostdrive/">Ghostdrive Enterprise</a></td><td>Encrypted company storage and memory for AI, deployed on the company's own machines</td><td>Pilots</td></tr>
<tr><td><a href="/onwise/">OnWise</a></td><td>A messenger for a team, its AI agents and the companies it works with</td><td>In development, free waitlist</td></tr>
<tr><td><a href="/datacentre/">Wise Data Centre</a></td><td>Modular AI data centre projects in Johor, Malaysia and Indonesia</td><td>Projects in development, information only</td></tr>
</table></div>"""),

 ('money', 'How we earn', """
<p>We earn from subscriptions to Wise Office, from deployment, hardware and support fees for Ghostdrive Enterprise, and, once it launches, from OnWise plans. Prices for Wise Office are published on our <a href="/office/pricing/">pricing page</a>; other services are quoted in a written proposal.</p>"""),

 ('policies', 'Policies', """
<ul>
<li><a href="/terms-of-service/">Terms of Service</a>: buying and using our paid services</li>
<li><a href="/refunds/">Refund and Cancellation Policy</a></li>
<li><a href="/privacy/">Privacy Policy</a>, under Singapore's Personal Data Protection Act 2012</li>
<li><a href="/terms/">Terms of Use</a> of this website, <a href="/cookies/">Cookie Policy</a> and <a href="/legal/">Legal Notice</a></li>
</ul>"""),

 ('contact', 'Contact', f"""
<div class="box"><p>{CO}<br>UEN {UEN}<br>{ADDR}<br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Phone: <a href="tel:{TEL}">{PHONE}</a></p></div>"""),
]

# slug: (title, intro, items, eyebrow)
SPECS = {
    'terms-of-service': ('Terms of Service', 'The terms for buying and using Wise Data\'s paid services, including Wise Office plans, prices, payment, delivery, renewal and cancellation.', terms_service, 'Legal'),
    'refunds': ('Refund and Cancellation Policy', 'How cancellations and refunds work for Wise Office and other Wise Data services.', refunds, 'Legal'),
    'contact': ('Contact', 'How to reach Wise Data Pte. Ltd.: email, registered address, company registration number and where to send each kind of request.', contact, 'Company'),
    'about': ('About Wise Data', 'Wise Data Pte. Ltd. is a Singapore company building private AI infrastructure: Wise Office, Ghostdrive Enterprise, OnWise and Wise Data Centre.', about, 'Company'),
}
