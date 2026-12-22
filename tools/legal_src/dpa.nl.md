# SeQontrol Verwerkersovereenkomst

Versie 1.3, 22 december 2026

Deze Verwerkersovereenkomst maakt deel uit van de SeQontrol Dienstverleningsovereenkomst tussen JeffOps, een eenmanszaak ingeschreven bij de
Kamer van Koophandel onder nummer 99353946, Hermesburg 29, 3437 HG Nieuwegein, Nederland, en de Klant. Begrippen die daar zijn
omschreven, hebben hier dezelfde betekenis. Zij voldoet aan artikel 28 van de Algemene verordening gegevensbescherming (AVG).

## 1. Rollen

1.1 De Klant is verwerkingsverantwoordelijke voor de persoonsgegevens in de Klantgegevens. JeffOps is verwerker.

1.2 Is de Klant zelf verwerker voor een andere partij, dan is JeffOps zijn subverwerker en zorgt de Klant dat zijn instructies door die
partij zijn toegestaan.

1.3 JeffOps is verwerkingsverantwoordelijke, en geen verwerker, voor de contact- en factuurgegevens van de contactpersonen van de Klant
(artikel 15.4 van de Dienstverleningsovereenkomst), voor het eigen logboek van handelingen door beheer en support van JeffOps, voor de
vastlegging van wie de Dienstverleningsovereenkomst namens de Klant aanvaardde (na verwijdering van de Organisatie bewaard bij de
verwijderverklaring, zie artikel 6.6 van de Privacyverklaring), voor de verwijderverklaring, en voor de vastlegging van de controles van buitenaf die een Partner heeft laten uitvoeren (artikel 6.10 van de Dienstverleningsovereenkomst).

1.4 **Configuratie-inhoud in APIState.** De configuraties die APIState uitleest en bewaart als momentopnamen, Baselines en historie, kunnen
namen, gebruikersnamen en e-mailadressen bevatten (bijvoorbeeld personen die in een beleidsregel of groep staan, of de persoon die een
onderdeel wijzigde). Deze inhoud komt uit de eigen systemen van de Klant en de Klant is er verwerkingsverantwoordelijke voor. JeffOps wist
haar per Organisatie en per Koppeling, niet per persoon binnen een momentopname (artikel 10.3).

1.5 **Scaninhoud in SecurityPortal.** De Microsoft 365-instellingen die SecurityPortal uitleest en bewaart als scanresultaten en bewijs,
kunnen gebruikers, gasten, beheerders, groepen en applicaties uit de directory van de Klant noemen, met weergavenaam en
directory-identificatie. Deze inhoud komt uit de eigen systemen van de Klant en de Klant is er verwerkingsverantwoordelijke voor. JeffOps
wist haar met haar scan, met de koppeling van SecurityPortal (artikel 7.8) of met de Organisatie, niet per persoon binnen een scan
(artikel 10.3).

1.6 **Inhoud in ShareCare.** De gegevens die ShareCare bewaart over hoe de Microsoft 365 van de Klant is gedeeld (Bijlage 1, ShareCare), bevatten
directory-identificaties van de personen die eigenaar zijn van wat is gedeeld of het ontvangen, met een sleutel berekende vingerafdrukken van
e-mailadressen van ontvangers buiten de organisatie, en domeinnamen buiten de organisatie. Deze inhoud komt uit de eigen systemen van de Klant en de
Klant is er verwerkingsverantwoordelijke voor. JeffOps wist haar met de scan die haar niet meer vindt, met haar bron (artikel 7.13), met de
koppeling van ShareCare (artikel 7.12) of met de Organisatie, niet per persoon (artikel 10.3).

1.7 **Inhoud in Incarta.** De Conditional Access-instellingen die Incarta uitleest en bewaart als momentopnamen (Bijlage 1, Incarta), bevatten de
weergavenaam en de user principal name van de gebruikers in de directory van de Klant, de directory-identificaties van de leden en eigenaren van
groepen, roltoewijzingen, en de applicaties, apparaten en licentiegegevens waarnaar die instellingen verwijzen. Heeft de tenant Microsoft Entra ID P2,
dan bevat Incarta ook het risiconiveau van een gebruiker, alleen met directory-identificatie. In tegenstelling tot SecurityPortal, dat per controle
hoogstens 50 betrokken personen bewaart, bewaart Incarta dit voor alle gebruikers in de directory van de Klant. Deze inhoud komt uit de eigen systemen
van de Klant en de Klant is er verwerkingsverantwoordelijke voor. JeffOps wist haar als de momentopname het einde van haar bewaartermijn bereikt, met
de koppeling van Incarta (artikel 7.16) of met de Organisatie, niet per persoon binnen een momentopname (artikel 10.3).

## 2. Onderwerp, aard, doel en duur

2.1 **Onderwerp:** het leveren van de Dienst: WebScan, MailTrust, APIState, SecurityPortal, ShareCare, Incarta en het platform eromheen
(inloggen, rollen, meldingen, koppelingen met ticketsystemen, partners, audit, facturering, export en verwijdering).

