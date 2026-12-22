# SeQontrol Data Processing Agreement

Version 1.3, 22 December 2026

This Data Processing Agreement (DPA) is part of the SeQontrol Service Agreement between JeffOps, a sole proprietorship (eenmanszaak) registered with
the Dutch Chamber of Commerce (KvK) under number 99353946, Hermesburg 29, 3437 HG Nieuwegein, the Netherlands, and the Customer. Words
defined there have the same meaning here. It meets article 28 of the General Data Protection Regulation (GDPR).

## 1. Roles

1.1 The Customer is the controller of the personal data in Customer Data. JeffOps is its processor.

1.2 Where the Customer is itself a processor for another party, JeffOps is its sub-processor, and the Customer makes sure its own
instructions are allowed by that party.

1.3 JeffOps is controller, not processor, for the contact and billing details of the Customer's contact persons (Service Agreement clause
15.4), for its own log of operator and support actions, for the record of who accepted the Service Agreement for the Customer (kept with the deletion certificate after the Organisation is
deleted, see the Privacy Statement clause 6.6), for the deletion certificate, and for the record of the outside checks a Partner had done (Service Agreement clause 6.10).

1.4 **APIState configuration content.** The configurations that APIState reads, and stores as snapshots, Baselines and history, can contain
names, user names and e-mail addresses (for example people named in a policy or group, or the person who changed an item). This content
comes from the Customer's own systems and the Customer is its controller. JeffOps erases it per Organisation and per Connection, not per
person inside a snapshot (clause 10.3).

1.5 **SecurityPortal scan content.** The Microsoft 365 settings that SecurityPortal reads, and stores as scan results and evidence, can name
users, guests, administrators, groups and applications of the Customer's directory, by display name and directory identifier. This content
comes from the Customer's own systems and the Customer is its controller. JeffOps erases it with its scan, with SecurityPortal's connection
(clause 7.8) or with the Organisation, not per person inside a scan (clause 10.3).

1.6 **ShareCare content.** The records that ShareCare keeps about how the Customer's Microsoft 365 is shared (Annex 1, ShareCare) hold directory
identifiers of the people who own or receive what is shared, keyed fingerprints of outside recipients' e-mail addresses, and outside domain names.
This content comes from the Customer's own systems and the Customer is its controller. JeffOps erases it with the scan that no longer finds it, with
its source (clause 7.13), with ShareCare's connection (clause 7.12) or with the Organisation, not per person (clause 10.3).

1.7 **Incarta content.** The Conditional Access settings that Incarta reads, and stores as snapshots (Annex 1, Incarta), hold the display name and
user principal name of the users of the Customer's directory, the directory identifiers of the members and owners of groups, role assignments, and the
applications, devices and licence facts those settings refer to. Where the tenant has Microsoft Entra ID P2, Incarta also holds the risk level of a
user, by directory identifier only. Unlike SecurityPortal, which keeps at most 50 affected people per check, Incarta keeps this for all users of the
Customer's directory. This content comes from the Customer's own systems and the Customer is its controller. JeffOps erases it when the snapshot
reaches the end of its retention, with Incarta's connection (clause 7.16) or with the Organisation, not per person inside a snapshot (clause 10.3).

## 2. Subject matter, nature, purpose and duration

2.1 **Subject matter:** providing the Service: WebScan, MailTrust, APIState, SecurityPortal, ShareCare, Incarta and the platform around them
(sign-in, roles, notifications, integrations with ticketing systems, partners, audit, billing, export and deletion).

2.2 **Nature:** collecting, storing, comparing, analysing, displaying, sending as notifications, exporting and deleting data; for APIState also reading configuration from, and on the Customer's instruction writing configuration to, the Customer's systems; for
SecurityPortal reading settings of the Customer's Microsoft 365 without changing them; for ShareCare reading how the Customer's Microsoft 365 is shared (clause 7.11) without changing it, recording what it finds as identifiers and codes rather than names, and,
where the Customer has approved it, reading the sharing and permission events in the Customer's audit log to find what changed since the last scan (clause 7.14); for Incarta reading the Conditional Access configuration of the Customer's Microsoft 365, and the
directory objects it refers to, without changing it (clause 7.15), keeping it as snapshots, and evaluating sign-in scenarios against a snapshot; looking up the Organisation's logo from public sources (clause 7.10); sending findings to the ticketing systems and
other receivers the Customer chooses (clause 8.6); and sending a Partner's reports about the Customer by e-mail (clause 14.5).

2.3 **Purpose:** only to provide, secure and support the Service for the Customer, and as the law requires.

