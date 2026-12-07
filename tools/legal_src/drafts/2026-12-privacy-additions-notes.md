# Notes to the December 2026 privacy draft (profile photos, SecurityPortal)

DRAFT working notes for Jeff and the lawyer. Not published. The drafts are `privacy-statement.v1.1-draft.md` and
`privacy-statement.v1.1-draft.nl.md` in this folder. The approved documents in `tools/legal_src/` are unchanged.

## 0. The main point first: where these facts belong

The privacy statement covers only data for which JeffOps is the controller (its section 2.1). Section 2.2 explicitly excludes data that
SeQontrol collects for customers, for which the customer is the controller and JeffOps the processor under the DPA.

Both new topics look like that customer data:

- the stored copy of a profile photo (fetched from the customer's own directory, stored within the organisation's data, shown only inside
  the organisation);
- SecurityPortal's scan data (results about the customer's own tenant).

So the binding retention terms most likely belong in **DPA Annex 1**, with the privacy statement only informing people (new section 2A in
the draft). Proposed DPA and sub-processor wording is in section 4 below. Whether that split is right is open question 1.

## 1. Places in the current documents that these additions affect

| Document, place | What it says now | Proposed change |
|---|---|---|
| Privacy statement 2.2 | Customer data examples: people, scan results, reports, configurations | Add "their profile photos" (done in draft) and point to new section 2A |
| Privacy statement, new 2A | (none) | New section: profile photo, SecurityPortal removal rule, owner-picker photos (done in draft) |
| Privacy statement 5.1 | Sign-in only with the organisation's Microsoft Entra ID | Add "or in another way, for example with Google" (done in draft); 5.2 then needs what such a sign-in sends (open question 7) |
| Privacy statement 11, 12 (recipients, transfers) | Microsoft as JeffOps' service provider | No change needed for the photos: the browser-direct read and the directory read happen in the customer's own Microsoft tenant, where Microsoft acts for the customer (as sub-processor list 2.2 already says) |
| Privacy statement 14 (rights) | Rights against JeffOps as controller | No change; photo export and erasure run through the customer (DPA 10.1, 10.2) |
| Privacy statement 16 | Version and notice to admins | New version 1.1 and the advance e-mail to customers' administrators |
| DPA 2.1 (subject matter) | "WebScan, MailTrust, APIState and the platform around them" | Add SecurityPortal (see section 2: already incomplete today) |
| DPA 2.2 (nature) | Reading configuration from the Customer's systems is described for APIState only | Add: reading the Customer's Microsoft 365 configuration for SecurityPortal; reading profile photos from the Customer's directory |
| DPA 7 / 7.4 (consent) | Headed "(APIState)"; Microsoft 365 permissions only by admin consent | State that SecurityPortal's app and the "SeQontrol Directory" app are also granted only by admin consent, and can be withdrawn at any time; withdrawal of SecurityPortal's app starts the 30-day rule |
| DPA 10.1, 10.2 (export, erasure) | Users export their own data; erasure removes the person's account and actions | Consistent with the facts; optionally name the profile photo explicitly |
| DPA 12.3, 12.4 (deletion on exit, backups) | 30-day pending deletion, then deletion; backups up to 14 days | Conflicts with "deleted at once" for SecurityPortal on leaving (open questions 3 and 4) |
| DPA Annex 1 | No row for photos or SecurityPortal | Two new rows (section 4) |
| DPA Annex 2 item 5 | "Users sign in through Microsoft Entra ID with the Customer's own accounts" | Mention other sign-in (Google) if that is offered |
| Sub-processor list 2.2 | "APIState and the directory connection read (and, for Restore, write) the Customer's own Microsoft 365 tenant" | Add SecurityPortal, and the browser reading photos directly from Microsoft with the person's own sign-in |

## 2. Statements that would become untrue (or already are)

1. **Privacy statement 5.1:** "You sign in to SeQontrol with an account from your own organisation's Microsoft Entra ID". The photo facts
   name people who sign in another way, for example with Google, so sign-in is not only through Entra ID. (Changed in the draft.)
2. **DPA Annex 2 item 5:** "Users sign in through Microsoft Entra ID with the Customer's own accounts". Same reason.
3. **DPA 2.1:** the subject matter lists WebScan, MailTrust and APIState but not SecurityPortal, which is live in production. That is
   already incomplete, independent of these additions.
4. **DPA Annex 1:** has no row for SecurityPortal or for profile photos, so DPA 12.1 ("kept for the periods in Annex 1") gives no period
   for them.
5. **"Deleted at once" (fact 2) versus DPA 12.3:** an Organisation that leaves goes through a 30-day pending deletion period before its
   Customer Data is deleted. SecurityPortal's data cannot be both deleted at once and held for 30 days with the rest. One of the two texts
   has to give way.
6. **"Deleted" versus DPA 12.4:** deleted data stays in database backups for up to 14 days (restorable for 7). "Deleted at once" and
   "deleted after 30 days" should say this, or refer to 12.4.

Nothing in the current privacy statement about Microsoft, recipients, transfers or rights becomes untrue: those sections concern JeffOps
as controller, and the new processing is customer data.

## 3. Open questions for the lawyer or Jeff

1. **Controller or processor:** confirm that the stored profile photo and SecurityPortal's data are customer data (JeffOps as processor).
   If so, the "Basis: customer contract" in the facts is the customer's basis, not JeffOps'. Should the privacy statement then state a
   basis at all in 2A.4, or only describe the processing?
