# SeQontrol Service Agreement

Version 1.5, 23 December 2026

This agreement covers the use of the SeQontrol service at https://app.seqontrol.com. The terms on https://seqontrol.com/terms cover the
website only. The Data Processing Agreement (DPA) and the sub-processor list are part of this agreement.

## 1. Parties and definitions

1.1 **JeffOps** is JeffOps, a sole proprietorship (eenmanszaak) registered with the Dutch Chamber of Commerce (KvK) under number 99353946, Hermesburg 29, 3437 HG Nieuwegein,
the Netherlands, VAT number NL005381415B20, e-mail support@seqontrol.com. JeffOps provides SeQontrol.

1.2 **Customer** is the business or organisation that uses SeQontrol for its own organisation, and on whose behalf an organisation in
SeQontrol is created or approved.

1.3 In this agreement:

- **Service**: the SeQontrol platform and its products WebScan, MailTrust, APIState, SecurityPortal, ShareCare and Incarta, with their screens, interfaces,
  notifications and documentation.
- **Organisation**: the Customer's workspace in SeQontrol. Its data is kept apart from other organisations.
- **Tenant admin**: a person the Customer has made an administrator of its Organisation.
- **User**: a person who signs in to the Customer's Organisation, including a Tenant admin.
- **Customer Data**: all data the Customer, its Users or its Partner put into the Service, and all data the Service collects or creates
  for the Customer, such as scan results, DMARC reports, configuration snapshots, baselines, history and audit records.
- **Unit**: a billable item: a monitored website, a monitored domain, a watched API connection, a restored API connection or a SecurityPortal user (a user account in a tenant that SecurityPortal scans for the Customer).
- **Partner**: an organisation approved by JeffOps that manages Organisations of its customers (clause 6).
- **Connection**: in APIState, a link to one of the Customer's systems, such as a Microsoft 365 tenant or a REST API at one base URL.
- **Baseline**: in APIState, a reading of a Connection's configuration that the Customer has reviewed and confirmed as the state it wants.
- **Restore**: in APIState, writing the Baseline back into the Customer's system.
- **Credential**: an API key, password, token, OAuth client secret, certificate or private key, or a Microsoft 365 admin consent, that the
  Customer gives so that APIState can reach its system.

## 2. Scope and acceptance

2.1 The Service is for businesses and organisations only. It is not offered to consumers. The person who accepts this agreement confirms
that they may bind the Customer.

2.2 The Customer accepts this agreement when it creates an Organisation, starts a trial, approves a Partner's access, or first pays,
whichever comes first.

2.3 The Customer's own general terms do not apply.

## 3. The Service

3.1 SeQontrol helps the Customer see and keep its security settings in order:

- **WebScan** checks the Customer's public websites and records the results.
- **MailTrust** checks the e-mail security records of the Customer's domains and processes the DMARC and TLS reports that mail providers
  send about those domains.
- **APIState** reads the configuration of the Customer's systems through their APIs, compares it with a Baseline, alerts on changes and,
  where the Customer chooses, restores the Baseline (clause 7).
- **SecurityPortal** scans the Customer's Microsoft 365 and Microsoft Entra ID tenants, read-only, and records the results. It changes
  nothing in those tenants.
- **ShareCare** shows where the Customer's Microsoft 365 is shared with people outside the organisation, with everyone in it or with apps, scores
  the risk and records what it finds, read-only. It changes nothing in the Customer's tenant.
- **Incarta** reads the Conditional Access configuration of the Customer's Microsoft 365 and Microsoft Entra ID tenants (policies, named locations and
  authentication strengths), with the users, groups, roles, applications, devices and licence facts those policies refer to, read-only, and keeps each
  reading as a snapshot that cannot be changed afterwards. It evaluates sign-in scenarios against a snapshot, shows which policies would apply, and
  raises findings and notifications when a policy changes. Where a policy uses a feature Incarta does not support, it says "not known" and does not
  guess. It changes nothing in the Customer's tenant.

