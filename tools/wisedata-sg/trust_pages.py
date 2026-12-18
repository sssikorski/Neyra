"""Trust and due-diligence pages for wisedata.sg: Trust Center, Government and public sector,
Security and vulnerability disclosure, Subprocessors, Data Processing Agreement summary.
Rendered by build_trust.py with the legal-page template of build_pages.py.

Claim discipline (see compliance/claims-register.md): no certification, completed audit or compliance is claimed.
Every statement here must match what is implemented; limits are stated next to the capability they limit."""

EFFECTIVE = '6 December 2026'
MAIL = 'be@wisedata.sg'  # the one company address, used for every topic


def mail(addr):
    return '<a href="mailto:%s">%s</a>' % (addr, addr)


STATUS_BOX = """<div class="box"><p><b>Assurance status, December 2026.</b> Wise Data holds no independent security certification,
and no independent audit has been completed. The programme has started: a penetration test is being scoped and ISO/IEC 27001
preparation is under way. We aim to complete independent audits by March 2027. This page describes what is implemented today, including its limits, so that your team can decide
whether to take us into a full technical and legal due diligence.</p></div>"""

# Data-flow diagram: where content is readable, and what crosses each boundary.
FLOW_SVG = """<figure class="flow" role="img" aria-labelledby="flow-cap">
<svg viewBox="0 0 760 400" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="IBM Plex Sans, Arial, sans-serif">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#7B97FF"/></marker></defs>
<rect x="10" y="10" width="470" height="380" rx="16" fill="#0A0E19" stroke="#2C55F0" stroke-dasharray="6 5"/>
<text x="30" y="40" fill="#7B97FF" font-size="13" letter-spacing="1.5">INSIDE THE CUSTOMER’S BOUNDARY</text>
<rect x="30" y="64" width="190" height="112" rx="12" fill="#12205A" stroke="#7B97FF"/>
<text x="46" y="92" fill="#fff" font-size="16" font-weight="600">User devices</text>
<text x="46" y="116" fill="#C9CFDF" font-size="13">Keys generated here</text>
<text x="46" y="136" fill="#C9CFDF" font-size="13">Sealed with AES-256-GCM</text>
<text x="46" y="154" fill="#C9CFDF" font-size="13">before anything moves</text>
<rect x="270" y="64" width="190" height="112" rx="12" fill="#12205A" stroke="#7B97FF"/>
<text x="286" y="92" fill="#fff" font-size="16" font-weight="600">Customer node</text>
<text x="286" y="116" fill="#C9CFDF" font-size="13">Hardware the customer</text>
<text x="286" y="136" fill="#C9CFDF" font-size="13">owns and funds. Stores</text>
<text x="286" y="154" fill="#C9CFDF" font-size="13">sealed blocks</text>
<rect x="270" y="228" width="190" height="112" rx="12" fill="#12205A" stroke="#7B97FF"/>
<text x="286" y="256" fill="#fff" font-size="16" font-weight="600">Local AI model</text>
<text x="286" y="280" fill="#C9CFDF" font-size="13">Runs on the node. Reads</text>
<text x="286" y="300" fill="#C9CFDF" font-size="13">content only for tasks</text>
<text x="286" y="320" fill="#C9CFDF" font-size="13">a user or policy allows</text>
<rect x="30" y="228" width="190" height="112" rx="12" fill="#0A0E19" stroke="#5B6378"/>
<text x="46" y="256" fill="#fff" font-size="16" font-weight="600">Approval</text>
<text x="46" y="280" fill="#C9CFDF" font-size="13">Payments, new recipients,</text>
<text x="46" y="300" fill="#C9CFDF" font-size="13">access changes, deletions</text>
<text x="46" y="320" fill="#C9CFDF" font-size="13">wait for a person</text>
<path d="M220 120H262" stroke="#7B97FF" stroke-width="2" marker-end="url(#ar)" marker-start="url(#ar)"/>
<path d="M365 176V220" stroke="#7B97FF" stroke-width="2" marker-end="url(#ar)" marker-start="url(#ar)"/>
<path d="M125 176V220" stroke="#5B6378" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ar)"/>
<rect x="540" y="64" width="200" height="112" rx="12" fill="#0A0E19" stroke="#5B6378"/>
<text x="556" y="92" fill="#fff" font-size="16" font-weight="600">Wise Data relay</text>
<text x="556" y="116" fill="#C9CFDF" font-size="13">Discovery and sealed</text>
<text x="556" y="136" fill="#C9CFDF" font-size="13">message forwarding. Sees</text>
<text x="556" y="154" fill="#C9CFDF" font-size="13">metadata, not content</text>
<rect x="540" y="228" width="200" height="126" rx="12" fill="#0A0E19" stroke="#5B6378" stroke-dasharray="4 4"/>
<text x="556" y="256" fill="#fff" font-size="16" font-weight="600">Optional outside</text>
<text x="556" y="276" fill="#fff" font-size="16" font-weight="600">services</text>
<text x="556" y="300" fill="#C9CFDF" font-size="13">Only if the customer turns</text>
<text x="556" y="320" fill="#C9CFDF" font-size="13">them on. They read what</text>
<text x="556" y="338" fill="#C9CFDF" font-size="13">they are sent</text>
<path d="M460 110H532" stroke="#7B97FF" stroke-width="2" marker-end="url(#ar)" marker-start="url(#ar)"/>
<text x="470" y="100" fill="#9AA2B8" font-size="11">sealed</text>
<path d="M460 290H532" stroke="#5B6378" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ar)"/>
<text x="470" y="280" fill="#9AA2B8" font-size="11">readable</text>
</svg>
<figcaption id="flow-cap">Where content can be read. Solid lines carry sealed data; dashed lines carry data the receiver can read.
Inside the dashed boundary, everything runs on hardware the customer owns.</figcaption>
</figure>"""

