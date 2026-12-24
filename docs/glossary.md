# GTM engineering glossary

Plain-words definitions for terms you'll meet in go-to-market (GTM) engineering. Alphabetical. Missing a term? Add it in a pull request: see [CONTRIBUTING.md](../CONTRIBUTING.md).

Format for each entry: what it means, an example, and a common mistake.

---

**ABM (account-based marketing)**
Picking a short list of target companies and running sales and marketing aimed at those accounts, instead of casting a wide net.
*Example:* 50 target accounts get personalised emails, LinkedIn ads and a direct-mail gift.
*Mistake:* calling any targeted list "ABM" without coordinating sales and marketing on the same accounts.

**Awareness stages**
How much a reader already knows, from Eugene Schwartz's *Breakthrough Advertising* (1966): unaware, problem aware, solution aware, product aware, most aware.
*Example:* a founder who knows outbound isn't working but hasn't heard of signal-based outbound is problem aware.
*Mistake:* pitching product features to someone who doesn't yet feel the problem.

**Bounce rate**
The share of sent emails that couldn't be delivered. A hard bounce is a permanent failure (the address doesn't exist); a soft bounce is temporary (a full inbox).
*Example:* 30 hard bounces from 1,000 sends is a 3% bounce rate.
*Mistake:* sending to unverified lists; keep hard bounces under about 2%.

**CAC (customer acquisition cost)**
What it costs to win one new customer: sales and marketing spend in a period divided by new customers won in that period.
*Example:* $30,000 spent in a quarter, 15 new customers, so CAC is $2,000.
*Mistake:* leaving out salaries and tools, which makes CAC look far better than it is.

**CAC payback**
How many months of a customer's gross profit it takes to earn back their CAC.
*Example:* CAC $2,000, customer pays $250 a month at 80% gross margin ($200), so payback is 10 months.
*Mistake:* using revenue instead of gross profit.

**Data waterfall (waterfall enrichment)**
Trying several data providers in order until one returns the field you need, so you pay only for what you find.
*Example:* look up a work email in provider A; if empty, try B; if still empty, try C.
*Mistake:* running every provider on every row and paying three times.

**Deliverability**
Whether your emails reach the inbox rather than spam or nowhere. It depends on DNS setup (SPF, DKIM, DMARC), sender reputation, list quality, volume and content.
*Mistake:* blaming copy when the real problem is a missing DMARC record or a dirty list.

**DKIM (DomainKeys Identified Mail)**
A digital signature added to each email, checked against a public key in your DNS. It proves the email came from your domain and wasn't changed on the way.
*Mistake:* turning on a new sending tool without publishing its DKIM key.

**DMARC (Domain-based Message Authentication, Reporting and Conformance)**
A DNS record that tells receivers what to do when an email fails SPF and DKIM checks (`p=none`, `quarantine` or `reject`) and where to send reports.
*Example:* `v=DMARC1; p=quarantine; rua=mailto:dmarc@acme.io`.
*Mistake:* leaving `p=none` forever, which reports spoofing but doesn't stop it.

**Enrichment**
Adding missing data to a record, such as company size, industry, tech stack, work email or phone.
*Mistake:* enriching every row before filtering, which wastes credits.

**GTM (go-to-market)**
Everything a company does to reach, win and keep customers: positioning, pricing, marketing, sales and customer success.

**GTM alpha**
An edge in go-to-market that competitors don't have yet, such as a unique data source, signal or play. It fades once everyone copies it.
*Example:* spotting companies that just added a "security engineer" job post before your competitors do.

**GTM engineer**
Someone who builds the systems behind go-to-market: data pipelines, enrichment, scoring, automated outreach and CRM workflows, using tools like Clay, n8n, APIs and AI models.
*Mistake:* treating the role as "an SDR who uses Clay"; it's closer to an engineer whose users are the sales team.

**ICP (ideal customer profile)**
A description of the kind of company that gets the most value from what you sell, and so buys faster and stays longer.
*Example:* B2B SaaS, 50 to 500 employees, sales-led, using HubSpot, recently raised a Series A.
*Mistake:* an ICP so broad ("any B2B company") that it doesn't help you choose.

**Intent data**
Signals that a company is researching a topic, such as visits to review sites or many searches on a subject.
*Mistake:* treating weak, third-party intent as a hand-raise.

**Lead scoring**
Giving each lead or account a number based on fit (do they match the ICP?) and activity (have they engaged?) so the team works the best ones first.
*Mistake:* a score nobody can explain; keep the rubric visible.

**LTV (lifetime value)**
How much a customer is worth over the whole time they stay, ideally measured in gross profit.
*Example:* $200 a month gross profit for an average of 30 months is $6,000 LTV.

**LTV:CAC**
LTV divided by CAC. Around 3:1 is a common rule of thumb for a healthy business.
*Mistake:* calculating it before you have enough data on how long customers actually stay.

**MQL / SQL (marketing / sales qualified lead)**
An MQL showed enough interest for marketing to pass it on; an SQL has been checked by sales as a real opportunity. Definitions vary a lot between companies.

**Persona**
The role and motivations of a person in the buying group, such as "Head of RevOps who owns the CRM and hates manual data entry".

**Positive reply rate**
The share of emails sent that got an interested reply. More useful than open rate, which privacy features have made unreliable.
*Example:* 12 interested replies from 1,000 emails is 1.2%.

**RevOps (revenue operations)**
The team or role that runs the systems, data and processes across marketing, sales and customer success.

**Sequence (cadence)**
A planned series of touches to one prospect over days or weeks, across email, LinkedIn or calls.
*Mistake:* ending with a guilt-trip "breakup" email.

**Signal (buying signal, trigger)**
A public event that makes your offer more relevant now: funding, hiring, a new leader, a launch, a tech change.
*Mistake:* using signals that are months old; aim for the last 90 days.

**Signal-based outbound**
Outbound that starts from fresh signals rather than a static list, so every message has a reason for "why now".

**SPF (Sender Policy Framework)**
A DNS TXT record listing the servers allowed to send email for your domain. It must stay under 10 DNS lookups.
*Example:* `v=spf1 include:_spf.google.com ~all`.
*Mistake:* publishing two SPF records, which makes SPF fail.

**TAM (total addressable market)**
Everyone who could possibly buy what you sell. In outbound, often counted as the number of accounts matching your ICP.

**Warm-up**
Slowly increasing sending volume on a new inbox or domain so providers learn to trust it.
*Mistake:* sending hundreds of cold emails on day one from a new domain.