3.2 SeQontrol gives readiness and evidence, not an audit opinion. Its findings, scores and reports help the Customer. They are not a
certification, a legal opinion or proof that the Customer's systems are secure or compliant. The Customer decides what to do with them.

3.3 SeQontrol checks only what it is set up to check, at the intervals it shows. It can miss a change or a weakness, for example when a
system does not report a setting, an API is unreachable or a check has not yet run.

3.4 JeffOps may improve and change the Service. It will not remove a core function of a product the Customer pays for without notice of at
least 30 days, except where clause 12.4 applies.

## 4. Accounts, Organisations and administrators

4.1 Users sign in through Microsoft Entra ID with an account in the Customer's own directory, through JeffOps' identity service. The
Customer is responsible for its directory, its accounts and who it gives access to.

4.2 Every Organisation has at least one Tenant admin of the Customer's own. Tenant admins decide who has which role, which Partner may act
for the Customer and what it may do, and whether JeffOps support may look into the Organisation.

4.3 The Customer keeps sign-in details confidential, uses multi-factor authentication where the Service asks for it, and tells JeffOps
without delay at support@seqontrol.com if it suspects misuse of an account.

4.4 The Customer is responsible for everything done in its Organisation by its Users, and by its Partner within the access the Customer
gave it.

4.5 JeffOps support looks into an Organisation only when a Tenant admin has granted it, within the limits of that grant, and every action
is recorded in the Organisation's audit log. JeffOps may act without a grant only where needed to keep the Service secure or to comply with
the law, and then tells the Customer unless the law forbids it.

## 5. Acceptable use

5.1 The Customer uses the Service only for its own organisation's systems, domains and websites, or those it is authorised to monitor.
For APIState and MailTrust this means systems and domains the Customer controls or has written permission to connect.

5.2 The Customer does not:

- use the Service to scan, read or change systems it has no right to;
- try to reach other organisations' data or bypass security or usage limits;
- overload, disrupt, reverse engineer or copy the Service, except as the law allows;
- use the Service for anything unlawful, or put malware or unlawful content into it;
- resell or give access to the Service to third parties, except as a Partner under clause 6.

5.3 JeffOps may limit the number or rate of scans, checks and requests to protect the Service and third parties.

## 6. Partners

6.1 A Partner is an organisation that JeffOps has approved to manage Organisations for its customers. A Partner also accepts this
agreement for its own use and for its role as Partner.

6.2 A Partner can act in the Customer's Organisation only after a Tenant admin of the Customer has approved it. The Tenant admin sets the
highest roles the Partner may use, and decides separately whether the Partner may write into the Customer's systems (APIState Restore). A
Partner can never delete the Organisation, appoint Tenant admins or withdraw itself on the Customer's behalf.

6.3 The Customer can change or withdraw the Partner's access at any time. Withdrawal takes effect within one minute. The Customer keeps its
Organisation and all Customer Data when a Partner leaves.

6.4 Every change a Partner makes in the Customer's systems needs multi-factor authentication, is recorded in the Customer's audit log and
is reported to the Customer's Tenant admins. Tenant admins also receive a daily summary of the Partner's activity.

6.5 There are two ways to pay when a Partner is involved:

- **Resell**: the Partner pays JeffOps for the Customer's Units at list price on one invoice for all its resold customers. The Customer
  pays the Partner under their own arrangement and owes JeffOps no fees for that Organisation.
- **Direct**: the Customer pays JeffOps itself. The Partner only manages the Organisation and receives no payment or commission from
  JeffOps.

6.6 A switch between resell and direct takes effect at the end of the Customer's current billing period.

6.7 When a resold relationship ends, or the Partner stops or does not pay, the Customer is told and has 30 days to pay JeffOps directly or
choose another Partner. After that period, clause 11 applies. No Customer Data is lost because of the change.

