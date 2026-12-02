# SeQontrol Verwerkersovereenkomst

Versie 1.0, 2 december 2026

Deze Verwerkersovereenkomst maakt deel uit van de SeQontrol Dienstverleningsovereenkomst tussen JeffOps, een eenmanszaak ingeschreven bij de
Kamer van Koophandel onder nummer 99353946, Hermesburg 29, 3437 HG Nieuwegein, Nederland, en de Klant. Begrippen die daar zijn
omschreven, hebben hier dezelfde betekenis. Zij voldoet aan artikel 28 van de Algemene verordening gegevensbescherming (AVG).

## 1. Rollen

1.1 De Klant is verwerkingsverantwoordelijke voor de persoonsgegevens in de Klantgegevens. JeffOps is verwerker.

1.2 Is de Klant zelf verwerker voor een andere partij, dan is JeffOps zijn subverwerker en zorgt de Klant dat zijn instructies door die
partij zijn toegestaan.

1.3 JeffOps is verwerkingsverantwoordelijke, en geen verwerker, voor de contact- en factuurgegevens van de contactpersonen van de Klant
(artikel 15.4 van de Dienstverleningsovereenkomst), voor het eigen logboek van handelingen door beheer en support van JeffOps, en voor de
verwijderverklaring.

1.4 **Configuratie-inhoud in APIState.** De configuraties die APIState uitleest en bewaart als momentopnamen, Baselines en historie, kunnen
namen, gebruikersnamen en e-mailadressen bevatten (bijvoorbeeld personen die in een beleidsregel of groep staan, of de persoon die een
onderdeel wijzigde). Deze inhoud komt uit de eigen systemen van de Klant en de Klant is er verwerkingsverantwoordelijke voor. JeffOps wist
haar per Organisatie en per Koppeling, niet per persoon binnen een momentopname (artikel 10.3).

## 2. Onderwerp, aard, doel en duur

2.1 **Onderwerp:** het leveren van de Dienst: WebScan, MailTrust, APIState en het platform eromheen (inloggen, rollen, meldingen, audit,
facturering, export en verwijdering).

2.2 **Aard:** verzamelen, opslaan, vergelijken, analyseren, tonen, als melding versturen, exporteren en verwijderen van gegevens; bij
APIState ook het uitlezen van configuratie uit, en op instructie van de Klant het schrijven van configuratie in, de systemen van de Klant.

2.3 **Doel:** alleen het leveren, beveiligen en ondersteunen van de Dienst voor de Klant, en voor zover de wet dat vereist.

2.4 **Duur:** zolang de Dienstverleningsovereenkomst loopt, en daarna tot de gegevens volgens artikel 12 zijn verwijderd.

## 3. Persoonsgegevens en betrokkenen

3.1 De categorieën staan in Bijlage 1. De Klant bepaalt wat hij in de Dienst plaatst en plaatst er geen bijzondere persoonsgegevens
(artikel 9 AVG) of strafrechtelijke gegevens in.

## 4. Instructies

4.1 JeffOps verwerkt persoonsgegevens alleen op gedocumenteerde instructie van de Klant. De Dienstverleningsovereenkomst, deze
Verwerkersovereenkomst en de instellingen en handelingen van de Klant in de Dienst (zoals een website toevoegen, een Baseline bevestigen,
automatisch herstel aanzetten of een herstel starten) zijn die instructies.

4.2 JeffOps mag persoonsgegevens alleen anders verwerken als het recht van de EU of Nederland dat verplicht. JeffOps meldt dat dan eerst aan
de Klant, tenzij dat recht dat verbiedt.

4.3 JeffOps meldt het de Klant als zij meent dat een instructie in strijd is met de AVG of ander gegevensbeschermingsrecht.

## 5. Geheimhouding

5.1 JeffOps laat alleen personen die dat voor hun werk nodig hebben persoonsgegevens verwerken, en alleen voor zover nodig. Zij zijn tot
geheimhouding verplicht.

## 6. Beveiliging

6.1 JeffOps neemt de technische en organisatorische maatregelen uit Bijlage 2. Zij mag die verbeteren, maar verlaagt het totale
beschermingsniveau niet.

## 7. Toegangsgegevens en schrijven in de systemen van de Klant (APIState)

