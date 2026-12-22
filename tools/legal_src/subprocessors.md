# SeQontrol sub-processors

Version 1.3, 22 December 2026

JeffOps uses the sub-processors below to provide SeQontrol. This list is part of the Data Processing Agreement (DPA). JeffOps announces a new
or replaced sub-processor at least 30 days in advance (DPA clause 8).

## 1. Sub-processors

| # | Sub-processor | Purpose | Personal data | Location of the data | Transfer outside the EEA |
|---|---|---|---|---|---|
| 1.1 | Microsoft Ireland Operations Limited (Microsoft Azure) | Hosting of the Service: application servers, databases and their backups, file storage, message queues, cache, key vaults with hardware security modules, operational monitoring | All Customer Data (DPA Annex 1), including encrypted Credentials | EU: Azure region Sweden Central | Not as part of storage. Remote access by Microsoft or its affiliates from outside the EEA, for example for support, is covered by Microsoft's Data Protection Addendum, including the EU standard contractual clauses and the EU-U.S. Data Privacy Framework |
| 1.2 | Microsoft Ireland Operations Limited (Azure Communication Services) | Sending e-mail from SeQontrol: sign-in and account messages, notifications, digests, legal notices and reports a Partner has sent to its customer | Recipients' names and e-mail addresses; the content of the message, which may include names and e-mail addresses from notifications | EU: Azure Communication Services data location Europe (EU Data Boundary) | As 1.1 |
| 1.3 | Microsoft Ireland Operations Limited (Microsoft 365, Exchange Online) | Receiving the DMARC and TLS reports that mail providers send for the Customer's monitored domains (MailTrust's report mailbox) | Report e-mails: sending server IP addresses, domains, reporting organisations; for forensic reports (only when switched on) the original message as sent by the reporter, before MailTrust stores a redacted extract | Microsoft 365, under Microsoft's data residency commitments for JeffOps' Microsoft 365 tenant | As 1.1 |
| 1.4 | Stripe Payments Europe, Limited (Ireland) | Payment processing, subscriptions, invoices, VAT calculation and the billing portal | Billing contact's name, e-mail address, address and VAT number; payment details (card or bank account), which JeffOps never receives; invoice and payment history | Stripe's infrastructure, including in the United States | Yes, to Stripe, Inc. and its affiliates in the United States: EU-U.S. Data Privacy Framework and the EU standard contractual clauses in Stripe's Data Processing Agreement |

## 2. Not sub-processors

These parties are involved in using SeQontrol but do not process Customer Data for JeffOps:

2.1 **JeffOps' identity service (Authn).** Sign-in to SeQontrol goes through JeffOps' own identity service. JeffOps runs it itself, on
Microsoft Azure (sub-processor 1.1). It is not a separate party.

2.2 **The Customer's own Microsoft Entra ID, Microsoft 365, Power BI and Power Platform.** Users sign in with accounts in the Customer's own
directory. APIState and the directory connection read (and, for Restore, write), and SecurityPortal, ShareCare and Incarta read, the Customer's own
Microsoft 365 tenant with its admin's consent; ShareCare also reads the Customer's Power BI and Power Apps where the Customer has set that up.
Microsoft acts there for the Customer under the Customer's own agreement with Microsoft.

2.3 **The Customer's own systems and receivers.** The APIs APIState connects to (such as TOPdesk), and the receivers the Customer sets up for
notifications (such as Microsoft Teams workflows, webhooks or a SIEM), are chosen and controlled by the Customer.

2.4 **Partners.** A Partner the Customer approves acts for the Customer, not for JeffOps (DPA clause 14).

2.5 **Timestamping.** When a document is sealed, a timestamping authority receives only a cryptographic hash of the document, never its
content.

2.6 **DNS and public websites.** WebScan and MailTrust read public DNS records and public websites. No Customer Data is sent to a third-party
DNS service.

## 3. Changes

3.1 Changes to this list are announced by e-mail to the Tenant admins at least 30 days before they take effect, with a new version number
and date.