2.4 **Duration:** for the term of the Service Agreement, and after it until the data is deleted under clause 12.

## 3. Personal data and data subjects

3.1 The categories are listed in Annex 1. The Customer decides what it puts into the Service and does not put special categories of personal
data (GDPR article 9) or criminal data into it.

## 4. Instructions

4.1 JeffOps processes personal data only on the Customer's documented instructions. The Service Agreement, this DPA and the Customer's settings and actions in the Service (such as adding a
website, confirming a Baseline, switching automatic restore on, starting a restore, connecting SecurityPortal, ShareCare or Incarta, starting a ShareCare scan, switching on Incarta's optional
sign-in counts or directory audit events, switching a ShareCare source on or off, setting up a source or approving ShareCare's optional audit-log permissions, allowing a Partner to see names
in ShareCare, connecting a ticketing system, or allowing a Partner's ticketing system to receive findings) are those instructions.

4.2 JeffOps may process personal data otherwise only where EU or Dutch law requires it. It then tells the Customer first, unless that law
forbids it.

4.3 JeffOps tells the Customer if it believes an instruction breaks the GDPR or other data protection law.

## 5. Confidentiality

5.1 JeffOps allows only people who need it for their work to process personal data, and only as far as needed. They are bound to
confidentiality.

## 6. Security

6.1 JeffOps takes the technical and organisational measures in Annex 2. It may improve them, but will not reduce the overall level of
protection.

## 7. Credentials and access to the Customer's systems

7.1 Credentials are encrypted with a separate key per Credential, protected by a key in a hardware security module (HSM). Only APIState's
isolated worker, which has no public endpoint, may unlock them. They are never shown, exported, logged or included in an exit package, and
can only be replaced or destroyed.

7.2 A Credential is destroyed at once when its Connection is removed or the Organisation leaves SeQontrol. It remains, encrypted, in
database backups until they expire: it can no longer be restored after 7 days, and the backup files are removed within 14 days.

7.3 APIState writes into the Customer's systems only as Service Agreement clause 7.4 describes: on a Connection where the Customer switched
automatic restore on, or in a restore the Customer starts, and only to return to a Baseline the Customer confirmed. Every write is recorded
with the Connection, item and who or what started it.

7.4 For Microsoft 365, read and write permissions are granted only by an admin of the Customer's Microsoft Entra ID consenting to
SeQontrol's applications. The Customer can withdraw that consent at any time.

7.5 Fields that APIState recognises as secret (such as passwords, secrets, tokens and keys) are stored only as a hash and never shown.

7.6 The content of the Customer's systems is not sent to any AI model.

7.7 **SecurityPortal reads only.** SecurityPortal reads the settings of the Customer's Microsoft 365 with its own SeQontrol application,
separate from APIState's applications, and only after an admin of the Customer's Microsoft Entra ID has consented to it. It asks only for
read permissions, listed in the Service, and never writes into the Customer's systems. It signs in with a SeQontrol certificate whose
private key stays in a key vault; it holds no Credential of the Customer.

7.8 **Ending SecurityPortal's connection.** When a Tenant admin disconnects SecurityPortal, scanning stops and SecurityPortal's data of the
Organisation is deleted at once. When the consent is withdrawn in the Customer's Microsoft Entra ID instead, scanning stops at once and the
data is kept for 30 days, so that the Customer can connect again without losing its history; after those 30 days it is deleted, unless
SecurityPortal was connected again in the meantime.

7.9 **Ticketing systems.** To connect a ticketing system (TOPdesk), the Customer or its Partner gives the address, the login name of an
account in that system and an application password. The password is kept only in a key vault: it is never shown, logged or included in an
export or exit package, and is deleted at once when the connection is removed. In that system SeQontrol only creates and updates tickets
about its own findings and reads back their status.

7.10 **Organisation logo.** SeQontrol looks for the Organisation's logo when the Organisation is created, when a Partner creates it and when
a Tenant admin asks for a new search. It uses only a domain name: the domain of the e-mail address of the person who signed up, or the
domain the Partner or the Tenant admin entered. Public e-mail domains are never searched. To find the logo JeffOps sends (a) to Microsoft's
public sign-in service, without signing in, the domain and a made-up user name at that domain, never the address of a real person, and (b)
to the Organisation's own public website the requests of an ordinary visitor for its home page, its robots.txt and a few image files. It
sends nothing else about the Customer or its Users and uses no third-party logo service. What is found is stored only as a proposal and
appears in no document until a Tenant admin accepts it; a Tenant admin can also upload a logo, dismiss the proposal or remove the logo. The
Customer's creation of the Organisation and the actions of its Tenant admins and Partner are the instruction for this search (clause 4.1).
Microsoft's sign-in service and the Customer's website receive only what is described here and do not process Customer Data on JeffOps'
behalf; they are not sub-processors (compare clause 8.6).

7.11 **ShareCare reads only.** ShareCare reads the Customer's Microsoft 365 with its own SeQontrol application, separate from the applications of
APIState and SecurityPortal, and only after an admin of the Customer's Microsoft Entra ID has consented to it. It asks only for read permissions,
listed in the Service. With them it reads what is shared and with whom: the identifiers, permissions and sensitivity labels of shared items; the
members of teams and channels; the permissions of applications; the forwarding actions of inbox rules; the permissions of main calendars; and the
users, groups and domains of the directory. It does not read the content of files, mail, chats or calendar events. Where the Customer has set them
up (clause 7.13), it reads sharing in Power BI and Power Apps in the same way, through Microsoft's read-only administration interfaces. The
permissions Microsoft offers for this allow more than this use; ShareCare uses them only as described here. It changes nothing in the Customer's
systems; the only things it asks Microsoft to create are searches of the Customer's audit log (clause 7.14) and Power BI metadata scans, which
Microsoft keeps under its own rules. It signs in with a SeQontrol certificate whose private key stays in a key vault; it holds no Credential of the
Customer. The names of people, files, sites, workspaces, apps and labels that the Service shows are read live from Microsoft for the page being
viewed, kept in memory for at most 5 minutes and not stored.

7.12 **Ending ShareCare's connection.** When a Tenant admin disconnects ShareCare, scanning stops and ShareCare's data of the Organisation is
deleted at once. When the consent is withdrawn in the Customer's Microsoft Entra ID instead, scanning stops at once and the data is kept for 30
days, so that the Customer can connect again without losing its history; after those 30 days it is deleted, unless ShareCare was connected again in
the meantime. When Microsoft refuses ShareCare's access without the consent being withdrawn, scanning stops and the data is deleted 30 days after
ShareCare noticed it, unless access works again in the meantime.

7.13 **ShareCare's sources.** ShareCare always reads sharing in SharePoint and OneDrive. Where the Service offers them to the Customer, it also
reads Teams, shared channels, application permissions, inbox forwarding rules and calendar sharing, and, once the Customer has set them up in its
own tenant, Power BI and Power Apps. A ShareCare manager of the Customer can switch each source other than SharePoint and OneDrive off; its data is
then deleted. A source that the Service does not offer to the Customer, or that is switched off or not set up, is not read.

7.14 **ShareCare and the audit log (optional).** If an admin of the Customer's Microsoft Entra ID approves ShareCare's two optional read
permissions for the audit log of SharePoint and OneDrive, ShareCare reads the sharing and permission events recorded there, to find which libraries
changed since the last scan and read only those again; every library is still read in full at least every 30 days and whenever a User asks for a
full scan. These records name the person who acted, an IP address and the file concerned. ShareCare reduces each record in memory, as it receives
it, to Microsoft's identifiers, a time and the name of the operation, and stores, logs or sends nothing else of it. For the same purpose, and with
the permission it already holds, it reads the entries of the Customer's Entra audit log that record a change of a user's type (member or guest),
and keeps only whether such a change happened. The Customer can withdraw the optional permissions at any time in Microsoft Entra ID; ShareCare then
reads everything on every scan.

7.15 **Incarta reads only.** Incarta reads the Conditional Access configuration of the Customer's Microsoft 365 with its own SeQontrol application,
separate from the applications of APIState, SecurityPortal and ShareCare, and only after an admin of the Customer's Microsoft Entra ID has consented
to it. It asks only for read permissions, listed in the Service, and never writes into the Customer's systems. With them it reads Conditional Access
policies, named locations and authentication strengths, and the users, groups, roles, applications, devices and licence facts they refer to. It does
not read the content of files, mail, chats or calendar events. It changes nothing in the Customer's tenant. It signs in with a SeQontrol certificate
whose private key stays in a key vault; it holds no Credential of the Customer.

7.16 **Ending Incarta's connection.** When a Tenant admin disconnects Incarta, or the consent is withdrawn in the Customer's Microsoft Entra ID,
reading stops at once. Incarta's data of the Organisation is then kept for at most 30 days, so that the Customer can connect again without losing its
history; after those 30 days it is deleted, unless Incarta was connected again in the meantime.

7.17 **Incarta's optional data.** Incarta reads sign-in counts and directory audit events only where they are switched on. Of sign-ins it keeps daily
counts per policy, application and result, and never a user, an address, a city or a device. Of directory audit events it keeps, for each addition,
change or removal of a Conditional Access policy, the policy, the time, the activity and the identifier of the one who acted, and no name; the name is
shown from the snapshot's directory copy while that exists. The user risk level is read only where the tenant has Microsoft Entra ID P2, and kept by
directory identifier only.

## 8. Sub-processors

8.1 The Customer gives general authorisation for JeffOps to use sub-processors. The current list is in the SeQontrol sub-processor list.

8.2 JeffOps imposes on each sub-processor data protection obligations that are at least as protective as this DPA. JeffOps remains
responsible to the Customer for its sub-processors.

8.3 JeffOps tells the Customer by e-mail to its Tenant admins at least 30 days before it adds or replaces a sub-processor.

8.4 The Customer may object within that period on reasonable grounds about data protection. The parties then discuss the objection in good
faith. If they cannot resolve it, the Customer may end the Service Agreement before the change takes effect, without a fee, and JeffOps
refunds fees paid for the period after the end.

8.5 In an emergency, for example when a sub-processor suddenly stops, JeffOps may replace it at shorter notice. It then tells the Customer
at once and clause 8.4 applies from that moment.

8.6 **Receivers the Customer chooses.** A ticketing system, a Microsoft Teams or Slack channel, a webhook or a SIEM that the Customer
connects, or that its Partner connects within the access and permissions the Customer gave it, is a recipient chosen by the Customer, not
a sub-processor of JeffOps. JeffOps sends it only what the Customer chose and is not responsible for what that receiver keeps. What is sent
about findings:

- to a ticketing system: per finding the product, the finding's title, what it is about (such as a domain, a website or "Microsoft 365
  tenant", never a person), its severity, state and dates, a description of what is wrong and how to fix it, a link to the finding in
  SeQontrol, for a Partner's system the name of the Organisation, and, when a finding is accepted as a risk, the reason a User typed and
  its end date;
- to a Teams or Slack channel: the same as to a ticketing system;
- to a webhook: the same, but without the description and without the reason for accepting a risk.

The reason for accepting a risk is limited in length and may not contain an e-mail address. Users should not name people in it.

## 9. International transfers

9.1 JeffOps stores Customer Data in the European Union, in Microsoft Azure's Sweden Central region.

9.2 Some sub-processors, or their own sub-processors, may access personal data from outside the European Economic Area, for example for
support or payment processing. JeffOps allows such a transfer only with a valid safeguard under chapter V of the GDPR, such as an adequacy
decision (including the EU-U.S. Data Privacy Framework for certified companies) or the European Commission's standard contractual clauses.
The sub-processor list names the safeguard for each.

## 10. Assistance

10.1 **Requests from data subjects.** The Service lets the Customer handle most requests itself: Users can export their own personal data,
and Tenant admins can export the Organisation's data and remove people. JeffOps helps with other requests on request, and passes on to the
Customer any request it receives directly, without answering it itself.

10.2 **Erasure of a person.** When a person is erased, the Service removes or pseudonymises their account and their own actions across the
products. Records the Customer needs as evidence, such as audit entries and reasons given for accepting a change, keep the event but no
longer name the person.

10.3 **APIState, SecurityPortal, ShareCare and Incarta content.** Personal data inside configuration content (clause 1.4) is erased with its
Connection or Organisation, inside SecurityPortal scan content (clause 1.5) with its scan, SecurityPortal's connection or the Organisation, inside
ShareCare content (clause 1.6) with the scan that no longer finds it, its source, ShareCare's connection or the Organisation, and inside Incarta
content (clause 1.7) with its snapshot at the end of the snapshot's retention, Incarta's connection or the Organisation; not separately per
person. To remove a person from it, the Customer changes the configuration, the sharing or the directory in its own system, after which the
person's data leaves the history when it reaches the end of its retention, leaves ShareCare's records when the next complete scan no longer finds
it, and leaves Incarta's snapshots as they reach the end of their retention. To answer a person's request for access, a User can look up in
ShareCare what is shared with an e-mail address.

10.4 **Other assistance.** JeffOps gives the Customer reasonable help with security, breach notifications, data protection impact
assessments and prior consultation of a supervisory authority, as far as these concern the Service and taking into account the information
available to JeffOps. JeffOps may charge reasonable costs for help beyond what the Service offers itself, after telling the Customer in
advance.

## 11. Personal data breaches

11.1 JeffOps tells the Customer without undue delay, and in any case within 48 hours, after it becomes aware of a personal data breach
affecting Customer Data.

11.2 The notice says, as far as known: what happened, the categories and approximate number of data subjects and records, the likely
consequences, the measures taken or proposed, and a contact person. JeffOps adds information as it becomes available.

11.3 JeffOps takes reasonable measures to contain the breach and limit its effects. The Customer decides whether to notify the supervisory
authority and data subjects. JeffOps does not notify them on the Customer's behalf unless the Customer asks it to or the law requires it.

## 12. Retention, return and deletion

12.1 During the term, personal data is kept for the periods in Annex 1, after which the Service deletes it automatically.

12.2 At the end of the Service Agreement the Customer can download the exit package and Users can export their own data, as Service
Agreement clause 16 describes. Credentials and the passwords of connected ticketing systems are not returned. Copies of people's profile
photos are not in the exit package either: the originals stay in the Customer's own Microsoft 365.

12.3 After the 30-day pending deletion period, JeffOps deletes all Customer Data, unless EU or Dutch law requires it to keep some (such as
invoices), and issues a signed deletion certificate.

12.4 Deleted data remains in database backups until they expire: it can no longer be restored after 7 days, and the backup files are removed within 14 days. Backups are used only to recover the Service after
a failure; data restored from a backup that should have been deleted is deleted again.

## 13. Audits

13.1 JeffOps makes available to the Customer the information needed to show compliance with article 28 GDPR, such as a description of its
measures, this DPA, the sub-processor list and answers to reasonable written questions.

13.2 If that information is not enough, or a supervisory authority asks for it, the Customer may have an audit done, once a year at most,
by an independent auditor bound by confidentiality. The Customer gives at least 30 days' notice and bears its own costs. The audit takes
place during business hours, does not disturb the Service or other customers, and does not give access to other customers' data or to
Credentials.

13.3 JeffOps does not claim any certification of the Service.

## 14. Partners and support

14.1 A Partner acts in the Customer's Organisation only with the access the Customer approved (Service Agreement clause 6). The Partner is
engaged by the Customer or acts for it; it is not JeffOps' sub-processor. The Customer is responsible for its own arrangements with the
Partner. Only the Partner's own administrators can act in the Customer's Organisation. In ShareCare a Partner and JeffOps support see findings, scores, reasons and outside domains, but no names or e-mail addresses of people and no
names, paths or links of files, sites, workspaces or apps. A ShareCare manager of the Customer can open the names of people, of files, or both, to
the Partner (both are off until then), never to support. An outside domain can identify a person when it is a personal domain.

14.2 JeffOps support accesses an Organisation only with a Tenant admin's grant and within it, except where clause 4.2 or Service Agreement
clause 4.5 applies. Every access is recorded in the Organisation's audit log.

14.3 **Partner requests.** A Partner may ask to become the Customer's Partner (Service Agreement clause 6.9) by entering the Customer's
partner code or the e-mail address of one of the Customer's Tenant admins. JeffOps uses such an address only to find the Organisations in
which that person is a Tenant admin and to show the request to their Tenant admins. The address is not stored with the request, and the
Partner is never told whether a code or address matched. The request shows the Tenant admins the Partner's name, the proposed way of paying
and the Partner's message, and gives the Partner no access. A request that is not answered ends after 30 days. A request or relationship that has ended, been declined or expired is kept for 2 years
after it ends, and then deleted.

14.4 **A Partner's ticketing system.** Findings of the Customer go to a ticketing system that the Partner connects only when a Tenant admin
of the Customer has allowed it for that product, and only while the Partner's access is active. When that access ends, nothing more is
sent.

14.5 **A Partner's reports.** When the Customer approves a Partner, the Partner may have the Service prepare reports about the Customer and
send them by e-mail (Service Agreement clause 6.11). The Customer instructs JeffOps to send them to the recipients chosen there, until a
Tenant admin stops it. The addresses, whoever entered them, are Customer Data. A report holds titles and numbers of findings and the
Partner's note, not the names of the people a finding concerns; the note is the Partner's text. The PDF is made when it is downloaded or
sent and is not kept. Each e-mail has an unsubscribe link; an unsubscribe is kept as a hash of the address, so that it stays honoured also
after the Partner's access ends. Each send is recorded with the address in the Customer's disclosure log, which cannot be changed and is kept
as long as the Organisation exists. A recipient's request to see or erase their data goes to the Customer; the Customer or the Partner can
remove the address from their own list. The reports and their figures are part of the exit package.

## 15. Liability

15.1 Each party's liability under this DPA falls under the limits of Service Agreement clause 20, as far as the GDPR allows.

## 16. Term and precedence

16.1 This DPA runs as long as JeffOps processes personal data for the Customer.

16.2 For the processing of personal data, this DPA prevails over the Service Agreement.

---

## Annex 1: Personal data, data subjects and retention

**Data subjects:** the Customer's Users and administrators; people in the Customer's directory who are given a role in SeQontrol; people named in the Customer's system configurations, in the Microsoft 365 settings that SecurityPortal reads,
in the Conditional Access configuration that Incarta reads (the users and guests of the Customer's directory, and the members and owners of its groups), or in the e-mail reports and notifications that the Service processes; people who own,
receive or act on what is shared in the Customer's Microsoft 365 as ShareCare reads it (the Customer's staff, its guests, and outside people and organisations it shares with); administrators of the Customer's Partner who act in the
Organisation or send it a request; the Customer's billing contact; recipients of a Partner's report, including people without an account.

| Area | Personal data | Kept |
|---|---|---|
| Accounts and access | Name, e-mail or user principal name, Microsoft Entra object identifier, roles; for users and groups given a role: name, e-mail, group membership at the last check | While the person or assignment exists; a person removed from the directory 30 days later; sessions 30 days after last use |
| Profile photos | A copy (96×96) of the Microsoft 365 profile photo of each person who signs in with an account of the Customer's own directory, read with the directory connection's consent; shown only to that person. Photos of other people that SecurityPortal shows when choosing an owner are read by the User's browser from Microsoft and are not stored | While the person can sign in and the directory is connected, refreshed daily; deleted when the photo is removed in Microsoft 365, the night after the person can no longer sign in, on the person's erasure, or when the directory connection ends |
| Organisation logo | The logo image (PNG or JPEG, at most 512 KiB, rewritten without metadata); where and when it was found (Microsoft sign-in page or website address) or that a Tenant admin uploaded it; the domain searched, taken from an e-mail address or entered, and the result of the last search; who accepted or uploaded it, by internal person key. The made-up user name sent to Microsoft is not stored | While the Organisation exists, also in the exit package; a proposal until replaced by a newer find or dismissed; a removed logo is deleted at once; audit entries hold no image (2 years, see Audit log) |
| Audit log | Who did what and when in the Organisation, by internal person key | 2 years; on erasure the person is no longer named |
| Sealed documents (where the Customer uses them) | Content the Customer seals | The period the Customer chooses (1 to 7 years); cannot be changed or deleted before it ends |
| Notifications | Names and e-mail addresses in notification texts and payloads; recipients' addresses | In-app notices 90 days after reading, 13 months at most; webhook deliveries and log 30 days |
| WebScan | Website addresses and results of checks of public websites; who added them; reasons and comments Users type when accepting a finding as a risk | Scan history 365 days; a removed website can be restored for 30 days, then it is deleted with its findings, reasons and comments |
| MailTrust | Domain names; DMARC aggregate and TLS reports (sending server IP addresses, envelope and header domains, reporting organisations); who added them; reasons and comments Users type when accepting a finding as a risk | Reports and domain history 365 days; a removed domain can be restored for 30 days, then it is deleted with its findings, reasons and comments |
| MailTrust forensic reports (only when switched on per domain) | Stored redacted: domain, time, authentication results; no addresses, subjects or message content | 30 days |
| MailTrust report mailbox | Incoming report e-mails | Processed mail 365 days; quarantined mail 30 days |
| APIState | Users' actions (who connected, consented, confirmed, accepted with reason, restored); configuration content with names, user names and e-mail addresses; who changed an item, as the Customer's system reports it; the Entra admin who gave a consent; display names of users, groups and applications looked up in the Customer's directory; change events for the Customer's SIEM feed | History, snapshots, changes and change events 13 months (the latest snapshot while the Connection exists); a removed Connection 30 days |
| SecurityPortal | Settings of the Customer's Microsoft 365 and the results of each check; per check at most 50 affected users, guests, administrators, groups or applications by display name and directory identifier; owners of checks (by internal person key), due dates and notes; reasons and comments Users type when accepting a finding as a risk, and who requested, approved or revoked it; the scan schedule and who changed it | Scans: the latest 100 per Organisation and none older than 365 days (the latest scan always stays); findings, owners and accepted risks while SecurityPortal stays connected; everything deleted at once when a Tenant admin disconnects SecurityPortal, or 30 days after the consent is withdrawn in Microsoft Entra ID unless it is connected again (clause 7.8) |
| ShareCare | Per share and recipient: the source; Microsoft's identifiers of the site, library and item, of the Power BI workspace and item, or of the Power Platform environment and app; how it is shared and the access level; expiry date; the identifier of the item's sensitivity label and whether it counts as sensitive; whether a guest is dormant; score, tier and detection codes; first and last seen; **the directory identifier of the owner** (of a OneDrive, mailbox or calendar) **and of a recipient in the directory, or a keyed fingerprint of an outside recipient's address**; the outside domain; the identifier of an app, a connector or another organisation's team; what a User decided (open, seen, not a risk), who and when, by internal person key. Per scan: who started it (internal person key), whether it was a full scan and why, counts and coverage. Per Organisation: who consented (internal person key), the schedule, the sources switched off, what Partners may see, whether the optional audit-log permissions are granted, statistics without identifiers; per library the times of its last reads; identifiers of directory groups; a hash of the domain list. No names, e-mail addresses, or file, site, workspace or app names, and no content of files, mail, chats or calendars, are stored | A share until the first complete scan that no longer finds it; scans and statistics 13 months; group identifiers 40 days after they were last seen; a source's data at once when it is switched off; everything at once when a Tenant admin disconnects ShareCare, or 30 days after the consent is withdrawn in Microsoft Entra ID unless it is connected again (clause 7.12); deleted with the Organisation |
| ShareCare, read but not stored | Names, e-mail addresses and user principal names of people; names, paths and links of files, folders, sites, teams, channels, workspaces, apps and labels; forwarding and calendar addresses; as Microsoft returns them during a scan or for a page. The address a User types to look someone up, sent to Microsoft to find the person. With the optional permissions (clause 7.14): audit records of sharing and permission events (who acted, IP address, file name and address) and Entra audit entries of a user's type changing | Not stored, logged or sent elsewhere: names on screen at most 5 minutes in memory; a scan's directory read at most 1 hour after its last use; audit records reduced as they are received |
| Incarta | Conditional Access policies (name, state, conditions and controls), named locations and authentication strengths. Of the directory objects they refer to: **of every user of the Customer's directory** the object identifier, display name, user principal name, user type, whether the account is enabled and, for guests, the external user state; of groups the name, type, whether it can be given a role, and the object identifiers of members and owners; role assignments (role, directory identifier of the person or object, active or eligible, scope); applications (service principals); devices, without display name; licence facts as yes or no (Entra ID P1, Entra ID P2, Intune, Workload ID Premium). Where the tenant has Entra ID P2: **the risk level that Microsoft assigns to a user's account** (its assessment of whether the account may be compromised), with risk state and time of last update, by object identifier only, without name. Where the Customer switches it on: daily counts of sign-in results per policy, application and result, with no user, address, city or device; and, for each addition, change or removal of a Conditional Access policy, who changed it: the policy, the time, the activity and the actor's identifier, without name. What a User decided on findings and scenarios, and who (by internal person key). No content of files, mail, chats or calendars is read | Snapshots 30 days; where the Customer has switched on history, 90 days, then the earliest snapshot of each calendar month for up to 13 months (when history is switched off, older snapshots are deleted after 30 days); who changed a policy, like snapshots; sign-in counts 90 days; at most 30 days after Incarta is disconnected or the consent is withdrawn in Microsoft Entra ID, unless it is connected again (clause 7.16); deleted with the Organisation |
| Partners | The Partner's name and the access the Customer approved; partner requests (proposed way of paying, the Partner's message, dates); each entry into the Organisation and each change made in it by a Partner's administrator | Relationship and requests while the relationship lasts, and then for 2 years after the request or relationship ends (ended, declined or expired), after which they are deleted; an unanswered request ends after 30 days; the record of entries and changes for the daily summary 30 days (the changes themselves stay in the audit log) |
| Partner reports | The recipients' e-mail addresses; the result of each send; the partner's note and reply address, which can name a person; the partner's company name and logo; numbers and titles of findings and tallies of the partner's actions, without names | Settings and recipients while the partnership lasts; a report, its note and its send results until the next report is ready; figures and tallies 13 months; all of these removed when the partnership ends. Unsubscribes (a hash of the address) while the Organisation exists; the address in the disclosure log while the Organisation exists. Branding while the partner's organisation exists |
| Ticketing | Per finding sent: product, title, what it is about, severity, state, dates, link and the text sent (which can include a reason a User typed); the ticket's number in the ticketing system; the system's address and the login name of its account (the password is only in a key vault) | Texts sent 30 days after sending; the link between a finding and its ticket while the connection exists, and 30 days after the connection is removed or the Partner's access ends; deleted with the Organisation. Tickets stay in the ticketing system of whoever connected it |
| APIState Credentials | Credentials (may be linked to a person, such as a user name and password) | Until replaced or destroyed; in backups at most 14 days after (restorable for 7) |
| Billing | Name, e-mail, address and VAT number of the billing contact; invoice references | Invoices 7 years (Dutch tax law); payment details are held only by Stripe, never by JeffOps |
| Operational logs | Technical identifiers, no content | 30 days |
| Database backups | Copies of all of the above (point-in-time restore) | Restorable 7 days; files removed within 14 days |