trust = [
 ('status', 'Where we stand', STATUS_BOX + """
<p>This Trust Center is the starting point for a security, privacy or procurement review. It links to the documents a
reviewer usually asks for first, and says which ones are available now and which are still being written.</p>
<div class="tw"><table>
<tr><th>Document</th><th>Availability</th></tr>
<tr><td>Architecture and data-flow description (this page)</td><td>Public</td></tr>
<tr><td><a href="/security/">Vulnerability disclosure policy</a> and <a href="/.well-known/security.txt">security.txt</a></td><td>Public</td></tr>
<tr><td><a href="/subprocessors/">Subprocessor list</a></td><td>Public</td></tr>
<tr><td><a href="/dpa/">Data Processing Agreement</a>: summary of terms</td><td>Public. Full template on request</td></tr>
<tr><td>Security overview with key management and metadata exposure, per deployment</td><td>Under NDA</td></tr>
<tr><td>Completed security questionnaire (for example CAIQ or your own)</td><td>On request</td></tr>
<tr><td>Penetration test summary</td><td>After the first independent test. Not available yet</td></tr>
<tr><td>Certificates (ISO/IEC 27001 and others)</td><td>None held</td></tr>
</table></div>
<p>Write to """ + mail(MAIL) + """ for documents under NDA or a due-diligence call.</p>"""),

 ('architecture', 'Where things run', """
<p>Wise Data supplies software and sets it up. The hardware belongs to the customer: an Apple Mac mini for entry
workloads, an NVIDIA DGX Spark for larger local models, or multi-node GPU servers. Wise Data does not host customer data,
operate customer infrastructure or rent compute.</p>
""" + FLOW_SVG + """
<div class="tw"><table>
<tr><th>Component</th><th>Who runs it</th><th>What it can read</th></tr>
<tr><td>User devices</td><td>Customer</td><td>Everything the signed-in user is allowed to open. Keys are created and kept here</td></tr>
<tr><td>Customer node</td><td>Customer, on hardware it owns</td><td>Stores sealed blocks. Its local model reads content only while carrying out a task that a user or a policy allows</td></tr>
<tr><td>Wise Data relay</td><td>Wise Data</td><td>Sealed traffic only. Sees connection metadata: the recipient’s identifier, IP addresses, times and size classes. The sender travels inside the seal. Does not store message or file content</td></tr>
<tr><td>Web search for agents (optional)</td><td>Brave Search, through the relay</td><td>The search words. Not the user’s identity or files</td></tr>
<tr><td>Outside AI models (optional)</td><td>A provider the customer chooses and contracts with</td><td>The prompts and context sent to it. Off unless the customer connects one</td></tr>
</table></div>"""),

 ('cryptography', 'Cryptography', """
<ul>
<li><b>Content:</b> AES-256-GCM, applied on the user’s device before a file or message moves.</li>
<li><b>Key establishment:</b> hybrid X25519 with ML-KEM-768 (NIST FIPS 203) in supported sealed-sharing flows. Other flows use classical key establishment; the scope is listed per deployment.</li>
<li><b>Signatures:</b> hybrid post-quantum ML-DSA-65 (NIST FIPS 204) together with Ed25519 on origin records anchored in the ledger, live since 10 December 2026 and checked against the official test vectors. Identity signatures use Ed25519 and move to the same hybrid next.</li>
<li><b>Transport:</b> TLS on every connection, in addition to the content encryption above.</li>
<li><b>Open review:</b> the underlying cryptographic core is published under the Apache-2.0 or MIT licence. The applications are not open source.</li>
</ul>
<p>We describe the system as designed for the post-quantum transition. We do not describe any part of it as quantum-proof,
and installing it does not make a customer’s other systems post-quantum.</p>"""),

 ('keys', 'Keys and recovery', """
<ul>
<li>Keys are generated on the user’s device. Wise Data never receives them and cannot decrypt customer content.</li>
<li>A user recovers access with 24 recovery words. If the words and every signed-in device are lost, nobody, including Wise Data, can open that user’s data.</li>
<li>If an organisation needs a recovery path that does not depend on one person, raise it when the deployment is scoped. What is agreed is written into that deployment’s security overview.</li>
</ul>"""),

 ('ai', 'AI agents and human control', """
<ul>
<li>Each agent has defined permissions, tools and data scope. It works from the files it has been given access to.</li>
<li>Sending, sharing, deleting, payments, signing in and running tools wait for a person to approve them, every time.</li>
<li>One control stops every agent in the workspace.</li>
<li>Agent steps and approvals are recorded in an activity trail the customer can review.</li>
<li>AI output can be wrong. Agents prepare work; an accountable person decides.</li>
</ul>"""),

 ('limits', 'Known limits', """
<p>A reviewer should know these before anything else:</p>
<ul>
<li>The relay sees connection metadata, as described above. Content stays sealed.</li>
<li>Hybrid post-quantum protection covers key exchange in supported flows and signatures on origin records. Identity signatures, device linking and call key exchange are still classical.</li>
<li>Wise Sign produces a signature record with a verifiable trail. It is not a qualified electronic signature under eIDAS or a secure electronic signature under Singapore’s Electronic Transactions Act.</li>
<li>Some components of the underlying storage network are at pilot stage. Which of them a deployment uses is stated in its security overview.</li>
<li>When a customer connects an outside AI model, that provider can read the prompts and context it receives.</li>
</ul>"""),

 ('contacts', 'Contact', """
<p>One address for everything: """ + mail(MAIL) + """. For a security issue, put “Security” in the subject;
for personal data, “Privacy”; for documents under NDA or a questionnaire, “Due diligence”.</p>"""),
]

