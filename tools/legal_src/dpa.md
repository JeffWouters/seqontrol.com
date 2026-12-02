# SeQontrol Data Processing Agreement

Version 1.0, 2 December 2026

This Data Processing Agreement (DPA) is part of the SeQontrol Service Agreement between JeffOps, a sole proprietorship (eenmanszaak) registered with
the Dutch Chamber of Commerce (KvK) under number 99353946, Hermesburg 29, 3437 HG Nieuwegein, the Netherlands, and the Customer. Words
defined there have the same meaning here. It meets article 28 of the General Data Protection Regulation (GDPR).

## 1. Roles

1.1 The Customer is the controller of the personal data in Customer Data. JeffOps is its processor.

1.2 Where the Customer is itself a processor for another party, JeffOps is its sub-processor, and the Customer makes sure its own
instructions are allowed by that party.

1.3 JeffOps is controller, not processor, for the contact and billing details of the Customer's contact persons (Service Agreement clause
15.4), for its own log of operator and support actions, and for the deletion certificate.

1.4 **APIState configuration content.** The configurations that APIState reads, and stores as snapshots, Baselines and history, can contain
names, user names and e-mail addresses (for example people named in a policy or group, or the person who changed an item). This content
comes from the Customer's own systems and the Customer is its controller. JeffOps erases it per Organisation and per Connection, not per
person inside a snapshot (clause 10.3).

## 2. Subject matter, nature, purpose and duration

2.1 **Subject matter:** providing the Service: WebScan, MailTrust, APIState and the platform around them (sign-in, roles, notifications,
audit, billing, export and deletion).

2.2 **Nature:** collecting, storing, comparing, analysing, displaying, sending as notifications, exporting and deleting data; for APIState
also reading configuration from, and on the Customer's instruction writing configuration to, the Customer's systems.

2.3 **Purpose:** only to provide, secure and support the Service for the Customer, and as the law requires.

2.4 **Duration:** for the term of the Service Agreement, and after it until the data is deleted under clause 12.

## 3. Personal data and data subjects

3.1 The categories are listed in Annex 1. The Customer decides what it puts into the Service and does not put special categories of personal
data (GDPR article 9) or criminal data into it.

## 4. Instructions

4.1 JeffOps processes personal data only on the Customer's documented instructions. The Service Agreement, this DPA and the Customer's
settings and actions in the Service (such as adding a website, confirming a Baseline, switching automatic restore on, or starting a
restore) are those instructions.

4.2 JeffOps may process personal data otherwise only where EU or Dutch law requires it. It then tells the Customer first, unless that law
forbids it.

4.3 JeffOps tells the Customer if it believes an instruction breaks the GDPR or other data protection law.

## 5. Confidentiality

5.1 JeffOps allows only people who need it for their work to process personal data, and only as far as needed. They are bound to
confidentiality.

## 6. Security

6.1 JeffOps takes the technical and organisational measures in Annex 2. It may improve them, but will not reduce the overall level of
protection.

## 7. Credentials and writing into the Customer's systems (APIState)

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

10.3 **APIState content.** Personal data inside configuration content (clause 1.4) is erased with its Connection or Organisation, not
separately per person. To remove a person from it, the Customer changes the configuration in its own system, after which the person's data
leaves the history when it reaches the end of its retention.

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
Agreement clause 16 describes. Credentials are not returned.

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
Partner.

14.2 JeffOps support accesses an Organisation only with a Tenant admin's grant and within it, except where clause 4.2 or Service Agreement
clause 4.5 applies. Every access is recorded in the Organisation's audit log.

## 15. Liability

15.1 Each party's liability under this DPA falls under the limits of Service Agreement clause 20, as far as the GDPR allows.

## 16. Term and precedence

16.1 This DPA runs as long as JeffOps processes personal data for the Customer.

16.2 For the processing of personal data, this DPA prevails over the Service Agreement.

---

## Annex 1: Personal data, data subjects and retention

**Data subjects:** the Customer's Users and administrators; people in the Customer's directory who are given a role in SeQontrol; people
named in the Customer's system configurations or in the e-mail reports and notifications that the Service processes; the Customer's
billing contact.

| Area | Personal data | Kept |
|---|---|---|
| Accounts and access | Name, e-mail or user principal name, Microsoft Entra object identifier, roles; for users and groups given a role: name, e-mail, group membership at the last check | While the person or assignment exists; a person removed from the directory 30 days later; sessions 30 days after last use |
| Audit log | Who did what and when in the Organisation, by internal person key | 2 years; on erasure the person is no longer named |
| Sealed documents (where the Customer uses them) | Content the Customer seals | The period the Customer chooses (1 to 7 years); cannot be changed or deleted before it ends |
| Notifications | Names and e-mail addresses in notification texts and payloads; recipients' addresses | In-app notices 90 days after reading, 13 months at most; webhook deliveries and log 30 days |
| WebScan | Website addresses and results of checks of public websites; who added them | Scan history 365 days |
| MailTrust | Domain names; DMARC aggregate and TLS reports (sending server IP addresses, envelope and header domains, reporting organisations); who added them | Reports and domain history 365 days |
| MailTrust forensic reports (only when switched on per domain) | Stored redacted: domain, time, authentication results; no addresses, subjects or message content | 30 days |
| MailTrust report mailbox | Incoming report e-mails | Processed mail 365 days; quarantined mail 30 days |
| APIState | Users' actions (who connected, consented, confirmed, accepted with reason, restored); configuration content with names, user names and e-mail addresses; who changed an item, as the Customer's system reports it; the Entra admin who gave a consent | History, snapshots and changes 13 months (the latest snapshot while the Connection exists); a removed Connection 30 days |
| APIState Credentials | Credentials (may be linked to a person, such as a user name and password) | Until replaced or destroyed; in backups at most 14 days after (restorable for 7) |
| Billing | Name, e-mail, address and VAT number of the billing contact; invoice references | Invoices 7 years (Dutch tax law); payment details are held only by Stripe, never by JeffOps |
| Operational logs | Technical identifiers, no content | 30 days |
| Database backups | Copies of all of the above (point-in-time restore) | Restorable 7 days; files removed within 14 days |

## Annex 2: Technical and organisational measures

1. **Hosting in the EU.** Customer Data is stored in Microsoft Azure, region Sweden Central. Backups stay in the same region.
2. **Encryption.** All connections use TLS. Databases and storage are encrypted at rest.
3. **Credentials.** Each APIState Credential is encrypted with its own AES-256 key, which is wrapped by an RSA key held in a hardware
   security module in a dedicated premium key vault. The internet-facing part of APIState can wrap but not unwrap; only the isolated worker
   can unwrap. Microsoft 365 access uses certificates whose private keys cannot be exported from the vault.
4. **Tenant isolation.** Each Organisation's data is separated by row-level security in the database on every table that holds it, in
   addition to checks in the application.
5. **Access control.** Users sign in through Microsoft Entra ID with the Customer's own accounts. Role-based access within the
   Organisation. Privileged and destructive actions need multi-factor authentication or a fresh step-up. Partners act only within the
   access the Customer approved.
6. **Least privilege.** Each service has its own identity and its own database and may reach only what it needs. Microsoft 365 permissions
   are split into a read application and a restore application that asks only for the permissions it restores.
7. **Network.** Databases, key vaults, storage and cache are reachable only through private endpoints. APIState calls the Customer's
   systems from one fixed outbound IP address and refuses private and internal addresses.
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