2.2 **Aard:** verzamelen, opslaan, vergelijken, analyseren, tonen, als melding versturen, exporteren en verwijderen van gegevens; bij APIState ook het uitlezen van
configuratie uit, en op instructie van de Klant het schrijven van configuratie in, de systemen van de Klant; bij SecurityPortal het uitlezen van instellingen van de
Microsoft 365 van de Klant zonder ze te wijzigen; bij ShareCare het uitlezen van hoe de Microsoft 365 van de Klant is gedeeld (artikel 7.11), zonder die te
wijzigen, het vastleggen van wat het vindt als identificaties en codes in plaats van namen, en, als de Klant dat heeft goedgekeurd, het lezen van de gebeurtenissen
over delen en rechten in het auditlogboek van de Klant om te zien wat sinds de vorige scan is veranderd (artikel 7.14); bij Incarta het uitlezen van de Conditional
Access-configuratie van de Microsoft 365 van de Klant, en van de directory-objecten waarnaar die verwijst, zonder die te wijzigen (artikel 7.15), het bewaren ervan
als momentopnamen en het beoordelen van aanmeldscenario's aan de hand van een momentopname; het opzoeken van het logo van de Organisatie in openbare bronnen
(artikel 7.10); het versturen van bevindingen naar de ticketsystemen en andere ontvangers die de Klant kiest (artikel 8.6); en het per e-mail versturen van
rapporten van een Partner over de Klant (artikel 14.5).

2.3 **Doel:** alleen het leveren, beveiligen en ondersteunen van de Dienst voor de Klant, en voor zover de wet dat vereist.

2.4 **Duur:** zolang de Dienstverleningsovereenkomst loopt, en daarna tot de gegevens volgens artikel 12 zijn verwijderd.

## 3. Persoonsgegevens en betrokkenen

3.1 De categorieën staan in Bijlage 1. De Klant bepaalt wat hij in de Dienst plaatst en plaatst er geen bijzondere persoonsgegevens
(artikel 9 AVG) of strafrechtelijke gegevens in.

## 4. Instructies

4.1 JeffOps verwerkt persoonsgegevens alleen op gedocumenteerde instructie van de Klant. De Dienstverleningsovereenkomst, deze Verwerkersovereenkomst en de instellingen en handelingen van
de Klant in de Dienst (zoals een website toevoegen, een Baseline bevestigen, automatisch herstel aanzetten, een herstel starten, SecurityPortal, ShareCare of Incarta koppelen, een scan van
ShareCare starten, de optionele aanmeldtellingen of directory-auditgebeurtenissen van Incarta aanzetten, een bron van ShareCare aan- of uitzetten, een bron instellen of de optionele
rechten van ShareCare voor het auditlogboek goedkeuren, een Partner namen laten zien in ShareCare, een ticketsysteem koppelen, of het ticketsysteem van een Partner bevindingen laten
ontvangen) zijn die instructies.

4.2 JeffOps mag persoonsgegevens alleen anders verwerken als het recht van de EU of Nederland dat verplicht. JeffOps meldt dat dan eerst aan
de Klant, tenzij dat recht dat verbiedt.

4.3 JeffOps meldt het de Klant als zij meent dat een instructie in strijd is met de AVG of ander gegevensbeschermingsrecht.

## 5. Geheimhouding

5.1 JeffOps laat alleen personen die dat voor hun werk nodig hebben persoonsgegevens verwerken, en alleen voor zover nodig. Zij zijn tot
geheimhouding verplicht.

## 6. Beveiliging

6.1 JeffOps neemt de technische en organisatorische maatregelen uit Bijlage 2. Zij mag die verbeteren, maar verlaagt het totale
beschermingsniveau niet.

## 7. Toegangsgegevens en toegang tot de systemen van de Klant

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

7.7 **SecurityPortal leest alleen.** SecurityPortal leest de instellingen van de Microsoft 365 van de Klant met een eigen applicatie van
SeQontrol, los van de applicaties van APIState, en alleen nadat een beheerder van de Microsoft Entra ID van de Klant daar toestemming voor
heeft gegeven. Het vraagt alleen leesrechten, die in de Dienst worden vermeld, en schrijft nooit in de systemen van de Klant. Het meldt zich
aan met een certificaat van SeQontrol waarvan de privésleutel in een sleutelkluis blijft; het bewaart geen Toegangsgegeven van de Klant.

7.8 **Einde van de koppeling van SecurityPortal.** Als een Tenantbeheerder SecurityPortal ontkoppelt, stopt het scannen en worden de
gegevens van SecurityPortal van de Organisatie direct verwijderd. Wordt de toestemming in plaats daarvan ingetrokken in de Microsoft Entra
ID van de Klant, dan stopt het scannen direct en worden de gegevens 30 dagen bewaard, zodat de Klant opnieuw kan koppelen zonder zijn
historie te verliezen; na die 30 dagen worden ze verwijderd, tenzij SecurityPortal in de tussentijd opnieuw is gekoppeld.

7.9 **Ticketsystemen.** Om een ticketsysteem (TOPdesk) te koppelen, geeft de Klant of zijn Partner het adres, de inlognaam van een account
in dat systeem en een applicatiewachtwoord. Het wachtwoord staat alleen in een sleutelkluis: het wordt nooit getoond, gelogd of opgenomen
in een export of exitpakket, en wordt direct verwijderd als de koppeling wordt verwijderd. In dat systeem maakt SeQontrol alleen tickets
over zijn eigen bevindingen aan, werkt die bij en leest hun status terug.