government = [
 ('why', 'Why public institutions look at this', """
<p>Government records often have to stay confidential for decades. Encrypted data intercepted today can be stored and
attacked later, once capable quantum computers exist. At the same time, AI is moving into casework, archives and
correspondence, and institutions need to decide where models run and who can read what they read.</p>
<p>Wise Data sets up private AI and device-side encryption on hardware the institution owns, inside its own walls, and
designs each layer for the post-quantum transition. We do not host government data and do not rent compute.</p>"""),

 ('uses', 'Use cases', """
<div class="tw"><table>
<tr><th>Use</th><th>What it means in practice</th></tr>
<tr><td>Inter-agency exchange</td><td>Documents sealed on the sender’s device before they move, with hybrid post-quantum key establishment in supported sharing flows</td></tr>
<tr><td>AI on closed archives</td><td>A local model on the institution’s hardware reads policy files and records. Nothing goes to an outside AI service unless the institution connects one</td></tr>
<tr><td>Drafts, not decisions</td><td>Agents prepare briefs, procurement reviews and replies. Decisions and signatures stay with an accountable official</td></tr>
<tr><td>Long-lived records</td><td>Records that must stay confidential for years are encrypted on the device, with keys the institution holds</td></tr>
<tr><td>In-country deployment</td><td>Everything runs on hardware in the institution’s own premises or data centre, in its own jurisdiction</td></tr>
<tr><td>Evidence for review</td><td>Approvals and agent steps are recorded so auditors can see who allowed what</td></tr>
</table></div>"""),

 ('dd', 'What we provide for due diligence', """
<ul>
<li>Architecture, data-flow and key-management documentation, with metadata exposure stated separately from content.</li>
<li>The <a href="/subprocessors/">subprocessor list</a>, the <a href="/dpa/">Data Processing Agreement</a> and the <a href="/security/">vulnerability disclosure policy</a>.</li>
<li>Answers to your security questionnaire, and a technical session with your security team.</li>
<li>A pilot on your own hardware, scoped so that no production data is needed to evaluate it.</li>
</ul>
<p>Documents beyond this site are shared under NDA. Write to """ + mail(MAIL) + """, or use the
<a href="/#gov">government enquiry form</a>.</p>"""),

 ('pilot', 'How a pilot works', """
<p>We supply the technology; it runs in your network, under your control. You deploy it on your own servers and run the
tests, penetration test and state assessment you need. We support that work as the developer.</p>
<div class="tw"><table>
<tr><th>We provide</th><th>You do</th></tr>
<tr><td>The technology: device-side encryption, post-quantum protection, storage with proofs of storage, and a ledger of record set up for your network</td><td>Deploy it on your own servers, in your own network</td></tr>
<tr><td>Help building the infrastructure: storage nodes, relays, ledger nodes and validators</td><td>Run the test environment and manage your staff’s access</td></tr>
<tr><td>Test tools: more than 2,500 automated tests in the core packages, a speed test for your hardware and a health check for every node</td><td>Run your own tests, an independent penetration test and any state assessment you need</td></tr>
<tr><td>Documentation and source code for an accredited assessment, under NDA</td><td>Choose the laboratory and the certification body</td></tr>
</table></div>
<p>The success criteria we propose to test against: every critical access, revocation and logging scenario passes; no
unresolved critical or high vulnerabilities; data loss of no more than four hours and recovery within eight hours; and no
outside connection you have not agreed. Load, recovery times and speed on your hardware have not been measured yet. We
measure them in the pilot rather than promise them in advance.</p>
<p>What is still to be built is staged openly. Before a pilot starts: an isolated build in which every connection goes only
to addresses you set. During the pilot: organisational key recovery that needs several administrators, an admin console,
event export to your SIEM, full export and verified deletion. Before rollout: signed builds, directory integration
(AD/LDAP), qualified electronic signatures and an independent audit. We acknowledge a vulnerability report within three
business days and aim to fix a critical one within 14 days.</p>"""),

 ('jurisdictions', 'Assessments by jurisdiction', STATUS_BOX + """
<div class="tw"><table>
<tr><th>Jurisdiction</th><th>Frameworks we are assessing against</th><th>Status</th></tr>
<tr><td>Singapore</td><td>PDPA; IMDA Data Protection Trustmark (SS 714:2025); CSA Cyber Essentials and Cyber Trust (SS 712:2025); mapping to agency requirements under the Government’s IM8 manual; AI Verify testing framework</td><td>PDPA review started. The rest planned</td></tr>
<tr><td>European Union and Austria</td><td>GDPR, including transfer safeguards; NIS 2 as implemented in Austria (NISG 2026) for supplier requirements passed down by customers; EU AI Act role and risk mapping</td><td>Planned. Assessment first, then local legal advice</td></tr>
<tr><td>Indonesia</td><td>Personal Data Protection Law (UU PDP); electronic system operator (PSE) registration where it applies; SPBE requirements for government electronic systems</td><td>Planned. Assessment first, then local legal advice</td></tr>
<tr><td>Across all</td><td>ISO/IEC 27001; SOC 2 Type II report; ISO/IEC 42001 for AI management</td><td>ISO/IEC 27001 preparation started. The rest planned</td></tr>
</table></div>
<p>Frameworks are named as targets of assessment, not as claims of compliance. A supplier certificate does not by itself
certify a customer’s deployment. We do not give legal advice.</p>"""),
]