7.1 Toegangsgegevens worden versleuteld met een aparte sleutel per Toegangsgegeven, beschermd door een sleutel in een hardware security
module (HSM). Alleen de afgeschermde verwerkingsdienst van APIState, die geen openbaar aanspreekpunt heeft, kan ze ontsleutelen. Ze worden
nooit getoond, geëxporteerd, gelogd of opgenomen in een exitpakket, en kunnen alleen worden vervangen of vernietigd.

7.2 Een Toegangsgegeven wordt direct vernietigd als de Koppeling wordt verwijderd of de Organisatie SeQontrol verlaat. Het blijft,
versleuteld, in databaseback-ups staan tot die verlopen: na 7 dagen kunnen ze niet meer worden teruggezet en binnen 14 dagen zijn de back-upbestanden verwijderd.

7.3 APIState schrijft alleen in de systemen van de Klant zoals artikel 7.4 van de Dienstverleningsovereenkomst beschrijft: bij een
Koppeling waarop de Klant automatisch herstel heeft aangezet, of bij een herstel dat de Klant start, en alleen om terug te gaan naar een
Baseline die de Klant heeft bevestigd. Elke schrijfactie wordt vastgelegd met de Koppeling, het onderdeel en wie of wat haar startte.

7.4 Voor Microsoft 365 worden lees- en schrijfrechten alleen verleend doordat een beheerder van de Microsoft Entra ID van de Klant
toestemming geeft aan de applicaties van SeQontrol. De Klant kan die toestemming altijd intrekken.

7.5 Velden die APIState als geheim herkent (zoals wachtwoorden, geheimen, tokens en sleutels) worden alleen als hash bewaard en nooit
getoond.

7.6 De inhoud van de systemen van de Klant wordt niet naar een AI-model gestuurd.

## 8. Subverwerkers

8.1 De Klant geeft JeffOps algemene toestemming om subverwerkers in te schakelen. De actuele lijst staat in de SeQontrol-lijst van
subverwerkers.

8.2 JeffOps legt elke subverwerker verplichtingen op over gegevensbescherming die ten minste even beschermend zijn als deze
Verwerkersovereenkomst. JeffOps blijft tegenover de Klant verantwoordelijk voor haar subverwerkers.

8.3 JeffOps meldt per e-mail aan de Tenantbeheerders, ten minste 30 dagen vooraf, dat zij een subverwerker toevoegt of vervangt.

8.4 De Klant kan binnen die termijn bezwaar maken op redelijke gronden die over gegevensbescherming gaan. Partijen bespreken het bezwaar dan
te goeder trouw. Komen zij er niet uit, dan kan de Klant de Dienstverleningsovereenkomst zonder kosten beëindigen voordat de wijziging
ingaat, en betaalt JeffOps de betaalde bedragen voor de periode na het einde terug.

8.5 In een noodgeval, bijvoorbeeld als een subverwerker plotseling stopt, mag JeffOps die op kortere termijn vervangen. Zij meldt dat dan
direct aan de Klant en artikel 8.4 geldt vanaf dat moment.

## 9. Doorgifte buiten de EER

9.1 JeffOps slaat Klantgegevens op in de Europese Unie, in de Azure-regio Sweden Central van Microsoft.

9.2 Sommige subverwerkers, of hun eigen subverwerkers, kunnen persoonsgegevens benaderen van buiten de Europese Economische Ruimte,
bijvoorbeeld voor support of betalingsverwerking. JeffOps staat zo'n doorgifte alleen toe met een geldige waarborg uit hoofdstuk V van de
AVG, zoals een adequaatheidsbesluit (waaronder het EU-VS-gegevensprivacykader voor gecertificeerde bedrijven) of de
modelcontractbepalingen van de Europese Commissie. De lijst van subverwerkers noemt per subverwerker de waarborg.

## 10. Bijstand

10.1 **Verzoeken van betrokkenen.** Met de Dienst kan de Klant de meeste verzoeken zelf afhandelen: Gebruikers kunnen hun eigen
persoonsgegevens exporteren, en Tenantbeheerders kunnen de gegevens van de Organisatie exporteren en personen verwijderen. JeffOps helpt op
verzoek bij andere verzoeken, en stuurt een verzoek dat zij rechtstreeks ontvangt door naar de Klant, zonder het zelf te beantwoorden.