7.10 **Logo van de Organisatie.** SeQontrol zoekt het logo van de Organisatie als de Organisatie wordt aangemaakt, als een Partner haar
aanmaakt en als een Tenantbeheerder om een nieuwe zoekopdracht vraagt. Het gebruikt alleen een domeinnaam: het domein van het
e-mailadres van wie zich aanmeldde, of het domein dat de Partner of de Tenantbeheerder invulde. Openbare e-maildomeinen worden nooit
doorzocht. Om het logo te vinden stuurt JeffOps (a) naar de openbare aanmeldservice van Microsoft, zonder in te loggen, het domein en een
verzonnen gebruikersnaam op dat domein, nooit het adres van een echte persoon, en (b) naar de eigen openbare website van de Organisatie de
verzoeken van een gewone bezoeker om de startpagina, de robots.txt en enkele afbeeldingsbestanden. Het stuurt niets anders over de Klant of
zijn Gebruikers en gebruikt geen logodienst van een derde. Wat wordt gevonden, wordt alleen als voorstel opgeslagen en staat in geen enkel
document totdat een Tenantbeheerder het accepteert; een Tenantbeheerder kan ook een logo uploaden, het voorstel afwijzen of het logo
verwijderen. Het aanmaken van de Organisatie door de Klant en de handelingen van zijn Tenantbeheerders en Partner zijn de instructie voor
deze zoekopdracht (artikel 4.1). De aanmeldservice van Microsoft en de website van de Klant ontvangen alleen wat hier is beschreven en
verwerken geen Klantgegevens namens JeffOps; zij zijn geen subverwerkers (vergelijk artikel 8.6).

7.11 **ShareCare leest alleen.** ShareCare leest de Microsoft 365 van de Klant met een eigen applicatie van SeQontrol, los van de applicaties van
APIState en SecurityPortal, en alleen nadat een beheerder van de Microsoft Entra ID van de Klant daar toestemming voor heeft gegeven. Het vraagt
alleen leesrechten, die in de Dienst worden vermeld. Daarmee leest het wat is gedeeld en met wie: de identificaties, rechten en gevoeligheidslabels
van gedeelde items; de leden van teams en kanalen; de rechten van applicaties; de doorstuuracties van inboxregels; de rechten op hoofdagenda's; en
de gebruikers, groepen en domeinen van de directory. Het leest geen inhoud van bestanden, e-mail, chats of agenda-afspraken. Waar de Klant ze heeft
ingesteld (artikel 7.13), leest het op dezelfde manier het delen in Power BI en Power Apps, via de beheerkoppelvlakken van Microsoft die alleen
lezen. De rechten die Microsoft hiervoor biedt, laten meer toe dan dit gebruik; ShareCare gebruikt ze alleen zoals hier beschreven. Het wijzigt
niets in de systemen van de Klant; het enige wat het Microsoft laat aanmaken, zijn zoekopdrachten in het auditlogboek van de Klant (artikel 7.14)
en metagegevensscans van Power BI, die Microsoft volgens zijn eigen regels bewaart. Het meldt zich aan met een certificaat van SeQontrol waarvan de
privésleutel in een sleutelkluis blijft; het bewaart geen Toegangsgegeven van de Klant. De namen van personen, bestanden, sites, werkruimten, apps
en labels die de Dienst toont, worden voor de getoonde pagina live bij Microsoft opgehaald, ten hoogste 5 minuten in het geheugen gehouden en niet
bewaard.

7.12 **Einde van de koppeling van ShareCare.** Als een Tenantbeheerder ShareCare ontkoppelt, stopt het scannen en worden de gegevens van ShareCare
van de Organisatie direct verwijderd. Wordt de toestemming in plaats daarvan ingetrokken in de Microsoft Entra ID van de Klant, dan stopt het
scannen direct en worden de gegevens 30 dagen bewaard, zodat de Klant opnieuw kan koppelen zonder zijn historie te verliezen; na die 30 dagen
worden ze verwijderd, tenzij ShareCare in de tussentijd opnieuw is gekoppeld. Weigert Microsoft de toegang van ShareCare zonder dat de toestemming
is ingetrokken, dan stopt het scannen en worden de gegevens verwijderd 30 dagen nadat ShareCare dat merkte, tenzij de toegang in de tussentijd weer
werkt.

7.13 **Bronnen van ShareCare.** ShareCare leest altijd het delen in SharePoint en OneDrive. Waar de Dienst ze de Klant aanbiedt, leest het ook
Teams, gedeelde kanalen, rechten van applicaties, doorstuurregels in inboxen en het delen van agenda's, en, zodra de Klant ze in zijn eigen tenant
heeft ingesteld, Power BI en Power Apps. Een ShareCare-beheerder van de Klant kan elke bron behalve SharePoint en OneDrive uitzetten; de gegevens
ervan worden dan verwijderd. Een bron die de Dienst de Klant niet aanbiedt, of die is uitgezet of niet is ingesteld, wordt niet gelezen.

7.14 **ShareCare en het auditlogboek (optioneel).** Als een beheerder van de Microsoft Entra ID van de Klant de twee optionele leesrechten van
ShareCare voor het auditlogboek van SharePoint en OneDrive goedkeurt, leest ShareCare de gebeurtenissen over delen en rechten die daarin zijn
vastgelegd, om te zien welke bibliotheken sinds de vorige scan zijn veranderd en alleen die opnieuw te lezen; elke bibliotheek wordt nog steeds ten
minste elke 30 dagen volledig gelezen, en telkens als een Gebruiker om een volledige scan vraagt. Deze auditrecords noemen de persoon die handelde,
een IP-adres en het betreffende bestand. ShareCare brengt elk record bij ontvangst in het geheugen terug tot de identificaties van Microsoft, een
tijdstip en de naam van de handeling, en bewaart, logt of verstuurt niets anders ervan. Met hetzelfde doel, en met het recht dat het al heeft, leest
het de regels in het auditlogboek van Microsoft Entra van de Klant die vastleggen dat het type van een gebruiker (lid of gast) is gewijzigd, en
bewaart het alleen of zo'n wijziging plaatsvond. De Klant kan de optionele rechten altijd intrekken in Microsoft Entra ID; ShareCare leest dan bij
elke scan alles.