security = [
 ('report', 'How to report a vulnerability', """
<p>If you believe you have found a security vulnerability in a Wise Data website, application or service, please write to
""" + mail(MAIL) + """ with “Security” in the subject. Include:</p>
<ul>
<li>what is affected (URL, application and version, or component);</li>
<li>the steps to reproduce it, and what an attacker could achieve;</li>
<li>any proof-of-concept code, screenshots or logs; and</li>
<li>how we can reach you, and whether you want to be credited.</li>
</ul>
<p>Please do not put customer data or personal data in your report. If you came across any, tell us what kind and stop there.</p>"""),

 ('commitments', 'What we commit to', """
<ul>
<li>We acknowledge your report within three business days.</li>
<li>We give you a first assessment within ten business days, and keep you informed until the issue is resolved.</li>
<li>We agree a disclosure date with you. Our default is 90 days from the report, or earlier once a fix is available.</li>
<li>With your permission, we credit you when we publish the fix.</li>
</ul>
<p>We do not run a paid bug bounty at present.</p>"""),

 ('safe-harbour', 'Good-faith research', """
<p>We will not take legal action against, or ask a law-enforcement agency to act against, anyone who in good faith:</p>
<ul>
<li>tests only systems in scope and only to the extent needed to show the issue;</li>
<li>avoids privacy violations, data destruction and service disruption;</li>
<li>does not access, keep or share data that is not theirs beyond the minimum needed to show the issue; and</li>
<li>gives us reasonable time to fix the issue before telling anyone else.</li>
</ul>
<p>This statement cannot authorise testing of systems that belong to others, including our customers’ own nodes and the
services of our providers. Ask the owner first.</p>"""),

 ('scope', 'Scope', """
<div class="tw"><table>
<tr><th>In scope</th><th>Out of scope</th></tr>
<tr><td>wisedata.sg and its pages and forms; Wise Office, OnWise and the Wise Data relay; the published cryptographic core as used in our applications</td>
<td>Denial-of-service and load testing; social engineering and phishing of our staff; physical attacks; customer-owned nodes and devices without the customer’s written permission; findings that need a rooted or compromised device; reports from automated scanners with no demonstrated impact</td></tr>
</table></div>"""),

 ('securitytxt', 'Machine-readable contact', """
<p>Our contact details are also published in <a href="/.well-known/security.txt">/.well-known/security.txt</a>, following RFC 9116.</p>"""),
]

