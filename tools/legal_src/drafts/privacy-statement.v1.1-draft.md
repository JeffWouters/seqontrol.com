# SeQontrol privacy statement

Version 1.1 (DRAFT, not approved), December 2026

<!-- DRAFT for review by Jeff and the lawyer. Not published: the build only publishes the approved privacy-statement.md.
     Changes against version 1.0 are marked [NEW] or [CHANGED]; remove the markers and these comments before approval. -->

This statement explains which personal data JeffOps handles for its own purposes around SeQontrol, why, and for how long.

## 1. Who we are

1.1 SeQontrol is provided by JeffOps, a sole proprietorship (eenmanszaak) registered with the Dutch Chamber of Commerce (KvK) under number
99353946, Hermesburg 29, 3437 HG Nieuwegein, the Netherlands. In this statement "we" means JeffOps.

1.2 For the processing in this statement, JeffOps is the controller under the General Data Protection Regulation (GDPR).

1.3 For questions or to use your rights, write to support@seqontrol.com.

## 2. What this statement covers

2.1 This statement covers: visits to seqontrol.com, e-mail and contact with us, your JeffOps sign-in account, customer and billing
contacts, service e-mails, security logs, and partner applications.

2.2 It does not cover the data that customers put into SeQontrol or that SeQontrol collects for them, such as the people in an
organisation, their profile photos, scan results, reports and configurations. For that data the customer is the controller and JeffOps
processes it on the customer's behalf under the Data Processing Agreement. **[CHANGED: "their profile photos" added]** If you are a user in a customer's organisation, the customer's own privacy
information applies; contact your organisation first. We will help it answer your request.

2.3 **[NEW]** Section 2A explains, for transparency, two kinds of that customer data: profile photos and SecurityPortal's data.

## 2A. Profile photos and SecurityPortal **[NEW]**

<!-- Drafter's note: this is customer data (section 2.2), for which JeffOps is the processor. The binding retention terms belong in
     DPA Annex 1; this section only informs people. See the notes file for the proposed DPA rows and the open questions. -->

**Profile photo**

2A.1 **What:** your Microsoft 365 profile photo, in a small size (96 by 96 pixels). SeQontrol shows it as your avatar in its header and,
later, next to your name when people in your own organisation pick a person.

2A.2 **How SeQontrol gets it:** first, your browser asks Microsoft directly for your own photo, with your own sign-in. SeQontrol does not
store that copy; it stays in your browser tab. If that is not available, SeQontrol fetches your photo from your organisation's Microsoft
Entra directory through the "SeQontrol Directory" app, which your organisation's administrator approved with read-only permission to
profile photos. It does this when you sign in, and refreshes it daily when your photo changes. It then stores one small copy within your
organisation's data, and shows it only to people of your own organisation.

2A.3 If you sign in another way (for example with Google), if you are a guest, or if your organisation has not approved that permission,
SeQontrol shows your initials instead and fetches no photo.

2A.4 **Purpose:** recognising people in the product. **Basis:** the agreement with your organisation.

2A.5 **Kept:** while you are a member of the organisation and its directory connection is in place. The stored copy is deleted at the next
daily refresh after you remove your photo in Microsoft 365, when you are erased, or with your organisation's data when it leaves
SeQontrol. It is included when you export your own data.

**SecurityPortal**

2A.6 **When your organisation removes SecurityPortal's app:** if your organisation removes or blocks SecurityPortal's Microsoft app in its
own Microsoft tenant, outside SeQontrol, scanning stops and your organisation's administrators are notified. SecurityPortal then keeps the
organisation's SecurityPortal data (scan history, results, findings, waivers, check owners and due dates, and the schedule) for 30 days, so
that an accidental removal can be undone by reconnecting. After 30 days without reconnecting, that data is deleted.

2A.7 If your organisation disconnects SecurityPortal inside SeQontrol, or leaves SeQontrol, that data is deleted at once.
<!-- Drafter's note: "at once" conflicts with the 30-day pending deletion period on leaving (DPA 12.3) and with backups (DPA 12.4).
     See open questions 3 and 4. -->

2A.8 **Photos in the owner picker:** when someone picks the owner of a check in SecurityPortal, their browser shows colleagues' Microsoft 365
profile photos, read with that person's own Microsoft sign-in. SeQontrol does not store these photos.

## 3. Visiting seqontrol.com

3.1 The website is a static site. It sets no cookies, uses no analytics, advertising or tracking scripts, and loads nothing from third
parties: fonts and scripts come from the site itself.

3.2 The website is hosted by GitHub (GitHub Pages). To deliver pages and protect its service, GitHub processes technical data of each visit,
such as your IP address, browser and the page requested. We do not receive these logs and do not use them to identify visitors.

3.3 **Basis:** our legitimate interest in running a secure website.

## 4. E-mail and contact

4.1 The contact form and the free report requests on the website do not send anything to us themselves: they open your own e-mail program
with a message you then send. You can also e-mail us directly, for example at support@seqontrol.com.

4.2 **Data:** what you send: your name, e-mail address, organisation, and the content of your message.

4.3 **Purpose:** answering you, providing support, and keeping track of the conversation.

4.4 **Basis:** our legitimate interest in answering questions and supporting customers; where you are a customer, also the performance of
our agreement.

4.5 **Kept:** for 2 years after the last message in the conversation, unless it is needed longer to settle a dispute or because the law
requires it. You can ask us to delete it sooner.

4.6 If you ask us to tell you when a product becomes available, we e-mail you about that product and nothing else, and then delete your
request.

## 5. Your JeffOps sign-in account