7.15 **Incarta leest alleen.** Incarta leest de Conditional Access-configuratie van de Microsoft 365 van de Klant met een eigen applicatie van
SeQontrol, los van de applicaties van APIState, SecurityPortal en ShareCare, en alleen nadat een beheerder van de Microsoft Entra ID van de Klant daar
toestemming voor heeft gegeven. Het vraagt alleen leesrechten, die in de Dienst worden vermeld, en schrijft nooit in de systemen van de Klant. Daarmee
leest het Conditional Access-beleidsregels, benoemde locaties en authenticatiesterktes, en de gebruikers, groepen, rollen, applicaties, apparaten en
licentiegegevens waarnaar die verwijzen. Het leest geen inhoud van bestanden, e-mail, chats of agenda-afspraken. Het wijzigt niets in de tenant van de
Klant. Het meldt zich aan met een certificaat van SeQontrol waarvan de privésleutel in een sleutelkluis blijft; het bewaart geen Toegangsgegeven van
de Klant.

7.16 **Einde van de koppeling van Incarta.** Als een Tenantbeheerder Incarta ontkoppelt, of de toestemming wordt ingetrokken in de Microsoft Entra ID
van de Klant, stopt het lezen direct. De gegevens van Incarta van de Organisatie worden daarna hoogstens 30 dagen bewaard, zodat de Klant opnieuw kan
koppelen zonder zijn historie te verliezen; na die 30 dagen worden ze verwijderd, tenzij Incarta in de tussentijd opnieuw is gekoppeld.

7.17 **Optionele gegevens van Incarta.** Incarta leest aanmeldtellingen en directory-auditgebeurtenissen alleen als ze zijn aangezet. Van aanmeldingen
bewaart het dagelijkse tellingen per beleidsregel, applicatie en resultaat, en nooit een gebruiker, adres, plaats of apparaat. Van
directory-auditgebeurtenissen bewaart het, bij elke toevoeging, wijziging of verwijdering van een Conditional Access-beleidsregel, de beleidsregel,
het tijdstip, de handeling en de identificatie van wie handelde, en geen naam; de naam wordt getoond uit de directorykopie van de momentopname zolang
die bestaat. Het risiconiveau van een gebruiker wordt alleen gelezen als de tenant Microsoft Entra ID P2 heeft, en alleen met directory-identificatie
bewaard.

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

8.6 **Ontvangers die de Klant kiest.** Een ticketsysteem, een kanaal in Microsoft Teams of Slack, een webhook of een SIEM die de Klant
koppelt, of die zijn Partner koppelt binnen de toegang en toestemmingen die de Klant haar gaf, is een ontvanger die de Klant kiest, geen
subverwerker van JeffOps. JeffOps stuurt die alleen wat de Klant koos en is niet verantwoordelijk voor wat die ontvanger bewaart. Wat over
bevindingen wordt verstuurd:

- naar een ticketsysteem: per bevinding het product, de titel van de bevinding, waar zij over gaat (zoals een domein, een website of
  'Microsoft 365-tenant', nooit een persoon), de ernst, status en data, een beschrijving van wat er mis is en hoe het op te lossen, een link
  naar de bevinding in SeQontrol, bij een systeem van een Partner de naam van de Organisatie, en, als een bevinding als risico wordt
  geaccepteerd, de reden die een Gebruiker intypte en de einddatum;
- naar een kanaal in Teams of Slack: hetzelfde als naar een ticketsysteem;
- naar een webhook: hetzelfde, maar zonder de beschrijving en zonder de reden voor het accepteren van een risico.

De reden voor het accepteren van een risico heeft een beperkte lengte en mag geen e-mailadres bevatten. Gebruikers horen er geen
personen in te noemen.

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

10.3 **Inhoud in APIState, SecurityPortal, ShareCare en Incarta.** Persoonsgegevens in configuratie-inhoud (artikel 1.4) worden gewist met de
Koppeling of Organisatie, in scaninhoud van SecurityPortal (artikel 1.5) met de scan, de koppeling van SecurityPortal of de Organisatie, in
inhoud van ShareCare (artikel 1.6) met de scan die ze niet meer vindt, de bron, de koppeling van ShareCare of de Organisatie, en in inhoud van
Incarta (artikel 1.7) met de momentopname aan het einde van haar bewaartermijn, de koppeling van Incarta of de Organisatie; niet apart per
persoon. Om een persoon eruit te verwijderen, past de Klant de configuratie, het delen of de directory in zijn eigen systeem aan; daarna
verdwijnen de gegevens van die persoon uit de historie als hun bewaartermijn eindigt, uit de gegevens van ShareCare zodra de volgende volledige
scan ze niet meer vindt, en uit de momentopnamen van Incarta naarmate die het einde van hun bewaartermijn bereiken. Om een verzoek om inzage te
beantwoorden, kan een Gebruiker in ShareCare opzoeken wat met een e-mailadres is gedeeld.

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
exporteren, zoals artikel 16 van de Dienstverleningsovereenkomst beschrijft. Toegangsgegevens en de wachtwoorden van gekoppelde
ticketsystemen worden niet teruggegeven. Kopieën van profielfoto's zitten ook niet in het exitpakket: de originelen blijven in de eigen
Microsoft 365 van de Klant.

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
De Klant is verantwoordelijk voor zijn eigen afspraken met de Partner. Alleen de eigen beheerders van de Partner kunnen in de Organisatie
van de Klant handelen. In ShareCare zien een Partner en de support van JeffOps bevindingen, scores, redenen en domeinen buiten de organisatie, maar geen namen of
e-mailadressen van personen en geen namen, paden of links van bestanden, sites, werkruimten of apps. Een ShareCare-beheerder van de Klant kan de
namen van personen, van bestanden of beide openzetten voor de Partner (beide staan uit tot dat gebeurt), nooit voor de support. Een domein buiten
de organisatie kan een persoon aanwijzen als het een persoonlijk domein is.

