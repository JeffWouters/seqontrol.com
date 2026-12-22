# SeQontrol subverwerkers

Versie 1.3, 22 december 2026

JeffOps schakelt de onderstaande subverwerkers in om SeQontrol te leveren. Deze lijst maakt deel uit van de Verwerkersovereenkomst. JeffOps
meldt een nieuwe of vervangende subverwerker ten minste 30 dagen vooraf (artikel 8 van de Verwerkersovereenkomst).

## 1. Subverwerkers

| # | Subverwerker | Doel | Persoonsgegevens | Locatie van de gegevens | Doorgifte buiten de EER |
|---|---|---|---|---|---|
| 1.1 | Microsoft Ireland Operations Limited (Microsoft Azure) | Hosting van de Dienst: applicatieservers, databases en hun back-ups, bestandsopslag, berichtenwachtrijen, cache, sleutelkluizen met hardware security modules, technische monitoring | Alle Klantgegevens (Bijlage 1 van de Verwerkersovereenkomst), ook versleutelde Toegangsgegevens | EU: Azure-regio Sweden Central | Niet als onderdeel van de opslag. Toegang op afstand door Microsoft of gelieerde bedrijven van buiten de EER, bijvoorbeeld voor support, valt onder de Data Protection Addendum van Microsoft, met de modelcontractbepalingen van de EU en het EU-VS-gegevensprivacykader |
| 1.2 | Microsoft Ireland Operations Limited (Azure Communication Services) | Versturen van e-mail vanuit SeQontrol: inlog- en accountberichten, meldingen, overzichten, juridische berichten en rapporten die een Partner aan haar klant laat versturen | Namen en e-mailadressen van ontvangers; de inhoud van het bericht, die namen en e-mailadressen uit meldingen kan bevatten | EU: gegevenslocatie Europa van Azure Communication Services (EU Data Boundary) | Zoals 1.1 |
| 1.3 | Microsoft Ireland Operations Limited (Microsoft 365, Exchange Online) | Ontvangen van de DMARC- en TLS-rapporten die e-mailproviders sturen voor de gevolgde domeinen van de Klant (de rapportenmailbox van MailTrust) | Rapport-e-mails: IP-adressen van verzendende servers, domeinen, rapporterende organisaties; bij forensische rapporten (alleen als aangezet) het oorspronkelijke bericht zoals de rapporteur het stuurt, voordat MailTrust een geschoond uittreksel bewaart | Microsoft 365, volgens de toezeggingen van Microsoft over gegevenslocatie voor de Microsoft 365-tenant van JeffOps | Zoals 1.1 |
| 1.4 | Stripe Payments Europe, Limited (Ierland) | Betalingsverwerking, abonnementen, facturen, btw-berekening en het factuurportaal | Naam, e-mailadres, adres en btw-nummer van de factuurcontactpersoon; betaalgegevens (kaart of bankrekening), die JeffOps nooit ontvangt; factuur- en betaalhistorie | Infrastructuur van Stripe, ook in de Verenigde Staten | Ja, naar Stripe, Inc. en gelieerde bedrijven in de Verenigde Staten: EU-VS-gegevensprivacykader en de modelcontractbepalingen van de EU in de verwerkersovereenkomst van Stripe |

## 2. Geen subverwerkers

Deze partijen zijn betrokken bij het gebruik van SeQontrol, maar verwerken geen Klantgegevens voor JeffOps:

2.1 **De identiteitsdienst van JeffOps (Authn).** Inloggen in SeQontrol loopt via de eigen identiteitsdienst van JeffOps. JeffOps beheert
die zelf, op Microsoft Azure (subverwerker 1.1). Het is geen aparte partij.

2.2 **De eigen Microsoft Entra ID, Microsoft 365, Power BI en Power Platform van de Klant.** Gebruikers loggen in met accounts in de eigen directory
van de Klant. APIState en de directorykoppeling lezen (en bij Herstel schrijven in), en SecurityPortal, ShareCare en Incarta lezen, de eigen
Microsoft 365-tenant van de Klant met toestemming van diens beheerder; ShareCare leest ook Power BI en Power Apps van de Klant waar de Klant dat
heeft ingesteld. Microsoft handelt daar voor de Klant, onder de eigen overeenkomst van de Klant met Microsoft.

2.3 **De eigen systemen en ontvangers van de Klant.** De API's waarmee APIState koppelt (zoals TOPdesk) en de ontvangers die de Klant voor
meldingen instelt (zoals Microsoft Teams-werkstromen, webhooks of een SIEM), worden door de Klant gekozen en beheerd.

2.4 **Partners.** Een Partner die de Klant goedkeurt, handelt voor de Klant, niet voor JeffOps (artikel 14 van de Verwerkersovereenkomst).

2.5 **Tijdstempels.** Bij het verzegelen van een document ontvangt een tijdstempeldienst alleen een cryptografische hash van het document,
nooit de inhoud.

2.6 **DNS en openbare websites.** WebScan en MailTrust lezen openbare DNS-records en openbare websites. Er gaan geen Klantgegevens naar een
DNS-dienst van derden.

## 3. Wijzigingen

3.1 Wijzigingen van deze lijst worden ten minste 30 dagen voordat ze ingaan per e-mail aan de Tenantbeheerders gemeld, met een nieuw
versienummer en een nieuwe datum.