5.1 You sign in to SeQontrol with an account from your own organisation's Microsoft Entra ID, or in another way, for example with Google,
through JeffOps' own sign-in service, which JeffOps uses for all its products. **[CHANGED: "or in another way, for example with Google"
added, because section 2A.3 names that case]**
<!-- Drafter's note: 5.2 below only describes what Microsoft Entra ID sends. What a Google sign-in sends is not decided here; see open
     question 7. -->

5.2 **Data:** the details your organisation's Microsoft Entra ID sends at sign-in, such as your name, e-mail address or user name, and the
identifiers of your account and your organisation's directory; and when you signed in.

5.3 **Purpose:** letting you sign in securely and keeping your account apart from others.

5.4 **Basis:** the performance of the agreement with your organisation, and our legitimate interest in secure sign-in.

5.5 **Kept:** your JeffOps sign-in account is deleted after 13 months without a sign-in to any JeffOps product, or earlier when you ask
us. Deleting your data inside an organisation does not delete this sign-in account; ask us if you want it deleted.

## 6. Customer and billing contacts

6.1 **Data:** for the person who signs up or manages the subscription: name, e-mail address, and the organisation's billing address and VAT
number; for each invoice: what was billed, when and to whom, and the payment status.

6.2 **Payment details** such as card or bank account numbers are entered on Stripe's pages and stay with Stripe. We never receive them.

6.3 **Purpose:** concluding and carrying out the agreement, billing, collecting payments, and meeting our tax and accounting duties.

6.4 **Basis:** the performance of the agreement; for keeping invoices and accounting records, our legal obligation.

6.5 **Kept:** invoices and the records behind them for 7 years, as Dutch tax law requires; other contact details for as long as the
customer relationship lasts, and then deleted with the organisation.

## 7. Service e-mails

7.1 We send e-mails that are needed for the service, such as trial reminders, payment notices, warnings before read-only or deletion,
notices of changes to the agreement or the sub-processors, and security notices. These are not marketing.

7.2 **Basis:** the performance of the agreement and our legal obligations.

## 8. Security logs and support actions

8.1 **Data:** technical and security logs of our systems, such as sign-in events, access to key vaults and changes to database permissions.
They are designed to hold identifiers, not content.

8.2 **Kept:** 30 days.

8.3 We also keep a log of what our own staff do as operators or support in customer organisations: who did what, when, and under which
permission of the customer. It is kept for 2 years after the action, also after the organisation has been deleted, so we can account for
those actions.

8.4 **Purpose and basis:** our legitimate interest in keeping SeQontrol and our customers' data secure, detecting and investigating misuse,
and being accountable for our own actions.

## 9. Partner applications

9.1 **Data:** when an organisation applies to become a partner: its name, VAT number and website, and the name and e-mail address of the
person who applies.

9.2 **Purpose:** assessing the application and, if approved, managing the partnership.

9.3 **Basis:** steps before entering into an agreement, and the performance of the partner agreement.

9.4 **Kept:** for an approved partner, as long as the partnership lasts and 2 years after it ends; for an application that is not approved,
1 year after the decision.

## 10. No marketing, no sale of data

10.1 We do not send newsletters or marketing e-mails, do not use advertising networks, and do not sell or rent personal data.

10.2 We do not make decisions about you based solely on automated processing, including profiling, that have legal or similarly
significant effects.

## 11. Who receives your data

11.1 We use these service providers, who process data on our behalf:

| Provider | What for | Where |
|---|---|---|
| Microsoft Ireland Operations Limited | Hosting of SeQontrol and the sign-in service (Microsoft Azure), sending e-mail (Azure Communication Services), our own e-mail (Microsoft 365) | EU; SeQontrol's data in Sweden |
| Stripe Payments Europe, Limited | Payments, subscriptions and invoices | Ireland and the United States |
| GitHub, Inc. | Hosting of the website | United States and elsewhere |

11.2 For some purposes, such as preventing fraud and meeting its own legal duties, Stripe decides itself how it uses payment data; Stripe's
own privacy policy then applies.

11.3 We share personal data with others only where the law requires it, for example with the tax authorities, or where needed to establish
or defend a legal claim.

## 12. Transfers outside the European Economic Area

12.1 Stripe and GitHub may process data in the United States, and Microsoft may access data from outside the European Economic Area, for
example for support. We allow this only with a valid safeguard under the GDPR: the EU-U.S. Data Privacy Framework for certified companies,
or the European Commission's standard contractual clauses in the provider's data protection agreement.

## 13. Security

13.1 We protect personal data with appropriate technical and organisational measures, such as encryption in transit and at rest, access
only for people who need it, multi-factor authentication for privileged actions, and logging of access.

## 14. Your rights

14.1 You have the right to access your personal data, to have it corrected or deleted, to restrict its processing, to object to processing
based on our legitimate interest, and to receive data you gave us in a usable format (data portability). Where processing is based on
your consent, you can withdraw it at any time.

14.2 Send your request to support@seqontrol.com. We answer within one month. We may ask you to confirm your identity first. We do not
charge for a request unless it is clearly unfounded or excessive.

14.3 Some data we must keep despite a request for deletion, such as invoices for the period the law requires.

## 15. Complaints

15.1 If you are not satisfied with how we handle your data, please tell us first at support@seqontrol.com. You also have the right to
complain to the Dutch Data Protection Authority, the Autoriteit Persoonsgegevens (www.autoriteitpersoonsgegevens.nl), or to the
supervisory authority in the EU country where you live or work.

## 16. Changes

16.1 We may change this statement. Each version has a version number and date. We tell customers' administrators by e-mail of a change
that affects them before it takes effect.