14.2 De support van JeffOps komt alleen in een Organisatie met toestemming van een Tenantbeheerder en binnen die toestemming, behalve waar
artikel 4.2 of artikel 4.5 van de Dienstverleningsovereenkomst van toepassing is. Elke toegang wordt vastgelegd in het auditlog van de
Organisatie.

14.3 **Partnerverzoeken.** Een Partner kan vragen de Partner van de Klant te worden (artikel 6.9 van de Dienstverleningsovereenkomst) door
de partnercode van de Klant in te vullen of het e-mailadres van een van de Tenantbeheerders van de Klant. JeffOps gebruikt zo'n adres
alleen om de Organisaties te vinden waarin die persoon Tenantbeheerder is en om het verzoek aan hun Tenantbeheerders te tonen. Het adres
wordt niet bij het verzoek bewaard, en de Partner hoort nooit of een code of adres overeenkwam. Het verzoek toont de Tenantbeheerders de
naam van de Partner, de voorgestelde manier van betalen en het bericht van de Partner, en geeft de Partner geen toegang. Een verzoek waarop
geen antwoord komt, vervalt na 30 dagen. Een verzoek of relatie die is geëindigd, afgewezen of vervallen, wordt 2 jaar na het einde
bewaard en daarna verwijderd.

14.4 **Het ticketsysteem van een Partner.** Bevindingen van de Klant gaan alleen naar een ticketsysteem dat de Partner koppelt als een
Tenantbeheerder van de Klant dat voor dat product heeft toegestaan, en alleen zolang de toegang van de Partner actief is. Eindigt die
toegang, dan wordt er niets meer verstuurd.

14.5 **Rapporten van een Partner.** Als de Klant een Partner heeft goedgekeurd, mag de Partner de Dienst rapporten over de Klant laten
opstellen en per e-mail laten versturen (artikel 6.11 van de Dienstverleningsovereenkomst). De Klant geeft JeffOps de instructie ze te
versturen aan de daar gekozen ontvangers, totdat een Tenantbeheerder dat stopzet. De adressen zijn Klantgegevens, wie ze ook heeft
ingevuld. Een rapport bevat titels en aantallen van bevindingen en de toelichting van de Partner, niet de namen van de personen die een
bevinding betreft; de toelichting is tekst van de Partner. De pdf wordt gemaakt bij het downloaden of versturen en niet bewaard. Elke e-mail
heeft een afmeldlink; een afmelding wordt bewaard als een hash van het adres, zodat zij ook na het einde van de toegang van de Partner wordt
nageleefd. Elke verzending wordt met het adres vastgelegd in het verstrekkingenlog van de Klant, dat niet kan worden gewijzigd en wordt
bewaard zolang de Organisatie bestaat. Een verzoek van een ontvanger om inzage of wissing gaat naar de Klant; de Klant of de Partner kan het
adres van de eigen lijst verwijderen. De rapporten en hun cijfers zitten in het exitpakket.

## 15. Aansprakelijkheid

15.1 De aansprakelijkheid van elke partij onder deze Verwerkersovereenkomst valt onder de beperkingen van artikel 20 van de
Dienstverleningsovereenkomst, voor zover de AVG dat toestaat.

## 16. Looptijd en rangorde

16.1 Deze Verwerkersovereenkomst geldt zolang JeffOps persoonsgegevens voor de Klant verwerkt.

16.2 Voor de verwerking van persoonsgegevens gaat deze Verwerkersovereenkomst voor op de Dienstverleningsovereenkomst.

---

## Bijlage 1: Persoonsgegevens, betrokkenen en bewaartermijnen

**Betrokkenen:** Gebruikers en beheerders van de Klant; personen in de directory van de Klant die een rol in SeQontrol krijgen; personen die voorkomen in configuraties van systemen van de Klant, in de Microsoft 365-instellingen die SecurityPortal uitleest, in
de Conditional Access-configuratie die Incarta uitleest (de gebruikers en gasten in de directory van de Klant, en de leden en eigenaren van haar groepen), of in de e-mailrapporten en meldingen die de Dienst verwerkt; personen die eigenaar zijn van, ontvangen
of handelen met wat in de Microsoft 365 van de Klant is gedeeld, zoals ShareCare dat leest (medewerkers van de Klant, zijn gasten, en personen en organisaties buiten de Klant met wie hij deelt); beheerders van de Partner van de Klant die in de Organisatie
handelen of haar een verzoek sturen; de factuurcontactpersoon van de Klant; ontvangers van een rapport van een Partner, ook mensen zonder account.