6.8 The arrangement between the Customer and its Partner is theirs. JeffOps is not a party to it and is not responsible for what the
Partner does within the access the Customer gave it. The Partner is responsible to JeffOps for its own staff and for complying with this
agreement.

6.9 A Partner may ask an existing Customer to accept it as that Customer's Partner, by the Customer's partner code or through a Tenant
admin of the Customer. Such a request gives the Partner no access to the Customer's data or systems. Access begins only when a Tenant admin
of the Customer approves the request and sets the scope of that access under clause 6.2; the Customer may change or end that access at any
time under clause 6.3.

6.10 **Outside check of a prospect.** As an exception to clauses 5.1 and 5.2, a Partner may have the Service look from outside at the
internet domain of an organisation that is not its customer, to prepare an offer to that organisation. The check reads only what anyone on
the internet can read without signing in: the domain's public DNS records, including those for e-mail, its published e-mail transport
policy, and one ordinary visit of its home page with the response headers, cookies and certificate that come with it. It includes no active
testing: no port scan, no other pages, no unusual requests and no attempt to sign in or to get past any protection.

Before each check the Partner confirms that it may check the domain. The Partner checks a domain only when it has a business reason to do so,
no law or agreement forbids it, and the holder of the domain has not told it not to. A Partner can run at most 10 checks in any period of 24
hours. JeffOps records the domain, the person who confirmed and the time, and keeps that record for 90 days. It does not keep the results or
the report.

The report shows only what could be seen from outside at that moment, and says what could not be checked. It is not an audit of the
organisation; clause 3.2 applies. The Partner is responsible for how it uses the report and how it approaches the organisation, and
indemnifies JeffOps against claims of others that result from a check or use in breach of this clause.

6.11 **Reports from a Partner.** A Partner may have the Service prepare a periodic security report about a Customer it manages, under the
Partner's name and branding. The report holds titles and numbers of findings, what the Partner did for the Customer and, if the Partner adds
one, a note. The Partner chooses per Customer whether it sends the report itself, releases it after review, or has the Service send it
automatically. When the Service sends it, it goes by e-mail from a SeQontrol address, with the Partner's name in the subject and text and
replies to the Partner, to the Customer's Tenant admins, to addresses the Partner enters and to addresses the Customer enters, as chosen
(at most 10 entered addresses for each of the two).

The Customer's Tenant admins can see these settings and the addresses the Partner entered, and can stop the e-mails at any time; the Partner
cannot undo that. Every recipient can unsubscribe.

The Partner makes sure that each address it enters belongs to a person who may receive security information about the Customer, and that its
note and branding are lawful, contain no special categories of personal data and name people only where the Customer needs that. The Partner
answers its recipients' questions. The report helps the Customer; clause 3.2 applies.

6.12 **Overview across Customers.** A Partner may see the Organisations it manages together in one overview, for example to compare health status, counts and findings between them and to choose where to act first. The overview shows, for each Customer, only what the Partner may already see in that Customer's Organisation under the role the Customer approved (clause 6.2). It gives the Partner no further access. A Customer that withdraws or limits the Partner's access (clause 6.3) drops out of the overview, or shows less in it, within one minute. Reading an Organisation for the overview is not a session in the Customer's Organisation, and the Service does not send a separate notice for it. Changes a Partner makes in a Customer's systems remain subject to clause 6.4.

## 7. APIState: Credentials and writing into the Customer's systems

7.1 **Holding Credentials.** To read a Connection, APIState holds the Credential the Customer gives. Each Credential is encrypted with its
own key. That key is protected by a key held in a hardware security module (HSM) in a key vault that only APIState's isolated worker may
use to unlock Credentials. The part of APIState that faces the internet can store a Credential but cannot read one. Nobody at JeffOps,
support included, can read a Credential back.

7.2 **Never exported.** Credentials are never shown, exported or included in an export or exit package. They can only be replaced or
destroyed. For Microsoft 365, APIState uses SeQontrol's own registered applications with certificates whose private keys cannot be
exported from the key vault.