subprocessors = [
 ('about', 'About this list', """
<p>This list names the third parties that may process personal data on behalf of Wise Data, what they process and where.
Customer content in Wise Office and OnWise is encrypted on the customer’s devices; none of the providers below can read it.</p>
<p>We give customers with a Data Processing Agreement at least 30 days’ notice before adding or replacing a subprocessor that
processes their personal data. Write to """ + mail(MAIL) + """ to receive notices.</p>"""),

 ('company', 'Website and company operations', """
<div class="tw"><table>
<tr><th>Provider</th><th>Purpose</th><th>Data</th><th>Location</th></tr>
<tr><td>GitHub, Inc.</td><td>Hosting of this website (GitHub Pages)</td><td>Visitors’ IP addresses and request logs, kept by GitHub</td><td>United States</td></tr>
<tr><td>Web3Forms</td><td>Delivers the website’s contact, pilot and government enquiry forms to our inbox</td><td>What you enter in a form: name, organisation, email, country, message</td><td>Outside Singapore; see the provider’s terms</td></tr>
<tr><td>Spaceship (Spacemail)</td><td>Business email</td><td>Emails we send and receive</td><td>Outside Singapore; see the provider’s terms</td></tr>
<tr><td>Exabytes</td><td>Domain registration and DNS</td><td>Registration contact details</td><td>See the provider’s terms</td></tr>
<tr><td>Stripe, Inc.</td><td>Card payments for paid plans, once card billing opens</td><td>Billing name, email and payment details. We do not see full card numbers</td><td>United States and others</td></tr>
</table></div>"""),

 ('service', 'Inside the service', """
<div class="tw"><table>
<tr><th>Provider</th><th>Purpose</th><th>Data</th><th>When</th></tr>
<tr><td>Brave Software, Inc. (Brave Search API)</td><td>Web search for research agents</td><td>Search words, sent through our relay without the user’s identity</td><td>Only when web research is turned on</td></tr>
<tr><td>Outside AI model provider chosen by the customer</td><td>Model inference</td><td>Prompts and context sent to it</td><td>Only when the customer connects one, under the customer’s own contract with that provider</td></tr>
</table></div>
<p>The hosting provider and region of the Wise Data relay are stated in each deployment’s security overview. The relay forwards
sealed traffic and sees connection metadata only.</p>"""),
]