## Annex 2: Technical and organisational measures

1. **Hosting in the EU.** Customer Data is stored in Microsoft Azure, region Sweden Central. Backups stay in the same region.
2. **Encryption.** All connections use TLS. Databases and storage are encrypted at rest.
3. **Credentials.** Each APIState Credential is encrypted with its own AES-256 key, which is wrapped by an RSA key held in a hardware
   security module in a dedicated premium key vault. The internet-facing part of APIState can wrap but not unwrap; only the isolated worker
   can unwrap. Microsoft 365 access uses certificates whose private keys cannot be exported from the vault; SecurityPortal has the vault sign
   for it and never reads its private key. Passwords of connected ticketing systems are kept only in a key vault.
   ShareCare's access to Microsoft 365 uses its own certificate, whose private key cannot be exported from its key vault; only
   ShareCare's internal worker can have the vault sign with it.
   Incarta's access to Microsoft 365 uses its own certificate, whose private key cannot be exported from its key vault.
4. **Tenant isolation.** Each Organisation's data is separated by row-level security in the database on every table that holds it, in
   addition to checks in the application.
5. **Access control.** Users sign in through Microsoft Entra ID with the Customer's own accounts. Role-based access within the
   Organisation. Privileged and destructive actions need multi-factor authentication or a fresh step-up. Partners act only within the
   access the Customer approved.