7.3 **Destroying Credentials.** When the Customer removes a Connection, or the Organisation leaves SeQontrol, the Credential is destroyed
at once. A destroyed Credential stays, still encrypted, in database backups until those backups expire (clause 16.6). For Microsoft 365,
the Customer withdraws its consent to SeQontrol's applications in its own Microsoft Entra ID; the Service tells the Customer how.

7.4 **When APIState writes.** APIState writes into the Customer's systems only:

- for a Connection on which the Customer has switched automatic restore on; or
- when the Customer (or its Partner with write consent) starts a restore;

and in both cases only to return items to a Baseline that the Customer has confirmed. Automatic restore is off by default. Writes happen
only on a Connection with the Restore licence, during the trial or while the subscription is in good standing.

7.5 **What a restore does.** A restore updates changed items back to the Baseline and re-creates deleted items. Items that were added
since the Baseline are deleted only when a person confirms it in a restore they start, never automatically. Before a restore started by a
person, the Service shows what will be changed, re-created and deleted, and writes nothing until it is confirmed.

7.6 **Safeguards.** Automatic restore pauses for an item that is restored three times within 24 hours and alerts the Customer. The
Customer can pause automatic restore for a Connection. JeffOps can stop all writes for all customers at once in an emergency; reading and
alerting continue.

7.7 **Microsoft 365 permissions.** Reading a Microsoft 365 tenant needs an admin of the Customer's Microsoft Entra ID to consent to
SeQontrol's read application. Restore needs a separate consent to SeQontrol's restore application, which requests only the permissions to
change the policies it restores. The Customer's admin decides on each consent and can withdraw it at any time in Microsoft Entra ID.

7.8 **The Customer's responsibility.** The Customer:

- reviews and confirms each Baseline and is responsible for its content;
- decides whether to use automatic restore and on which Connections and APIs;
- tests the effect of restores on its own systems, and keeps its own means to recover them;
- makes sure the Credentials and consents it gives allow what it asks APIState to do, and no more than needed.

7.9 **Liability for restores.** A restore does what the Customer instructed: it writes back the confirmed Baseline. JeffOps is not liable
for the consequences of writing a Baseline the Customer confirmed, of the Customer's choice to use automatic restore, or of another tool or
person changing the same settings. Otherwise, JeffOps' liability for a restore falls under clause 20.

7.10 **No AI on Customer content.** APIState does not send the content of the Customer's systems to an AI model.

## 8. Trial

8.1 A new Organisation gets a free trial of 30 days with every product and feature on, without payment details. The APIState trial includes
Restore. For an Organisation set up by a Partner, the trial starts when the Customer's Tenant admin approves the Partner.

8.2 Tenant admins are reminded before the trial ends. If the Customer has not subscribed by the end of the trial, the paid features stop.
Nothing is deleted at that moment.

8.3 During the trial the Service is provided as it is, and JeffOps' liability for the trial is limited to EUR 100 in total.

## 9. Fees, billing and VAT

9.1 Fees are per Unit per month, at the list prices on the Service's Subscription page at the time of ordering, excluding VAT. At the date
of this version they are:

| Unit | Price per month, excl. VAT |
|---|---|
| Monitored website (WebScan) | EUR 20 |
| Monitored domain (MailTrust) | EUR 30 |
| Watched API connection (APIState) | EUR 25 |
| Restored API connection (APIState) | EUR 50 |
| SecurityPortal user, with a ShareCare plan | EUR 1.50 |
| SecurityPortal user, standalone | EUR 3.50 |

9.2 An APIState Connection counts as one Unit from the moment the Customer confirms its first Baseline until it is removed. A Microsoft 365
Connection is one Unit per Microsoft 365 tenant; a REST Connection is one Unit per base URL. A Connection counts as either watched or
restored, never both. A SecurityPortal user is one Unit for each user account in a tenant that SecurityPortal scans for the Customer. The
SecurityPortal user price with a ShareCare plan applies when the Customer has a ShareCare plan, and the standalone price applies otherwise.