2. **The 30-day hold after the app is removed:** the customer's admin removes the app, and JeffOps keeps the data 30 days anyway. Is it
   enough that this is written into DPA Annex 1 as the customer's documented instruction? Can a customer ask for immediate deletion during
   those 30 days, and does the notice to admins need to say so?
3. **Leaving SeQontrol:** should SecurityPortal's data really be deleted at once when the organisation leaves, ahead of the 30-day
   pending deletion that applies to everything else (DPA 12.3)? That would also take it out of the exit package.
4. **Backups:** add "subject to DPA 12.4 (backups)" to both deletion rules?
5. **SecurityPortal's normal retention:** the facts give the rules on removal and disconnection, but not how long scan history, results
   and findings are kept while the organisation stays connected. DPA Annex 1 needs a period (WebScan and MailTrust use 365 days). Not
   drafted: Jeff to decide.
6. **Browser-direct photo read:** the photo read by the person's own browser, and the colleagues' photos in the owner picker, never reach
   SeQontrol's servers. Is mentioning them for transparency enough, with no basis or retention? (Drafted that way.)
7. **Other sign-in methods:** what does a Google sign-in send, and is Google a separate controller for it? Privacy statement 5.2 currently
   describes only Entra ID. Not drafted beyond naming the possibility in 5.1.
8. **Who sees a stored photo:** "only people of the same organisation". Does that include a partner acting for the organisation, or
   JeffOps support with a Tenant admin's grant (DPA 14, Annex 2 item 9)? The draft says only "people of your own organisation".
9. **"Later" in people pickers:** describe the picker use now, before it exists, or add it when it ships? The draft follows the facts and
   says "later".
10. **Notice of change:** version 1.1 needs the advance e-mail to customers' administrators (privacy statement 16.1); DPA changes may need
    the Service Agreement's change procedure.

**A factual point to check (not legal):** on 7 December 2026 the SecurityPortal app registration (e6d08330-…) has no delegated
permissions at all, only application permissions. The owner-picker photos are described as read with the delegated permission
ProfilePhoto.Read.All. So either that permission sits on another app, such as the shell's sign-in app, or it still has to be added and
consented. Confirm which app it is before the text names it.

## 4. Proposed wording for the DPA and the sub-processor list (draft, not in the approved files)

### DPA Annex 1, two new rows

English:

| Area | Personal data | Kept |
|---|---|---|
| Profile photos (where the Customer's admin approved the "SeQontrol Directory" app's read-only permission to profile photos) | One small (96 x 96) copy of a User's Microsoft 365 profile photo, shown only to people of the same Organisation | While the person is a member and the directory connection is in place; deleted at the next daily refresh after the photo is removed in Microsoft 365, on erasure of the person, or with the Organisation's data; included in the person's export |
| SecurityPortal | Scan history, results, findings, waivers, check owners and due dates, schedule | [period while connected: to be decided]; if the Customer removes or blocks SecurityPortal's app in its own Microsoft tenant, 30 days, then deleted unless reconnected; if the Customer disconnects SecurityPortal in the Service, or the Organisation leaves, deleted at once [see open questions 3 and 4] |

Dutch:

| Gebied | Persoonsgegevens | Bewaard |
|---|---|---|
| Profielfoto's (als de beheerder van de Klant alleen-lezen toegang tot profielfoto's heeft goedgekeurd voor de app 'SeQontrol Directory') | Eén klein exemplaar (96 x 96) van de Microsoft 365-profielfoto van een Gebruiker, alleen getoond aan mensen van dezelfde Organisatie | Zolang de persoon lid is en de directoryverbinding bestaat; verwijderd bij de eerstvolgende dagelijkse verversing nadat de foto in Microsoft 365 is verwijderd, bij het wissen van de persoon, of met de gegevens van de Organisatie; opgenomen in de export van de persoon |
| SecurityPortal | Scangeschiedenis, resultaten, bevindingen, uitzonderingen, eigenaren en deadlines van controles, schema | [termijn zolang verbonden: nog te bepalen]; verwijdert of blokkeert de Klant de app van SecurityPortal in zijn eigen Microsoft-tenant, dan 30 dagen, daarna verwijderd tenzij opnieuw verbonden; ontkoppelt de Klant SecurityPortal in de Dienst, of verlaat de Organisatie de Dienst, dan direct verwijderd [zie open vragen 3 en 4] |

### Sub-processor list 2.2, proposed wording

English: "**The Customer's own Microsoft Entra ID and Microsoft 365.** Users sign in with accounts in the Customer's own directory.
APIState, SecurityPortal and the directory connection read (and APIState, for Restore, writes) the Customer's own Microsoft 365 tenant with
its admin's consent, and a User's browser reads profile photos directly from Microsoft with that User's own sign-in. Microsoft acts there
for the Customer under the Customer's own agreement with Microsoft."

Dutch: "**De eigen Microsoft Entra ID en Microsoft 365 van de Klant.** Gebruikers loggen in met accounts in de eigen directory van de
Klant. APIState, SecurityPortal en de directoryverbinding lezen (en APIState schrijft, voor Herstel) in de eigen Microsoft 365-tenant van de
Klant met toestemming van diens beheerder, en de browser van een Gebruiker leest profielfoto's rechtstreeks bij Microsoft met de eigen
aanmelding van die Gebruiker. Microsoft handelt daar voor de Klant, onder de eigen overeenkomst van de Klant met Microsoft."