10.2 **Wissen van een persoon.** Als een persoon wordt gewist, verwijdert of pseudonimiseert de Dienst zijn account en zijn eigen
handelingen in de producten. Gegevens die de Klant als bewijs nodig heeft, zoals auditregels en opgegeven redenen voor het accepteren van
een wijziging, houden de gebeurtenis maar noemen de persoon niet meer.

10.3 **Inhoud in APIState.** Persoonsgegevens in configuratie-inhoud (artikel 1.4) worden gewist met de Koppeling of Organisatie, niet
apart per persoon. Om een persoon eruit te verwijderen, past de Klant de configuratie in zijn eigen systeem aan; daarna verdwijnen de
gegevens van die persoon uit de historie als hun bewaartermijn eindigt.

10.4 **Overige bijstand.** JeffOps geeft de Klant redelijke hulp bij beveiliging, meldingen van datalekken, gegevensbeschermingseffectbeoordelingen
en voorafgaande raadpleging van een toezichthouder, voor zover die de Dienst betreffen en rekening houdend met de informatie waarover
JeffOps beschikt. Voor hulp die verder gaat dan wat de Dienst zelf biedt, mag JeffOps redelijke kosten rekenen, na dat vooraf te melden.

## 11. Inbreuken in verband met persoonsgegevens

11.1 JeffOps meldt de Klant zonder onredelijke vertraging, en in elk geval binnen 48 uur, nadat zij kennis heeft gekregen van een inbreuk
in verband met persoonsgegevens die Klantgegevens raakt.

11.2 De melding vermeldt, voor zover bekend: wat er is gebeurd, de categorieën en het geschatte aantal betrokkenen en gegevens, de
waarschijnlijke gevolgen, de genomen of voorgestelde maatregelen en een contactpersoon. JeffOps vult de informatie aan zodra die
beschikbaar komt.

11.3 JeffOps neemt redelijke maatregelen om de inbreuk in te dammen en de gevolgen te beperken. De Klant beslist of hij de toezichthouder en
betrokkenen informeert. JeffOps doet dat niet namens de Klant, tenzij de Klant daarom vraagt of de wet dat vereist.

## 12. Bewaren, teruggeven en verwijderen

12.1 Tijdens de looptijd worden persoonsgegevens bewaard gedurende de termijnen in Bijlage 1; daarna verwijdert de Dienst ze automatisch.

12.2 Bij het einde van de Dienstverleningsovereenkomst kan de Klant het exitpakket downloaden en kunnen Gebruikers hun eigen gegevens
exporteren, zoals artikel 16 van de Dienstverleningsovereenkomst beschrijft. Toegangsgegevens worden niet teruggegeven.

12.3 Na de periode van 30 dagen 'verwijdering gepland' verwijdert JeffOps alle Klantgegevens, tenzij het recht van de EU of Nederland
verplicht iets te bewaren (zoals facturen), en geeft zij een ondertekende verwijderverklaring af.

12.4 Verwijderde gegevens blijven in databaseback-ups staan tot die verlopen: na 7 dagen kunnen ze niet meer worden teruggezet en binnen 14 dagen zijn de back-upbestanden verwijderd. Back-ups worden alleen gebruikt
om de Dienst na een storing te herstellen; gegevens die uit een back-up terugkomen maar verwijderd hadden moeten zijn, worden opnieuw
verwijderd.

## 13. Audits

13.1 JeffOps stelt de Klant de informatie ter beschikking die nodig is om naleving van artikel 28 AVG aan te tonen, zoals een beschrijving
van haar maatregelen, deze Verwerkersovereenkomst, de lijst van subverwerkers en antwoorden op redelijke schriftelijke vragen.

13.2 Is die informatie niet voldoende, of vraagt een toezichthouder erom, dan mag de Klant ten hoogste eenmaal per jaar een audit laten
doen door een onafhankelijke auditor die tot geheimhouding is verplicht. De Klant meldt dat ten minste 30 dagen vooraf en draagt zijn eigen
kosten. De audit vindt plaats tijdens kantooruren, verstoort de Dienst en andere klanten niet, en geeft geen toegang tot gegevens van
andere klanten of tot Toegangsgegevens.

13.3 JeffOps claimt geen certificering van de Dienst.