9.3 There is no minimum number of Units, no minimum term and no discount.

9.4 Billing is monthly, through JeffOps' payment provider Stripe, from the first payment date. The number of Units is counted live: adding
a Unit charges the rest of the billing period pro rata, removing one credits it pro rata. A removed Unit stops counting when it is removed.

9.5 The Customer pays by the methods offered at checkout, such as card or SEPA direct debit. Invoices are sent by e-mail and are payable on
receipt; an automatic payment is collected when the invoice is issued.

9.6 VAT is added where due. For a Customer in another EU country with a valid VAT number, the reverse-charge rule applies. The Customer
gives correct billing details and VAT number.

9.7 Fees already paid are not refunded, except as this agreement states (clauses 18.5 and DPA clause 8.4).

9.8 If a Customer subscribes during the trial, its first charge falls on the day the trial ends.

## 10. Price changes

10.1 JeffOps may change its prices. It tells Tenant admins (and, for resold Organisations, the Partner) by e-mail at least 30 days before
a new price applies to an existing subscription.

10.2 A new price applies from the first billing period that starts after the notice period.

10.3 A Customer that does not accept a price change may cancel before it applies, as clause 18.2 describes, and is then not charged the new
price.

## 11. Late payment and read-only

11.1 If a payment fails, the payment provider retries it and Tenant admins see a notice. The Service keeps working for 7 days.

11.2 If the payment is still open after 7 days, the Organisation becomes read-only: Users can still see and export their data, but checks
and changes stop.

11.3 If the Customer pays, the Organisation is restored at once.

11.4 If the Organisation stays read-only for unpaid fees for 90 days, it moves to pending deletion and clause 16.4 applies. Tenant admins
are warned by e-mail on days 30, 60 and 83 of the read-only period.

11.5 Amounts that remain unpaid stay due. JeffOps may charge the statutory commercial interest (wettelijke handelsrente) on overdue amounts
and reasonable collection costs.

## 12. Availability and changes to the Service

12.1 JeffOps makes reasonable efforts to keep the Service available and working. It does not promise uninterrupted availability and gives
no service level or service credits.

12.2 JeffOps plans maintenance where it can at quiet times and keeps it short.

12.3 The Service depends on the systems of others, such as the Customer's own systems and APIs, Microsoft and the internet. JeffOps is not
responsible for their failures or changes. When a third-party API changes, a check or restore may fail until SeQontrol has adapted.

12.4 JeffOps may change or end a part of the Service at shorter notice where needed for security, to comply with the law, or because a
third party changes or ends a service SeQontrol relies on. JeffOps then tells the Customer as soon as it can. If this removes a core
function of a product the Customer pays for, the Customer may cancel that product with immediate effect and receives a pro rata refund of
fees paid for the period after the cancellation.

## 13. Support

13.1 Support is by e-mail at support@seqontrol.com, in English or Dutch, on Dutch business days. JeffOps answers as soon as it reasonably can
and gives no fixed response time.

13.2 Support is included in the fees.

## 14. Security

14.1 JeffOps protects the Service and Customer Data with appropriate technical and organisational measures. The DPA describes them.

14.2 The Customer protects its own accounts, devices, directory and systems, and chooses Credentials with no more rights than needed.

## 15. Customer Data and privacy

15.1 Customer Data belongs to the Customer. JeffOps uses it only to provide, secure and support the Service, and as the law requires.

15.2 Where Customer Data contains personal data, JeffOps processes it as processor for the Customer under the DPA.

15.3 JeffOps may use counts and technical measurements of use of the Service that do not identify the Customer or any person, to run and
improve the Service.

15.4 JeffOps processes the contact and billing details of the Customer's contact persons as controller, to manage the customer
relationship, bill and meet its legal duties, as described in its privacy statement.

## 16. Export, leaving and deletion

16.1 **Export.** While the Organisation exists, Tenant admins can download an exit package of the Organisation's data, and each User can
export their own personal data. The exit package does not contain Credentials (clause 7.2).