6. **Least privilege.** Each service has its own identity and its own database and may reach only what it needs. Microsoft 365 permissions
   are split into a read application and a restore application that asks only for the permissions it restores. SecurityPortal has its own
   application with read permissions only; a write permission found granted to it is reported and never used.
   ShareCare has its own application with read permissions only; the part that reads the Customer's systems is an internal service
   with no public address, and the public part never signs for Microsoft.
   Incarta has its own application with read permissions only.
7. **Network.** Databases, key vaults, storage and cache are reachable only through private endpoints. APIState calls the Customer's
   systems from one fixed outbound IP address and refuses private and internal addresses. Ticketing connections go only to TOPdesk's cloud
   addresses (topdesk.net) over HTTPS. The logo search connects only to public internet addresses over HTTPS, follows at most three
   redirects and limits time and size.
   ShareCare connects only to Microsoft's own interfaces (Microsoft Graph and, for Power BI and Power Apps, their administration
   interfaces) over HTTPS, follows no redirects and refuses any path that is not on its fixed list.
   Incarta connects only to Microsoft's own interfaces (Microsoft Graph) over HTTPS.
8. **Audit.** Actions in an Organisation are recorded in an append-only audit log, whose integrity is checked against anchors kept in
   storage that does not allow them to be changed or deleted. Access to key vaults and database permission changes are logged.
9. **Support access.** JeffOps staff access an Organisation only with a Tenant admin's grant, read-only unless the grant allows more, and
   every request is logged.
10. **Secrets.** Secrets are kept only in key vaults, never in code, logs or tests.
11. **Write safeguards (APIState).** Automatic restore off by default; preview before a restore by a person; pause after three restores of
    an item within 24 hours; a pause switch per Connection; an emergency stop for all writes.
12. **Resilience.** Database backups with point-in-time restore for 7 days; the key vault holding Credentials has purge protection.
13. **Retention and deletion.** Automatic deletion jobs enforce the periods in Annex 1. Deleting an Organisation produces a signed deletion
    certificate.
14. **Development.** Changes are tested automatically and reviewed before release, with security reviews of sensitive changes.
15. **Personal data in ShareCare.** ShareCare stores no e-mail address: an outside recipient known only by address is stored as an HMAC
    fingerprint under a key derived from the service's own key and the Organisation's random salt, which is destroyed with the Organisation's data;
    Microsoft's permission identifiers, which can contain an address, are stored hashed in the same way. Audit records are reduced as they are
    received. Automated tests plant names, addresses, IP addresses and file names in sample data and fail when any of them appears in a table, a
    log line or a message.