| Onderdeel | Persoonsgegevens | Bewaard |
|---|---|---|
| Accounts en toegang | Naam, e-mailadres of user principal name, objectidentificatie in Microsoft Entra, rollen; voor gebruikers en groepen met een rol: naam, e-mailadres, groepslidmaatschap bij de laatste controle | Zolang de persoon of toewijzing bestaat; een persoon die uit de directory is verwijderd 30 dagen daarna; sessies 30 dagen na laatste gebruik |
| Profielfoto's | Een kopie (96×96) van de Microsoft 365-profielfoto van elke persoon die inlogt met een account uit de eigen directory van de Klant, gelezen met de toestemming van de directorykoppeling; alleen aan die persoon getoond. Foto's van andere personen die SecurityPortal toont bij het kiezen van een eigenaar, haalt de browser van de Gebruiker bij Microsoft op en worden niet bewaard | Zolang de persoon kan inloggen en de directory gekoppeld is, dagelijks ververst; verwijderd als de foto in Microsoft 365 wordt verwijderd, de nacht nadat de persoon niet meer kan inloggen, bij het wissen van de persoon, of als de directorykoppeling eindigt |
| Logo van de Organisatie | De logoafbeelding (PNG of JPEG, hoogstens 512 KiB, zonder metagegevens herschreven); waar en wanneer die is gevonden (Microsoft-aanmeldpagina of websiteadres) of dat een Tenantbeheerder haar uploadde; het doorzochte domein, afkomstig uit een e-mailadres of ingevuld, en het resultaat van de laatste zoekopdracht; wie het accepteerde of uploadde, met interne personensleutel. De verzonnen gebruikersnaam die naar Microsoft gaat, wordt niet bewaard | Zolang de Organisatie bestaat, ook in het exitpakket; een voorstel totdat een nieuwer voorstel het vervangt of het wordt afgewezen; een verwijderd logo wordt direct verwijderd; auditregels bevatten geen afbeelding (2 jaar, zie Auditlog) |
| Auditlog | Wie wat wanneer deed in de Organisatie, via een interne persoonssleutel | 2 jaar; na wissen wordt de persoon niet meer genoemd |
| Verzegelde documenten (als de Klant die gebruikt) | Inhoud die de Klant verzegelt | De termijn die de Klant kiest (1 tot 7 jaar); kan voor het einde daarvan niet worden gewijzigd of verwijderd |
| Meldingen | Namen en e-mailadressen in meldingsteksten en -gegevens; adressen van ontvangers | Meldingen in de app 90 dagen na lezen, ten hoogste 13 maanden; webhookafleveringen en het afleverlog 30 dagen |
| WebScan | Websiteadressen en resultaten van controles van openbare websites; wie ze toevoegde; redenen en opmerkingen die Gebruikers intypen bij het accepteren van een bevinding als risico | Scanhistorie 365 dagen; een verwijderde website kan 30 dagen worden teruggezet, daarna wordt zij verwijderd met haar bevindingen, redenen en opmerkingen |
| MailTrust | Domeinnamen; DMARC-totaalrapporten en TLS-rapporten (IP-adressen van verzendende servers, envelop- en headerdomeinen, rapporterende organisaties); wie ze toevoegde; redenen en opmerkingen die Gebruikers intypen bij het accepteren van een bevinding als risico | Rapporten en domeinhistorie 365 dagen; een verwijderd domein kan 30 dagen worden teruggezet, daarna wordt het verwijderd met zijn bevindingen, redenen en opmerkingen |
| MailTrust forensische rapporten (alleen als per domein aangezet) | Geschoond bewaard: domein, tijdstip, authenticatieresultaten; geen adressen, onderwerpen of berichtinhoud | 30 dagen |
| MailTrust rapportenmailbox | Binnenkomende rapport-e-mails | Verwerkte mail 365 dagen; mail in quarantaine 30 dagen |
| APIState | Handelingen van Gebruikers (wie koppelde, toestemming gaf, bevestigde, met reden accepteerde, herstelde); configuratie-inhoud met namen, gebruikersnamen en e-mailadressen; wie een onderdeel wijzigde, zoals het systeem van de Klant dat meldt; de Entra-beheerder die toestemming gaf; weergavenamen van gebruikers, groepen en applicaties, opgezocht in de directory van de Klant; wijzigingsgebeurtenissen voor de SIEM-feed van de Klant | Historie, momentopnamen, wijzigingen en wijzigingsgebeurtenissen 13 maanden (de laatste momentopname zolang de Koppeling bestaat); een verwijderde Koppeling 30 dagen |
| SecurityPortal | Instellingen van de Microsoft 365 van de Klant en de resultaten van elke controle; per controle ten hoogste 50 betrokken gebruikers, gasten, beheerders, groepen of applicaties met weergavenaam en directory-identificatie; eigenaren van controles (via een interne persoonssleutel), streefdata en notities; redenen en opmerkingen die Gebruikers intypen bij het accepteren van een bevinding als risico, en wie dat aanvroeg, goedkeurde of introk; het scanschema en wie het wijzigde | Scans: de laatste 100 per Organisatie en geen ouder dan 365 dagen (de laatste scan blijft altijd); bevindingen, eigenaren en geaccepteerde risico's zolang SecurityPortal gekoppeld blijft; alles direct verwijderd als een Tenantbeheerder SecurityPortal ontkoppelt, of 30 dagen nadat de toestemming in Microsoft Entra ID is ingetrokken, tenzij opnieuw gekoppeld (artikel 7.8) |
| ShareCare | Per deling en ontvanger: de bron; de identificaties van Microsoft van de site, de bibliotheek en het item, van de werkruimte en het item in Power BI, of van de omgeving en de app in Power Platform; hoe is gedeeld en het toegangsniveau; vervaldatum; de identificatie van het gevoeligheidslabel van het item en of het als gevoelig telt; of een gast inactief is; score, niveau en detectiecodes; eerst en laatst gezien; **de directory-identificatie van de eigenaar** (van een OneDrive, mailbox of agenda) **en van een ontvanger in de directory, of een met een sleutel berekende vingerafdruk van het adres van een ontvanger buiten de organisatie**; het domein buiten de organisatie; de identificatie van een app, een connector of een team van een andere organisatie; wat een Gebruiker besliste (open, gezien, geen risico), wie en wanneer, via een interne persoonssleutel. Per scan: wie hem startte (interne persoonssleutel), of het een volledige scan was en waarom, aantallen en dekking. Per Organisatie: wie toestemming gaf (interne persoonssleutel), het schema, de uitgezette bronnen, wat Partners mogen zien, of de optionele rechten voor het auditlogboek zijn verleend, statistieken zonder identificaties; per bibliotheek de tijdstippen van de laatste lezingen; identificaties van directorygroepen; een hash van de lijst met domeinen. Er worden geen namen, e-mailadressen of namen van bestanden, sites, werkruimten of apps bewaard, en geen inhoud van bestanden, e-mail, chats of agenda's | Een deling tot de eerste volledige scan die haar niet meer vindt; scans en statistieken 13 maanden; identificaties van groepen 40 dagen nadat ze voor het laatst zijn gezien; de gegevens van een bron direct als die wordt uitgezet; alles direct als een Tenantbeheerder ShareCare ontkoppelt, of 30 dagen nadat de toestemming in Microsoft Entra ID is ingetrokken, tenzij opnieuw gekoppeld (artikel 7.12); verwijderd met de Organisatie |
| ShareCare, gelezen maar niet bewaard | Namen, e-mailadressen en user principal names van personen; namen, paden en links van bestanden, mappen, sites, teams, kanalen, werkruimten, apps en labels; doorstuur- en agenda-adressen; zoals Microsoft die tijdens een scan of voor een pagina teruggeeft. Het adres dat een Gebruiker intypt om iemand op te zoeken, naar Microsoft gestuurd om de persoon te vinden. Met de optionele rechten (artikel 7.14): auditrecords van gebeurtenissen over delen en rechten (wie handelde, IP-adres, bestandsnaam en -adres) en regels in het auditlogboek van Microsoft Entra over een gewijzigd gebruikerstype | Niet bewaard, gelogd of elders heen gestuurd: namen op het scherm ten hoogste 5 minuten in het geheugen; de directorygegevens van een scan ten hoogste 1 uur na het laatste gebruik; auditrecords bij ontvangst teruggebracht |
| Incarta | Conditional Access-beleidsregels (naam, status, voorwaarden en maatregelen), benoemde locaties en authenticatiesterktes. Van de directory-objecten waarnaar ze verwijzen: **van elke gebruiker in de directory van de Klant** de objectidentificatie, weergavenaam, user principal name, gebruikerstype, of het account is ingeschakeld en, bij gasten, de status van de externe gebruiker; van groepen de naam, het type, of er een rol aan kan worden gegeven, en de objectidentificaties van leden en eigenaren; roltoewijzingen (rol, directory-identificatie van de persoon of het object, actief of in aanmerking komend, bereik); applicaties (service principals); apparaten, zonder weergavenaam; licentiegegevens als ja of nee (Entra ID P1, Entra ID P2, Intune, Workload ID Premium). Heeft de tenant Entra ID P2: **het risiconiveau dat Microsoft aan het account van een gebruiker toekent** (diens beoordeling of het account mogelijk is gecompromitteerd), met risicostatus en tijdstip van de laatste update, alleen met objectidentificatie, zonder naam. Als de Klant dat aanzet: dagelijkse tellingen van aanmeldresultaten per beleidsregel, applicatie en resultaat, zonder gebruiker, adres, plaats of apparaat; en, bij elke toevoeging, wijziging of verwijdering van een Conditional Access-beleidsregel, wie haar wijzigde: de beleidsregel, het tijdstip, de handeling en de identificatie van wie handelde, zonder naam. Wat een Gebruiker besliste over bevindingen en scenario's, en wie, via een interne persoonssleutel. Er wordt geen inhoud van bestanden, e-mail, chats of agenda's gelezen | Momentopnamen 30 dagen; waar de Klant historie heeft aangezet, 90 dagen, daarna de eerste momentopname van elke kalendermaand tot 13 maanden (wordt historie uitgezet, dan worden oudere momentopnamen na 30 dagen verwijderd); wie een beleidsregel wijzigde, zoals momentopnamen; aanmeldtellingen 90 dagen; hoogstens 30 dagen nadat Incarta is ontkoppeld of de toestemming in Microsoft Entra ID is ingetrokken, tenzij opnieuw gekoppeld (artikel 7.16); verwijderd met de Organisatie |
| Partners | De naam van de Partner en de toegang die de Klant goedkeurde; partnerverzoeken (voorgestelde manier van betalen, het bericht van de Partner, data); elke keer dat een beheerder van de Partner de Organisatie binnengaat en elke wijziging die hij daarin doet | Relatie en verzoeken zolang de relatie duurt, en daarna 2 jaar na het einde van het verzoek of de relatie (geëindigd, afgewezen of vervallen), waarna ze worden verwijderd; een verzoek zonder antwoord vervalt na 30 dagen; de vastlegging van binnengaan en wijzigingen voor de dagelijkse samenvatting 30 dagen (de wijzigingen zelf blijven in het auditlog) |
| Rapporten van een Partner | De e-mailadressen van de ontvangers; het resultaat van elke verzending; de toelichting en het antwoordadres van de Partner, die een persoon kunnen noemen; de bedrijfsnaam en het logo van de Partner; aantallen en titels van bevindingen en tellingen van de handelingen van de Partner, zonder namen | Instellingen en ontvangers zolang het partnerschap duurt; een rapport, de toelichting en de verzendresultaten tot het volgende rapport klaar is; cijfers en tellingen 13 maanden; dit alles wordt verwijderd als het partnerschap eindigt. Afmeldingen (een hash van het adres) zolang de Organisatie bestaat; het adres in het verstrekkingenlog zolang de Organisatie bestaat. Huisstijl zolang de organisatie van de Partner bestaat |
| Ticketsystemen | Per verstuurde bevinding: product, titel, waar zij over gaat, ernst, status, data, link en de verstuurde tekst (die een door een Gebruiker ingetypte reden kan bevatten); het ticketnummer in het ticketsysteem; het adres van het systeem en de inlognaam van het account (het wachtwoord staat alleen in een sleutelkluis) | Verstuurde teksten 30 dagen na verzending; de koppeling tussen een bevinding en haar ticket zolang de koppeling met het systeem bestaat, en 30 dagen nadat die wordt verwijderd of de toegang van de Partner eindigt; verwijderd met de Organisatie. Tickets blijven in het ticketsysteem van wie het koppelde |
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
   privésleutels niet uit de kluis kunnen worden geëxporteerd; SecurityPortal laat de kluis voor zich ondertekenen en leest de privésleutel
   nooit. Wachtwoorden van gekoppelde ticketsystemen staan alleen in een sleutelkluis.
   De toegang van ShareCare tot Microsoft 365 gebruikt een eigen certificaat waarvan de privésleutel niet uit de sleutelkluis kan
   worden geëxporteerd; alleen de interne verwerkingsdienst van ShareCare kan de kluis ermee laten ondertekenen.
   De toegang van Incarta tot Microsoft 365 gebruikt een eigen certificaat waarvan de privésleutel niet uit de sleutelkluis kan worden geëxporteerd.