16.2 **Cancel a subscription.** Tenant admins can cancel the subscription through the billing portal. It ends at the end of the current
billing period; the paid features then stop and nothing is deleted.

16.3 **Leave SeQontrol.** A Tenant admin can choose "Leave SeQontrol". The Organisation keeps working until the end of the trial or, for a
paying Customer, until the end of the calendar month, and billing stops when the Tenant admin makes this choice. After that date the
Organisation is pending deletion.

16.4 **Pending deletion.** An Organisation pending deletion is kept for 30 days. During that time Tenant admins can download the exit
package, Users can export their own data, and the Customer can undo the deletion by contacting JeffOps or, after unpaid fees, by paying.
A Tenant admin who has downloaded the exit package can choose to delete at once.

16.5 **Deletion.** After the 30 days, JeffOps deletes the Organisation and its Customer Data from the Service, and issues a signed deletion
certificate stating what was deleted and when the last backup expires. JeffOps keeps only the Organisation's identifier, the dates of
deletion, the certificate, its own log of operator and support actions, and what the law requires it to keep, such as invoices.

16.6 **Backups.** Deleted data remains in database backups until they expire. The backups allow the databases to be restored to a
point in time within the last 7 days. Microsoft Azure removes the backup files within a further 7 days, so deleted data is no longer in any
backup after at most 14 days. Backups are used only to recover the Service after a
failure.

16.7 After deletion, JeffOps cannot recover Customer Data.

## 17. Suspension

17.1 JeffOps may suspend all or part of the Customer's access, or stop a Connection or check, if:

- this is needed to prevent a security risk or serious harm to the Service, other customers or third parties;
- the Customer seriously breaches clause 5; or
- the law or a competent authority requires it.

17.2 JeffOps limits the suspension to what is needed, tells the Customer at once with the reason unless the law forbids it, and lifts it as
soon as the reason is gone.

17.3 Read-only for unpaid fees follows clause 11.

## 18. Term and termination

18.1 This agreement runs for an indefinite period, from acceptance until the Organisation is deleted.

18.2 The Customer may end the agreement at any time by cancelling (clause 16.2) or leaving SeQontrol (clause 16.3). There is no notice
period and no termination fee.

18.3 JeffOps may end the agreement with at least 90 days' notice by e-mail to the Tenant admins.

18.4 Either party may end the agreement with immediate effect by written notice if the other party:

- seriously breaches this agreement and does not remedy the breach within 30 days of written notice; or
- is declared bankrupt, is granted a suspension of payments or a statutory debt restructuring, or ceases its business.

18.5 If JeffOps ends the agreement under clause 18.3, or the Customer ends it because of JeffOps' breach, JeffOps refunds fees paid for the
period after the end date.

18.6 Clause 16 applies to the data after the end. Clauses that by their nature continue, such as 16, 20, 21, 22 and 28, survive the end of
the agreement.

## 19. Warranties and disclaimers

19.1 JeffOps provides the Service with reasonable skill and care, as described in this agreement and the Service's documentation.

19.2 Apart from that, the Service is provided as it is. JeffOps does not warrant that the Service is free of errors, that it finds every
weakness or change, or that the Customer's systems are secure or meet any law or standard.

19.3 The Customer warrants that it has the right to connect, scan and monitor the systems, domains and websites it adds, and to give the
Credentials and consents it gives.

## 20. Liability

20.1 JeffOps' total liability under or in connection with this agreement, on any legal ground, is limited to the fees the Customer (or, for
a resold Organisation, the Partner for that Organisation) paid JeffOps in the 12 months before the event that caused the damage.

20.2 JeffOps is not liable for indirect damage, including lost profit, lost savings, lost revenue, damage from business interruption, loss
of goodwill, and loss or corruption of data other than through a breach by JeffOps of its security obligations.

20.3 JeffOps is only liable for direct damage. Direct damage means only:

- reasonable costs to establish the cause and extent of the damage;
- reasonable costs to make JeffOps' performance conform to the agreement;
- reasonable costs to prevent or limit damage, as far as they did limit the direct damage.

20.4 The limits in this clause 20 do not apply to damage caused by intent or deliberate recklessness of JeffOps, or where
Dutch law does not allow a limit.

20.5 A claim lapses unless the Customer reports it to JeffOps in writing within 12 months after it discovered, or reasonably could have
discovered, the damage.

20.6 Liability arises only if the Customer has given JeffOps prompt written notice of default with a reasonable period to remedy, and
JeffOps still fails, unless remedy is impossible.

20.7 The Customer indemnifies JeffOps against third-party claims caused by the Customer's breach of clause 5 or clause 19.3.

## 21. Intellectual property

21.1 All intellectual property rights in the Service, including its software, recipes, checks, texts and design, belong to JeffOps or its
licensors.

21.2 JeffOps grants the Customer a non-exclusive, non-transferable right to use the Service for its own organisation for the term of this
agreement.

21.3 The Customer keeps all rights to Customer Data. It gives JeffOps the right to use Customer Data only as clause 15 allows.

21.4 If the Customer gives feedback or suggestions, JeffOps may use them freely.

## 22. Confidentiality

22.1 Each party keeps the other party's confidential information confidential and uses it only for this agreement. Customer Data, Credentials,
security findings and non-public information about the Service are confidential.

22.2 This does not apply to information that is public without breach of this clause, that the receiving party already had or developed
independently, or that it must disclose by law or by order of a court or authority. In that last case it tells the other party first where
the law allows.

22.3 This clause lasts for five years after the agreement ends, and for Credentials and Customer Data for as long as JeffOps holds them.

## 23. Force majeure

23.1 Neither party is liable for failure caused by circumstances beyond its reasonable control, such as a failure of a cloud provider,
power or the internet, a large-scale cyber attack on infrastructure outside its control, war, or measures of authorities. Payment
obligations for the period before such failure remain.

23.2 If force majeure lasts longer than 60 days, either party may end the agreement by written notice.

## 24. Changes to this agreement

24.1 JeffOps may change this agreement. Each version has a version number and date, and earlier versions remain available on request.

24.2 JeffOps tells Tenant admins (and Partners) of a change by e-mail at least 30 days before it takes effect, with a summary of what
changes.

24.3 If the Customer does not accept the change, it may end the agreement before the change takes effect, under clause 18.2. Continued use
after the effective date means acceptance.

24.4 A change needed only to comply with the law, or that only benefits the Customer, may take effect sooner.

## 25. Notices

25.1 JeffOps sends notices to the e-mail addresses of the Tenant admins, through the Service, or for billing to the billing e-mail address.

25.2 The Customer sends notices to support@seqontrol.com.

25.3 E-mail counts as written.

## 26. Order of precedence

26.1 If documents conflict, this order applies: (1) the DPA, for the processing of personal data; (2) this agreement; (3) the sub-processor
list; (4) the Service's documentation.

## 27. Other provisions

27.1 The Customer may transfer this agreement only with JeffOps' written consent. JeffOps may transfer it,
together with the business that provides SeQontrol, to a successor, such as a company into which the owner of JeffOps brings the business;
it tells the Customer in advance.

27.2 If a clause is invalid, the rest stays in force, and the parties replace the invalid clause with a valid one that comes as close as
possible to its purpose.

27.3 This agreement, with the DPA and the sub-processor list, is the whole agreement between the parties about the Service.

27.4 Where an English and a Dutch version exist, the parties may rely on either; if they differ, the Dutch version prevails.

## 28. Law and courts

28.1 Dutch law applies to this agreement. The United Nations Convention on Contracts for the International Sale of Goods (CISG) does not
apply.

28.2 Disputes go to the competent court of the District Court of Midden-Nederland (Rechtbank Midden-Nederland), location Utrecht.