dpa = [
 ('roles', 'Roles', """
<p>For customer content in Wise Office and OnWise, the customer decides what is processed and why. Because content is
encrypted on the customer’s devices with keys Wise Data never receives, Wise Data cannot read it.</p>
<p>Where Wise Data does process personal data for a customer (for example connection metadata at the relay, account
details and support requests), it acts as a <b>data intermediary</b> under Singapore’s PDPA and as a <b>processor</b> under
the GDPR, and the Data Processing Agreement applies.</p>"""),

 ('terms', 'What the agreement covers', """
<ul>
<li>Processing only on the customer’s documented instructions, for the purposes in the order form.</li>
<li>Confidentiality obligations on everyone at Wise Data who handles the data.</li>
<li>Security measures, described in an annex and kept up to date.</li>
<li>Subprocessors: the current <a href="/subprocessors/">list</a>, 30 days’ notice of changes, and the right to object.</li>
<li>Breach notification to the customer without undue delay, with the information the customer needs for its own notifications to the PDPC, a supervisory authority or individuals.</li>
<li>Help with individuals’ requests and with impact assessments.</li>
<li>Return or deletion of personal data when the service ends.</li>
<li>Audit: documentation and questionnaires first; an on-site or third-party audit by agreement.</li>
<li>International transfers: PDPA transfer limitation, and EU Standard Contractual Clauses where the GDPR applies.</li>
</ul>"""),

 ('request', 'How to get it', """
<p>Write to """ + mail(MAIL) + """ for the full template. We sign it with the order form, and we will review a
customer’s own data processing terms instead where a public body or regulated firm requires its own.</p>"""),
]