## 14. Partners en support

14.1 Een Partner treedt in de Organisatie van de Klant alleen op met de toegang die de Klant heeft goedgekeurd (artikel 6 van de
Dienstverleningsovereenkomst). De Partner wordt door de Klant ingeschakeld of handelt voor de Klant; zij is geen subverwerker van JeffOps.
De Klant is verantwoordelijk voor zijn eigen afspraken met de Partner.

14.2 De support van JeffOps komt alleen in een Organisatie met toestemming van een Tenantbeheerder en binnen die toestemming, behalve waar
artikel 4.2 of artikel 4.5 van de Dienstverleningsovereenkomst van toepassing is. Elke toegang wordt vastgelegd in het auditlog van de
Organisatie.

## 15. Aansprakelijkheid

15.1 De aansprakelijkheid van elke partij onder deze Verwerkersovereenkomst valt onder de beperkingen van artikel 20 van de
Dienstverleningsovereenkomst, voor zover de AVG dat toestaat.

## 16. Looptijd en rangorde

16.1 Deze Verwerkersovereenkomst geldt zolang JeffOps persoonsgegevens voor de Klant verwerkt.

16.2 Voor de verwerking van persoonsgegevens gaat deze Verwerkersovereenkomst voor op de Dienstverleningsovereenkomst.

---

## Bijlage 1: Persoonsgegevens, betrokkenen en bewaartermijnen

**Betrokkenen:** Gebruikers en beheerders van de Klant; personen in de directory van de Klant die een rol in SeQontrol krijgen; personen
die voorkomen in configuraties van systemen van de Klant of in de e-mailrapporten en meldingen die de Dienst verwerkt; de factuurcontactpersoon
van de Klant.

| Onderdeel | Persoonsgegevens | Bewaard |
|---|---|---|
| Accounts en toegang | Naam, e-mailadres of user principal name, objectidentificatie in Microsoft Entra, rollen; voor gebruikers en groepen met een rol: naam, e-mailadres, groepslidmaatschap bij de laatste controle | Zolang de persoon of toewijzing bestaat; een persoon die uit de directory is verwijderd 30 dagen daarna; sessies 30 dagen na laatste gebruik |
| Auditlog | Wie wat wanneer deed in de Organisatie, via een interne persoonssleutel | 2 jaar; na wissen wordt de persoon niet meer genoemd |
| Verzegelde documenten (als de Klant die gebruikt) | Inhoud die de Klant verzegelt | De termijn die de Klant kiest (1 tot 7 jaar); kan voor het einde daarvan niet worden gewijzigd of verwijderd |
| Meldingen | Namen en e-mailadressen in meldingsteksten en -gegevens; adressen van ontvangers | Meldingen in de app 90 dagen na lezen, ten hoogste 13 maanden; webhookafleveringen en het afleverlog 30 dagen |
| WebScan | Websiteadressen en resultaten van controles van openbare websites; wie ze toevoegde | Scanhistorie 365 dagen |
| MailTrust | Domeinnamen; DMARC-totaalrapporten en TLS-rapporten (IP-adressen van verzendende servers, envelop- en headerdomeinen, rapporterende organisaties); wie ze toevoegde | Rapporten en domeinhistorie 365 dagen |
| MailTrust forensische rapporten (alleen als per domein aangezet) | Geschoond bewaard: domein, tijdstip, authenticatieresultaten; geen adressen, onderwerpen of berichtinhoud | 30 dagen |
| MailTrust rapportenmailbox | Binnenkomende rapport-e-mails | Verwerkte mail 365 dagen; mail in quarantaine 30 dagen |
| APIState | Handelingen van Gebruikers (wie koppelde, toestemming gaf, bevestigde, met reden accepteerde, herstelde); configuratie-inhoud met namen, gebruikersnamen en e-mailadressen; wie een onderdeel wijzigde, zoals het systeem van de Klant dat meldt; de Entra-beheerder die toestemming gaf | Historie, momentopnamen en wijzigingen 13 maanden (de laatste momentopname zolang de Koppeling bestaat); een verwijderde Koppeling 30 dagen |
| APIState Toegangsgegevens | Toegangsgegevens (kunnen aan een persoon gekoppeld zijn, zoals gebruikersnaam en wachtwoord) | Tot vervanging of vernietiging; in back-ups uiterlijk 14 dagen daarna (7 dagen terug te zetten) |
| Facturering | Naam, e-mailadres, adres en btw-nummer van de factuurcontactpersoon; factuurverwijzingen | Facturen 7 jaar (fiscale bewaarplicht); betaalgegevens liggen alleen bij Stripe, nooit bij JeffOps |
| Technische logboeken | Technische kenmerken, geen inhoud | 30 dagen |
| Databaseback-ups | Kopieën van al het bovenstaande (herstel naar een tijdstip) | 7 dagen terug te zetten; bestanden binnen 14 dagen verwijderd |