4. **Scheiding tussen klanten.** De gegevens van elke Organisatie zijn gescheiden door beveiliging op rijniveau in de database, op elke
   tabel die ze bevat, naast controles in de applicatie.
5. **Toegangsbeheer.** Gebruikers loggen in via Microsoft Entra ID met de eigen accounts van de Klant. Toegang op basis van rollen binnen de
   Organisatie. Bevoorrechte en onomkeerbare handelingen vragen meervoudige authenticatie of een nieuwe extra bevestiging. Partners handelen
   alleen binnen de toegang die de Klant heeft goedgekeurd.
6. **Minimale rechten.** Elke dienst heeft een eigen identiteit en een eigen database en kan alleen bereiken wat zij nodig heeft.
   Microsoft 365-rechten zijn verdeeld over een leesapplicatie en een herstelapplicatie die alleen de rechten vraagt voor wat zij herstelt.
   SecurityPortal heeft een eigen applicatie met alleen leesrechten; een schrijfrecht dat eraan blijkt te zijn verleend, wordt gemeld en
   nooit gebruikt.
   ShareCare heeft een eigen applicatie met alleen leesrechten; het deel dat de systemen van de Klant leest, is een interne dienst
   zonder openbaar adres, en het openbare deel ondertekent nooit voor Microsoft.
   Incarta heeft een eigen applicatie met alleen leesrechten.