deployment = [
 ('patterns', 'Deployment patterns', """
<p>Wise Data helps design and configure the compute, models and deployment setup for your AI workloads, based on performance,
security, data-location and operating requirements. The patterns available today all run on hardware the customer owns:</p>
<div class="tw"><table>
<tr><th>Pattern</th><th>Typical use</th></tr>
<tr><td>Apple Mac mini</td><td>Entry workloads and a first workflow pilot</td></tr>
<tr><td>NVIDIA DGX Spark</td><td>Larger local models for a team or department</td></tr>
<tr><td>Multi-node GPU servers</td><td>Larger organisations, heavier workloads or isolated deployments</td></tr>
</table></div>
<p>The pattern for your company is proposed after workflow scoping. We do not host customer data, operate customer infrastructure or rent compute.</p>"""),

 ('operations', 'Hardware, operations and cost', """
<ul>
<li><b>Hardware:</b> owned and funded by the customer, bought from its own supplier.</li>
<li><b>Operations:</b> the customer’s IT runs the hardware. Wise Data supplies the software, sets it up with your IT and supports it as agreed in the deployment scope.</li>
<li><b>Models:</b> local models run on the customer’s hardware. Outside AI models are optional, off unless the customer connects one, and contracted by the customer with a provider it chooses.</li>
<li><b>Costs:</b> the Wise Office subscription, the hardware, implementation and support work, and any outside AI usage are separate cost lines. See <a href="/office/pricing/#cost">the full cost model</a>.</li>
</ul>"""),

 ('questions', 'Security and deployment overview', """
<p>Plain answers to the questions a buyer usually asks first. The <a href="/trust/">Trust Center</a> gives the exact technical scope; where the two differ, the Trust Center applies.</p>
<div class="tw"><table>
<tr><th>Question</th><th>Answer</th></tr>
<tr><td>1. What data is stored, processed and transmitted?</td><td>Files and messages are encrypted on the user’s device before they move. The customer node stores sealed blocks. Its local model reads content only while carrying out a task that a user or a policy allows. The Wise Data relay forwards sealed traffic</td></tr>
<tr><td>2. Where are files, prompts, indexes, logs and outputs kept?</td><td>Files and outputs are kept in the customer’s encrypted workspace, on its devices and node. Prompts to a local model stay on the customer’s hardware. The exact location of search indexes and logs is stated per deployment in its security overview</td></tr>
<tr><td>3. Who controls the encryption keys?</td><td>The customer. Keys are generated on the user’s device. Wise Data never receives them and cannot decrypt customer content</td></tr>
<tr><td>4. What can Wise Data personnel access?</td><td>Not customer content. The relay sees connection metadata: the recipient’s identifier, IP addresses, times and size classes. Any access to customer hardware during setup or support is granted by the customer’s IT and agreed in the deployment scope</td></tr>
<tr><td>5. Which outside model providers may receive prompts or context?</td><td>Only a provider the customer chooses and connects. It can read the prompts and context it receives. Optional web search for agents sends the search words through the relay to Brave Search</td></tr>
<tr><td>6. How are identity, roles, permissions and approvals enforced?</td><td>People sign in with passkeys. Each agent has defined permissions, tools and data scope. Sending, sharing, deleting, payments, signing in and running tools wait for a person, every time. One control stops every agent. Removing a person from a team space changes its key</td></tr>
<tr><td>7. What audit logs exist?</td><td>Agent steps and approvals are recorded in an activity trail the customer can review. Use of AI beyond the device is logged in the user’s vault. Signature steps in Wise Sign are recorded in a verifiable trail</td></tr>
<tr><td>8. Which cryptography is used where?</td><td>AES-256-GCM for content on the device. Hybrid X25519 with ML-KEM-768 key establishment in supported sealed-sharing flows; other flows are classical. Hybrid ML-DSA-65 with Ed25519 signatures on origin records only. TLS on every connection</td></tr>
<tr><td>9. Which audits, certifications and tests are complete?</td><td>None is complete, and no certification is held. A penetration test is being scoped and ISO/IEC 27001 preparation is under way. We aim to complete independent audits by March 2027</td></tr>
<tr><td>10. Which documents can be shared?</td><td>Public: the Trust Center, vulnerability disclosure policy, subprocessor list and DPA summary. Under NDA: a security overview per deployment, with key management and metadata exposure. On request: a completed security questionnaire and the full DPA template</td></tr>
</table></div>
<p>Deployment and data controls depend on the selected architecture. Write to """ + mail(MAIL) + """ with “Due diligence” in the subject to discuss deployment requirements.</p>"""),
]