## Bijlage 2: Technische en organisatorische maatregelen

1. **Hosting in de EU.** Klantgegevens staan in Microsoft Azure, regio Sweden Central. Back-ups blijven in dezelfde regio.
2. **Versleuteling.** Alle verbindingen gebruiken TLS. Databases en opslag zijn versleuteld in rust.
3. **Toegangsgegevens.** Elk Toegangsgegeven van APIState is versleuteld met een eigen AES-256-sleutel, die is ingepakt door een RSA-sleutel
   in een hardware security module in een aparte premium sleutelkluis. Het deel van APIState dat aan internet hangt, kan inpakken maar niet
   uitpakken; alleen de afgeschermde verwerkingsdienst kan uitpakken. Toegang tot Microsoft 365 gebruikt certificaten waarvan de
   privésleutels niet uit de kluis kunnen worden geëxporteerd.
4. **Scheiding tussen klanten.** De gegevens van elke Organisatie zijn gescheiden door beveiliging op rijniveau in de database, op elke
   tabel die ze bevat, naast controles in de applicatie.
5. **Toegangsbeheer.** Gebruikers loggen in via Microsoft Entra ID met de eigen accounts van de Klant. Toegang op basis van rollen binnen de
   Organisatie. Bevoorrechte en onomkeerbare handelingen vragen meervoudige authenticatie of een nieuwe extra bevestiging. Partners handelen
   alleen binnen de toegang die de Klant heeft goedgekeurd.
6. **Minimale rechten.** Elke dienst heeft een eigen identiteit en een eigen database en kan alleen bereiken wat zij nodig heeft.
   Microsoft 365-rechten zijn verdeeld over een leesapplicatie en een herstelapplicatie die alleen de rechten vraagt voor wat zij herstelt.
7. **Netwerk.** Databases, sleutelkluizen, opslag en cache zijn alleen bereikbaar via privé-eindpunten. APIState benadert de systemen van
   de Klant vanaf één vast uitgaand IP-adres en weigert privé- en interne adressen.
8. **Audit.** Handelingen in een Organisatie worden vastgelegd in een auditlog waaraan alleen kan worden toegevoegd, waarvan de
   integriteit wordt gecontroleerd tegen ankers in opslag die niet kunnen worden gewijzigd of verwijderd. Toegang tot sleutelkluizen en
   wijzigingen van databaserechten worden gelogd.
9. **Supporttoegang.** Medewerkers van JeffOps komen alleen in een Organisatie met toestemming van een Tenantbeheerder, alleen-lezen tenzij
   de toestemming meer toelaat, en elk verzoek wordt gelogd.
10. **Geheimen.** Geheimen staan alleen in sleutelkluizen, nooit in code, logboeken of tests.
11. **Waarborgen bij schrijven (APIState).** Automatisch herstel standaard uit; voorbeeld vooraf bij een herstel door een persoon; pauze
    na drie herstelacties van een onderdeel binnen 24 uur; een pauzeknop per Koppeling; een noodstop voor alle schrijfacties.
12. **Weerbaarheid.** Databaseback-ups met herstel naar een tijdstip binnen 7 dagen; de sleutelkluis met Toegangsgegevens heeft bescherming tegen
    definitief wissen.
13. **Bewaren en verwijderen.** Automatische verwijdertaken handhaven de termijnen uit Bijlage 1. Het verwijderen van een Organisatie levert
    een ondertekende verwijderverklaring op.
14. **Ontwikkeling.** Wijzigingen worden automatisch getest en beoordeeld voor ze live gaan, met beveiligingsbeoordelingen van gevoelige
    wijzigingen.