7. **Netwerk.** Databases, sleutelkluizen, opslag en cache zijn alleen bereikbaar via privé-eindpunten. APIState benadert de systemen van
   de Klant vanaf één vast uitgaand IP-adres en weigert privé- en interne adressen. Koppelingen met ticketsystemen gaan alleen naar de
   cloudadressen van TOPdesk (topdesk.net) via HTTPS. De logozoekopdracht maakt alleen verbinding met openbare internetadressen via HTTPS,
   volgt hoogstens drie doorverwijzingen en beperkt tijd en grootte.
   ShareCare maakt alleen verbinding met de eigen koppelvlakken van Microsoft (Microsoft Graph en, voor Power BI en Power Apps,
   hun beheerkoppelvlakken) via HTTPS, volgt geen doorverwijzingen en weigert elk pad dat niet op zijn vaste lijst staat.
   Incarta maakt alleen verbinding met de eigen koppelvlakken van Microsoft (Microsoft Graph) via HTTPS.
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
15. **Persoonsgegevens in ShareCare.** ShareCare bewaart geen e-mailadres: een ontvanger buiten de organisatie die alleen bij zijn adres bekend is,
    wordt bewaard als HMAC-vingerafdruk met een sleutel die is afgeleid van de eigen sleutel van de dienst en de willekeurige salt van de
    Organisatie, die met de gegevens van de Organisatie wordt vernietigd; de identificaties van rechten van Microsoft, die een adres kunnen
    bevatten, worden op dezelfde manier als hash bewaard. Auditrecords worden bij ontvangst teruggebracht. Geautomatiseerde tests plaatsen namen,
    adressen, IP-adressen en bestandsnamen in voorbeeldgegevens en falen als een daarvan in een tabel, een logregel of een bericht verschijnt.