measure = [
 ('principle', 'What we measure, and why', """
<p>We start with how a task is done today, configure one focused workflow, and compare the result against measures agreed
before work starts. The aim is a decision based on evidence: expand, change or stop.</p>
<p>We do not yet publish customer results. Examples on this site, such as the board-pack walkthrough on the home page, are
labelled as illustrative and are not customer cases.</p>"""),

 ('baseline', 'The baseline', """
<p>Before anything is configured, we record how the work is performed now, where it can be measured:</p>
<ul>
<li><b>Time:</b> how long one task takes to prepare, end to end.</li>
<li><b>Volume:</b> how many tasks a month, and how many people are involved.</li>
<li><b>Review effort:</b> how much time reviewers spend checking and correcting.</li>
<li><b>Exceptions:</b> the rate of errors, rework and cases that need escalation.</li>
<li><b>Operating cost:</b> the labour cost of the workflow today. Our <a href="/office/pricing/#calc">workflow cost calculator</a> gives a first estimate.</li>
</ul>"""),

 ('evaluation', 'The evaluation', """
<ul>
<li>Like-for-like tasks are compared: the same kind of work, before and during the pilot.</li>
<li>People review the quality of the output and every exception. Accuracy is judged by the team that owns the work.</li>
<li>Acceptance criteria are agreed in writing before work starts. “The customer is satisfied” is not a criterion.</li>
<li>The scope does not grow during the pilot without your agreement.</li>
</ul>"""),

 ('report', 'What you receive', """
<ul>
<li>A workflow map and the agreed scope.</li>
<li>A baseline measurement sheet.</li>
<li>A working pilot in the agreed environment.</li>
<li>A list of assumptions, dependencies and known limitations.</li>
<li>A security and data-flow summary for the selected deployment.</li>
<li>A results report comparing baseline and pilot.</li>
<li>A costed recommendation for the next step.</li>
</ul>"""),

 ('value', 'Capacity is not cash', """
<p>Time made available to your people is capacity, not automatically a cash saving. It becomes economic value when the
business can redeploy that time, increase throughput, avoid hiring or reduce actual expense. The results report keeps
these apart.</p>
<p>Pilot duration is confirmed after workflow and integration scoping. Write to """ + mail(MAIL) + """ to scope a pilot.</p>"""),
]

SPECS = {
 'trust': ('Trust Center', 'How Wise Data protects information: where things run, what each component can read, cryptography, keys, AI controls, known limits and assurance status.', trust, 'Trust'),
 'government': ('Government and public sector', 'Private AI and device-side encryption on hardware the institution owns, designed for the post-quantum transition. Use cases, due-diligence documents and assessments by jurisdiction.', government, 'Public sector'),
 'security': ('Security and vulnerability disclosure', 'How to report a security vulnerability to Wise Data, what we commit to, good-faith research and scope.', security, 'Security'),
 'subprocessors': ('Subprocessors', 'Third parties that may process personal data on behalf of Wise Data: purpose, data and location.', subprocessors, 'Trust'),
 'deployment': ('Choose an AI environment that fits your data and operating requirements', 'Deployment patterns, who runs what, where data is processed, what each option costs, and a security and deployment overview with plain answers to ten questions.', deployment, 'Private AI deployment'),
 'how-we-measure': ('How we measure', 'How Wise Data measures a workflow before and during a pilot: the baseline, the evaluation, what you receive, and why released capacity is not the same as cash savings.', measure, 'Resources'),
 'dpa': ('Data Processing Agreement', 'Summary of the Data Processing Agreement Wise Data signs with customers under the PDPA and the GDPR.', dpa, 'Trust'),
}

SECURITY_TXT = """Contact: mailto:%s
Expires: 2027-12-01T00:00:00.000Z
Preferred-Languages: en
Policy: https://wisedata.sg/security/
Canonical: https://wisedata.sg/.well-known/security.txt
""" % MAIL
