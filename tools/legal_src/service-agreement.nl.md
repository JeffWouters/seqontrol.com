# SeQontrol Dienstverleningsovereenkomst

Versie 1.5, 23 december 2026

Deze overeenkomst regelt het gebruik van de dienst SeQontrol op https://app.seqontrol.com. De voorwaarden op https://seqontrol.com/terms
gelden alleen voor de website. De Verwerkersovereenkomst en de lijst van subverwerkers maken deel uit van deze overeenkomst.

## 1. Partijen en begrippen

1.1 **JeffOps** is JeffOps, een eenmanszaak ingeschreven bij de Kamer van Koophandel onder nummer 99353946, Hermesburg 29, 3437 HG Nieuwegein, Nederland,
btw-nummer NL005381415B20, e-mail support@seqontrol.com. JeffOps levert SeQontrol.

1.2 **Klant** is het bedrijf of de organisatie die SeQontrol gebruikt voor de eigen organisatie, en voor wie een organisatie in SeQontrol
wordt aangemaakt of goedgekeurd.

1.3 In deze overeenkomst betekent:

- **Dienst**: het SeQontrol-platform met de producten WebScan, MailTrust, APIState, SecurityPortal, ShareCare en Incarta, met de schermen, koppelvlakken,
  meldingen en documentatie.
- **Organisatie**: de werkomgeving van de Klant in SeQontrol. De gegevens ervan zijn gescheiden van die van andere organisaties.
- **Tenantbeheerder**: een persoon die de Klant beheerder van zijn Organisatie heeft gemaakt.
- **Gebruiker**: een persoon die inlogt in de Organisatie van de Klant, ook een Tenantbeheerder.
- **Klantgegevens**: alle gegevens die de Klant, zijn Gebruikers of zijn Partner in de Dienst invoeren, en alle gegevens die de Dienst voor
  de Klant verzamelt of maakt, zoals scanresultaten, DMARC-rapporten, configuratiemomentopnamen, baselines, historie en auditgegevens.
- **Eenheid**: een gefactureerd onderdeel: een gevolgde website, een gevolgd domein, een bewaakte API-koppeling, een herstelde
  API-koppeling of een SecurityPortal-gebruiker (een gebruikersaccount in een tenant die SecurityPortal voor de Klant scant).
- **Partner**: een door JeffOps goedgekeurde organisatie die Organisaties van haar klanten beheert (artikel 6).
- **Koppeling**: in APIState een verbinding met een systeem van de Klant, zoals een Microsoft 365-tenant of een REST-API op één basis-URL.
- **Baseline**: in APIState een uitlezing van de configuratie van een Koppeling die de Klant heeft bekeken en bevestigd als de gewenste
  stand.
- **Herstel**: in APIState het terugschrijven van de Baseline in het systeem van de Klant.
- **Toegangsgegeven**: een API-sleutel, wachtwoord, token, OAuth-clientgeheim, certificaat of privésleutel, of een beheerderstoestemming in
  Microsoft 365, die de Klant geeft zodat APIState zijn systeem kan bereiken.

## 2. Reikwijdte en aanvaarding

2.1 De Dienst is alleen bedoeld voor bedrijven en organisaties. Hij wordt niet aan consumenten aangeboden. Wie deze overeenkomst aanvaardt,
bevestigt dat hij de Klant mag binden.

2.2 De Klant aanvaardt deze overeenkomst wanneer hij een Organisatie aanmaakt, een proefperiode start, de toegang van een Partner goedkeurt
of voor het eerst betaalt, wat het eerst gebeurt.

2.3 De algemene voorwaarden van de Klant gelden niet.

## 3. De Dienst

3.1 SeQontrol helpt de Klant zijn beveiligingsinstellingen te zien en op orde te houden:

- **WebScan** controleert de openbare websites van de Klant en legt de resultaten vast.
- **MailTrust** controleert de e-mailbeveiligingsrecords van de domeinen van de Klant en verwerkt de DMARC- en TLS-rapporten die
  e-mailproviders over die domeinen sturen.
- **APIState** leest via API's de configuratie van de systemen van de Klant uit, vergelijkt die met een Baseline, meldt wijzigingen en zet,
  waar de Klant dat kiest, de Baseline terug (artikel 7).
- **SecurityPortal** scant de Microsoft 365- en Microsoft Entra ID-tenants van de Klant, alleen-lezen, en legt de resultaten vast. Het
  wijzigt niets in die tenants.
- **ShareCare** laat zien waar de Microsoft 365 van de Klant is gedeeld met mensen buiten de organisatie, met iedereen erin of met apps,
  beoordeelt het risico en legt vast wat het vindt, alleen-lezen. Het wijzigt niets in de tenant van de Klant.
- **Incarta** leest de Conditional Access-configuratie van de Microsoft 365- en Microsoft Entra ID-tenants van de Klant (beleidsregels, benoemde
  locaties en authenticatiesterktes), met de gebruikers, groepen, rollen, applicaties, apparaten en licentiegegevens waarnaar die beleidsregels
  verwijzen, alleen-lezen, en bewaart elke uitlezing als een momentopname die daarna niet meer kan worden gewijzigd. Het beoordeelt aanmeldscenario's
  aan de hand van een momentopname, laat zien welke beleidsregels zouden gelden, en maakt bevindingen en meldingen als een beleidsregel wijzigt.
  Gebruikt een beleidsregel een functie die Incarta niet ondersteunt, dan zegt het 'niet bekend' en raadt het niet. Het wijzigt niets in de tenant van
  de Klant.

3.2 SeQontrol geeft inzicht in gereedheid en bewijs, geen auditoordeel. De bevindingen, scores en rapporten helpen de Klant. Ze zijn geen
certificering, geen juridisch advies en geen bewijs dat de systemen van de Klant veilig zijn of aan regels voldoen. De Klant beslist wat hij
ermee doet.

3.3 SeQontrol controleert alleen wat is ingesteld, met de getoonde tussenpozen. Een wijziging of zwakke plek kan worden gemist, bijvoorbeeld
als een systeem een instelling niet doorgeeft, een API onbereikbaar is of een controle nog niet heeft gedraaid.

3.4 JeffOps mag de Dienst verbeteren en wijzigen. JeffOps verwijdert een kernfunctie van een product waarvoor de Klant betaalt niet zonder
dat ten minste 30 dagen vooraf te melden, behalve als artikel 12.4 van toepassing is.

## 4. Accounts, Organisaties en beheerders

4.1 Gebruikers loggen in via Microsoft Entra ID met een account in de eigen directory van de Klant, via de identiteitsdienst van JeffOps.
De Klant is verantwoordelijk voor zijn directory, zijn accounts en voor wie hij toegang geeft.

4.2 Elke Organisatie heeft ten minste één eigen Tenantbeheerder van de Klant. Tenantbeheerders bepalen wie welke rol heeft, welke Partner
namens de Klant mag optreden en wat die mag, en of de support van JeffOps in de Organisatie mag meekijken.

4.3 De Klant houdt inloggegevens geheim, gebruikt meervoudige authenticatie waar de Dienst daarom vraagt en meldt een vermoeden van misbruik
van een account direct aan support@seqontrol.com.

4.4 De Klant is verantwoordelijk voor alles wat in zijn Organisatie gebeurt door zijn Gebruikers, en door zijn Partner binnen de toegang
die de Klant heeft gegeven.

4.5 De support van JeffOps kijkt alleen mee in een Organisatie als een Tenantbeheerder daarvoor toestemming heeft gegeven, binnen de grenzen
van die toestemming, en elke handeling wordt vastgelegd in het auditlog van de Organisatie. JeffOps mag zonder toestemming handelen als dat
nodig is om de Dienst veilig te houden of om aan de wet te voldoen, en meldt dat dan aan de Klant, tenzij de wet dat verbiedt.

## 5. Aanvaardbaar gebruik

5.1 De Klant gebruikt de Dienst alleen voor de systemen, domeinen en websites van de eigen organisatie, of die hij mag bewaken. Voor
APIState en MailTrust betekent dit systemen en domeinen die de Klant beheert of waarvoor hij schriftelijke toestemming heeft om ze te
koppelen.

5.2 De Klant zal niet:

- met de Dienst systemen scannen, uitlezen of wijzigen waartoe hij geen recht heeft;
- proberen gegevens van andere organisaties te bereiken of beveiliging of gebruiksgrenzen te omzeilen;
- de Dienst overbelasten, verstoren, terugontleden of kopiëren, behalve voor zover de wet dat toestaat;
- de Dienst gebruiken voor iets onrechtmatigs, of er malware of onrechtmatige inhoud in plaatsen;
- de Dienst doorverkopen of toegang geven aan derden, behalve als Partner volgens artikel 6.

5.3 JeffOps mag het aantal of de snelheid van scans, controles en verzoeken beperken om de Dienst en derden te beschermen.

## 6. Partners

6.1 Een Partner is een organisatie die JeffOps heeft goedgekeurd om Organisaties voor haar klanten te beheren. Een Partner aanvaardt deze
overeenkomst ook, voor eigen gebruik en voor haar rol als Partner.

6.2 Een Partner kan pas in de Organisatie van de Klant optreden nadat een Tenantbeheerder van de Klant dat heeft goedgekeurd. De
Tenantbeheerder stelt de hoogste rollen in die de Partner mag gebruiken, en beslist apart of de Partner in de systemen van de Klant mag
schrijven (APIState Herstel). Een Partner kan nooit de Organisatie verwijderen, Tenantbeheerders aanwijzen of namens de Klant haar eigen
toegang intrekken.

6.3 De Klant kan de toegang van de Partner altijd wijzigen of intrekken. Intrekking werkt binnen één minuut. De Klant behoudt zijn
Organisatie en alle Klantgegevens als een Partner vertrekt.

6.4 Elke wijziging die een Partner in de systemen van de Klant aanbrengt, vraagt meervoudige authenticatie, wordt vastgelegd in het
auditlog van de Klant en wordt gemeld aan de Tenantbeheerders van de Klant. Tenantbeheerders krijgen ook dagelijks een overzicht van de
activiteit van de Partner.

6.5 Als er een Partner is, zijn er twee manieren van betalen:

- **Doorverkoop**: de Partner betaalt JeffOps voor de Eenheden van de Klant tegen de lijstprijs, op één factuur voor al haar doorverkochte
  klanten. De Klant betaalt de Partner volgens hun eigen afspraken en is JeffOps voor die Organisatie niets verschuldigd.
- **Direct**: de Klant betaalt JeffOps zelf. De Partner beheert alleen de Organisatie en krijgt van JeffOps geen betaling of provisie.

6.6 Een overstap tussen doorverkoop en direct gaat in aan het einde van de lopende factuurperiode van de Klant.

6.7 Als een doorverkooprelatie eindigt, of de Partner stopt of niet betaalt, krijgt de Klant bericht en 30 dagen om JeffOps rechtstreeks te
betalen of een andere Partner te kiezen. Daarna geldt artikel 11. Door de wijziging gaan geen Klantgegevens verloren.

6.8 De afspraken tussen de Klant en zijn Partner zijn van hen. JeffOps is daarbij geen partij en is niet verantwoordelijk voor wat de
Partner doet binnen de toegang die de Klant heeft gegeven. De Partner is tegenover JeffOps verantwoordelijk voor haar eigen medewerkers en
voor het naleven van deze overeenkomst.

6.9 Een Partner kan een bestaande Klant vragen haar als Partner van die Klant te aanvaarden, via de partnercode van de Klant of via een
Tenantbeheerder van de Klant. Zo'n verzoek geeft de Partner geen toegang tot de gegevens of systemen van de Klant. Toegang ontstaat pas
wanneer een Tenantbeheerder van de Klant het verzoek goedkeurt en de reikwijdte van die toegang vastlegt volgens artikel 6.2; de Klant kan
die toegang op elk moment wijzigen of beëindigen volgens artikel 6.3.

6.10 **Controle van buitenaf bij een prospect.** In afwijking van de artikelen 5.1 en 5.2 mag een Partner de Dienst van buitenaf laten kijken
naar het internetdomein van een organisatie die niet haar klant is, om een aanbod aan die organisatie voor te bereiden. De controle leest
alleen wat iedereen op internet zonder aanmelden kan lezen: de openbare DNS-records van het domein, ook die voor e-mail, het gepubliceerde
beleid voor e-mailtransport, en één gewoon bezoek aan de startpagina met de bijbehorende antwoordheaders, cookies en certificaat. Er wordt
niet actief getest: geen poortscan, geen andere pagina's, geen ongebruikelijke verzoeken en geen poging om aan te melden of een beveiliging
te omzeilen.

Vóór elke controle bevestigt de Partner dat zij het domein mag controleren. De Partner controleert een domein alleen als zij daarvoor een
zakelijke reden heeft, geen wet of overeenkomst het verbiedt en de houder van het domein haar niet heeft gezegd het niet te doen. Een Partner
kan in elke periode van 24 uur ten hoogste 10 controles uitvoeren. JeffOps legt het domein, de persoon die heeft bevestigd en het tijdstip
vast en bewaart die vastlegging 90 dagen. De uitkomsten en het rapport bewaart JeffOps niet.

Het rapport toont alleen wat op dat moment van buitenaf te zien was en vermeldt wat niet gecontroleerd kon worden. Het is geen audit van de
organisatie; artikel 3.2 is van toepassing. De Partner is verantwoordelijk voor het gebruik van het rapport en voor de manier waarop zij de
organisatie benadert, en vrijwaart JeffOps voor aanspraken van anderen die voortkomen uit een controle of gebruik in strijd met dit artikel.

6.11 **Rapporten van een Partner.** Een Partner kan de Dienst een periodiek beveiligingsrapport laten opstellen over een Klant die zij
beheert, onder de naam en huisstijl van de Partner. Het rapport bevat titels en aantallen van bevindingen, wat de Partner voor de Klant heeft
gedaan en, als de Partner die toevoegt, een toelichting. De Partner kiest per Klant of zij het rapport zelf verstuurt, het na beoordeling
vrijgeeft of de Dienst het automatisch laat versturen. Als de Dienst het verstuurt, gaat het per e-mail vanaf een adres van SeQontrol, met de
naam van de Partner in onderwerp en tekst en antwoorden naar de Partner, aan de Tenantbeheerders van de Klant, aan adressen die de Partner
invult en aan adressen die de Klant invult, naar keuze (ten hoogste 10 ingevulde adressen voor elk van beide).

De Tenantbeheerders van de Klant kunnen deze instellingen en de door de Partner ingevulde adressen zien en de e-mails op elk moment
stopzetten; de Partner kan dat niet ongedaan maken. Elke ontvanger kan zich afmelden.

De Partner zorgt ervoor dat elk adres dat zij invult toebehoort aan iemand die beveiligingsinformatie over de Klant mag ontvangen, en dat haar
toelichting en huisstijl rechtmatig zijn, geen bijzondere categorieën persoonsgegevens bevatten en alleen personen noemen als de Klant dat
nodig heeft. De Partner beantwoordt de vragen van haar ontvangers. Het rapport helpt de Klant; artikel 3.2 is van toepassing.

6.12 **Overzicht over Klanten heen.** Een Partner mag de Organisaties die zij beheert samen in één overzicht zien, bijvoorbeeld om de gezondheidsstatus, aantallen en bevindingen te vergelijken en te kiezen waar zij eerst ingrijpt. Het overzicht toont per Klant alleen wat de Partner in de Organisatie van die Klant al mag zien met de rol die de Klant heeft goedgekeurd (artikel 6.2). Het geeft de Partner geen verdere toegang. Een Klant die de toegang van de Partner intrekt of beperkt (artikel 6.3), valt binnen één minuut uit het overzicht of toont er minder in. Een Organisatie lezen voor het overzicht is geen sessie in de Organisatie van de Klant, en de Dienst stuurt daarvoor geen aparte melding. Wijzigingen die een Partner in de systemen van een Klant aanbrengt, blijven onder artikel 6.4 vallen.

## 7. APIState: Toegangsgegevens en schrijven in de systemen van de Klant

7.1 **Bewaren van Toegangsgegevens.** Om een Koppeling uit te lezen bewaart APIState het Toegangsgegeven dat de Klant geeft. Elk
Toegangsgegeven wordt versleuteld met een eigen sleutel. Die sleutel is beschermd door een sleutel in een hardware security module (HSM) in
een sleutelkluis die alleen de afgeschermde verwerkingsdienst van APIState mag gebruiken om Toegangsgegevens te ontsleutelen. Het deel van
APIState dat aan internet hangt, kan een Toegangsgegeven opslaan maar niet lezen. Niemand bij JeffOps, ook de support niet, kan een
Toegangsgegeven teruglezen.

7.2 **Nooit geëxporteerd.** Toegangsgegevens worden nooit getoond, geëxporteerd of opgenomen in een export of exitpakket. Ze kunnen alleen
worden vervangen of vernietigd. Voor Microsoft 365 gebruikt APIState de eigen geregistreerde applicaties van SeQontrol, met certificaten
waarvan de privésleutels niet uit de sleutelkluis kunnen worden geëxporteerd.

7.3 **Vernietigen van Toegangsgegevens.** Als de Klant een Koppeling verwijdert, of de Organisatie SeQontrol verlaat, wordt het
Toegangsgegeven direct vernietigd. Een vernietigd Toegangsgegeven blijft, nog steeds versleuteld, in databaseback-ups staan tot die
verlopen (artikel 16.6). Voor Microsoft 365 trekt de Klant zijn toestemming voor de applicaties van SeQontrol in via zijn eigen Microsoft
Entra ID; de Dienst legt uit hoe.

7.4 **Wanneer APIState schrijft.** APIState schrijft alleen in de systemen van de Klant:

- bij een Koppeling waarop de Klant automatisch herstel heeft aangezet; of
- als de Klant (of zijn Partner met schrijftoestemming) een herstel start;

en in beide gevallen alleen om onderdelen terug te zetten naar een Baseline die de Klant heeft bevestigd. Automatisch herstel staat
standaard uit. Er wordt alleen geschreven bij een Koppeling met de Herstel-licentie, tijdens de proefperiode of zolang het abonnement in
orde is.

7.5 **Wat een herstel doet.** Een herstel zet gewijzigde onderdelen terug naar de Baseline en maakt verwijderde onderdelen opnieuw aan.
Onderdelen die na de Baseline zijn toegevoegd, worden alleen verwijderd als een persoon dat bevestigt bij een herstel dat hij zelf start,
nooit automatisch. Voor een herstel dat een persoon start, toont de Dienst wat er wordt gewijzigd, opnieuw aangemaakt en verwijderd, en
wordt niets geschreven tot dat is bevestigd.

7.6 **Waarborgen.** Automatisch herstel pauzeert voor een onderdeel dat binnen 24 uur drie keer is hersteld, en waarschuwt de Klant. De
Klant kan automatisch herstel voor een Koppeling pauzeren. JeffOps kan in een noodgeval alle schrijfacties voor alle klanten tegelijk
stoppen; uitlezen en melden gaan dan door.

7.7 **Microsoft 365-rechten.** Voor het uitlezen van een Microsoft 365-tenant moet een beheerder van de Microsoft Entra ID van de Klant
toestemming geven aan de leesapplicatie van SeQontrol. Herstel vraagt een aparte toestemming voor de herstelapplicatie van SeQontrol, die
alleen de rechten vraagt om de beleidsregels te wijzigen die zij herstelt. De beheerder van de Klant beslist over elke toestemming en kan
die altijd intrekken in Microsoft Entra ID.

7.8 **Verantwoordelijkheid van de Klant.** De Klant:

- bekijkt en bevestigt elke Baseline en is verantwoordelijk voor de inhoud ervan;
- beslist of hij automatisch herstel gebruikt, en op welke Koppelingen en API's;
- test het effect van herstel op zijn eigen systemen en houdt eigen middelen om ze te herstellen;
- zorgt dat de Toegangsgegevens en toestemmingen die hij geeft toestaan wat hij APIState vraagt te doen, en niet meer dan nodig.

7.9 **Aansprakelijkheid voor herstel.** Een herstel doet wat de Klant heeft opgedragen: het schrijft de bevestigde Baseline terug. JeffOps
is niet aansprakelijk voor de gevolgen van het terugschrijven van een Baseline die de Klant heeft bevestigd, van de keuze van de Klant om
automatisch herstel te gebruiken, of van een ander hulpmiddel of persoon die dezelfde instellingen wijzigt. Verder valt de
aansprakelijkheid van JeffOps voor een herstel onder artikel 20.

7.10 **Geen AI op inhoud van de Klant.** APIState stuurt de inhoud van de systemen van de Klant niet naar een AI-model.

## 8. Proefperiode

8.1 Een nieuwe Organisatie krijgt een gratis proefperiode van 30 dagen met alle producten en functies, zonder betaalgegevens. De
proefperiode van APIState omvat Herstel. Voor een Organisatie die een Partner heeft ingericht, begint de proefperiode wanneer de
Tenantbeheerder van de Klant de Partner goedkeurt.

8.2 Tenantbeheerders krijgen een herinnering voordat de proefperiode eindigt. Heeft de Klant aan het einde van de proefperiode geen
abonnement genomen, dan stoppen de betaalde functies. Er wordt op dat moment niets verwijderd.

8.3 Tijdens de proefperiode wordt de Dienst geleverd zoals hij is, en is de aansprakelijkheid van JeffOps voor de proefperiode beperkt tot
in totaal EUR 100.

## 9. Prijzen, facturering en btw

9.1 De prijzen gelden per Eenheid per maand, volgens de lijstprijzen op de abonnementspagina van de Dienst op het moment van bestellen,
exclusief btw. Op de datum van deze versie zijn dat:

| Eenheid | Prijs per maand, excl. btw |
|---|---|
| Gevolgde website (WebScan) | EUR 20 |
| Gevolgd domein (MailTrust) | EUR 30 |
| Bewaakte API-koppeling (APIState) | EUR 25 |
| Herstelde API-koppeling (APIState) | EUR 50 |
| SecurityPortal-gebruiker, met een ShareCare-abonnement | EUR 1.50 |
| SecurityPortal-gebruiker, zelfstandig | EUR 3.50 |

9.2 Een APIState-Koppeling telt als één Eenheid vanaf het moment dat de Klant de eerste Baseline bevestigt tot zij wordt verwijderd. Een
Microsoft 365-Koppeling is één Eenheid per Microsoft 365-tenant; een REST-Koppeling is één Eenheid per basis-URL. Een Koppeling telt als
bewaakt of als hersteld, nooit als beide. Een SecurityPortal-gebruiker telt als één Eenheid per gebruikersaccount in een tenant die
SecurityPortal voor de Klant scant. De prijs met een ShareCare-abonnement geldt wanneer de Klant een ShareCare-abonnement heeft, en anders
geldt de prijs zelfstandig.

9.3 Er is geen minimumaantal Eenheden, geen minimale looptijd en geen korting.

9.4 Er wordt maandelijks gefactureerd via de betaaldienstverlener van JeffOps, Stripe, vanaf de datum van de eerste betaling. Het aantal
Eenheden wordt doorlopend geteld: een toegevoegde Eenheid wordt naar rato voor de rest van de factuurperiode berekend, een verwijderde naar
rato gecrediteerd. Een verwijderde Eenheid telt niet meer vanaf het moment van verwijderen.

9.5 De Klant betaalt met de betaalmethoden die bij het afrekenen worden aangeboden, zoals creditcard of SEPA-incasso. Facturen worden per
e-mail verstuurd en zijn direct opeisbaar; een automatische betaling wordt geïncasseerd bij het uitbrengen van de factuur.

9.6 Btw wordt berekend waar die verschuldigd is. Voor een Klant in een ander EU-land met een geldig btw-nummer geldt de verleggingsregeling.
De Klant geeft juiste factuurgegevens en een juist btw-nummer op.

9.7 Betaalde bedragen worden niet terugbetaald, behalve waar deze overeenkomst dat bepaalt (artikel 18.5 en artikel 8.4 van de
Verwerkersovereenkomst).

9.8 Neemt de Klant tijdens de proefperiode een abonnement, dan valt de eerste afschrijving op de dag dat de proefperiode eindigt.

## 10. Prijswijzigingen

10.1 JeffOps mag de prijzen wijzigen. JeffOps meldt dit per e-mail aan de Tenantbeheerders (en bij doorverkochte Organisaties aan de
Partner), ten minste 30 dagen voordat een nieuwe prijs voor een bestaand abonnement gaat gelden.

10.2 Een nieuwe prijs geldt vanaf de eerste factuurperiode die begint na de aankondigingstermijn.

10.3 Een Klant die een prijswijziging niet aanvaardt, kan opzeggen voordat die ingaat, zoals artikel 18.2 beschrijft, en betaalt dan de
nieuwe prijs niet.

## 11. Te late betaling en alleen-lezen

11.1 Mislukt een betaling, dan probeert de betaaldienstverlener het opnieuw en zien Tenantbeheerders een melding. De Dienst blijft 7 dagen
werken.

11.2 Staat de betaling na 7 dagen nog open, dan wordt de Organisatie alleen-lezen: Gebruikers kunnen hun gegevens nog zien en exporteren,
maar controles en wijzigingen stoppen.

11.3 Betaalt de Klant, dan wordt de Organisatie direct hersteld.

11.4 Blijft de Organisatie wegens onbetaalde bedragen 90 dagen alleen-lezen, dan gaat zij naar 'verwijdering gepland' en geldt artikel
16.4. Tenantbeheerders krijgen een waarschuwing per e-mail op dag 30, 60 en 83 van de alleen-lezenperiode.

11.5 Onbetaalde bedragen blijven verschuldigd. JeffOps mag over te late bedragen de wettelijke handelsrente en redelijke incassokosten in
rekening brengen.

## 12. Beschikbaarheid en wijzigingen van de Dienst

12.1 JeffOps doet redelijke inspanningen om de Dienst beschikbaar en werkend te houden. JeffOps belooft geen ononderbroken beschikbaarheid
en geeft geen serviceniveau of servicecredits.

12.2 JeffOps plant onderhoud waar mogelijk op rustige momenten en houdt het kort.

12.3 De Dienst hangt af van systemen van anderen, zoals de eigen systemen en API's van de Klant, Microsoft en internet. JeffOps is niet
verantwoordelijk voor storingen of wijzigingen daarvan. Als de API van een derde verandert, kan een controle of herstel mislukken tot
SeQontrol zich heeft aangepast.

12.4 JeffOps mag een deel van de Dienst op kortere termijn wijzigen of beëindigen als dat nodig is voor de beveiliging, om aan de wet te
voldoen, of omdat een derde een dienst waarop SeQontrol steunt wijzigt of beëindigt. JeffOps meldt dat dan zo snel mogelijk aan de Klant.
Vervalt daardoor een kernfunctie van een product waarvoor de Klant betaalt, dan mag de Klant dat product met directe ingang opzeggen en
krijgt hij de betaalde bedragen voor de periode na de opzegging naar rato terug.

## 13. Support

13.1 Support loopt per e-mail via support@seqontrol.com, in het Nederlands of Engels, op Nederlandse werkdagen. JeffOps antwoordt zo snel
als redelijkerwijs mogelijk en geeft geen vaste reactietijd.

13.2 Support is inbegrepen in de prijzen.

## 14. Beveiliging

14.1 JeffOps beschermt de Dienst en de Klantgegevens met passende technische en organisatorische maatregelen. De Verwerkersovereenkomst
beschrijft ze.

14.2 De Klant beschermt zijn eigen accounts, apparaten, directory en systemen, en kiest Toegangsgegevens met niet meer rechten dan nodig.

## 15. Klantgegevens en privacy

15.1 Klantgegevens zijn van de Klant. JeffOps gebruikt ze alleen om de Dienst te leveren, te beveiligen en te ondersteunen, en voor zover
de wet dat vereist.

15.2 Voor zover Klantgegevens persoonsgegevens bevatten, verwerkt JeffOps die als verwerker voor de Klant volgens de
Verwerkersovereenkomst.

15.3 JeffOps mag tellingen en technische metingen van het gebruik van de Dienst die de Klant of personen niet identificeren, gebruiken om de
Dienst te laten werken en te verbeteren.

15.4 JeffOps verwerkt de contact- en factuurgegevens van de contactpersonen van de Klant als verwerkingsverantwoordelijke, om de
klantrelatie te beheren, te factureren en aan wettelijke plichten te voldoen, zoals beschreven in de privacyverklaring.

## 16. Export, vertrek en verwijdering

16.1 **Export.** Zolang de Organisatie bestaat, kunnen Tenantbeheerders een exitpakket met de gegevens van de Organisatie downloaden, en kan
elke Gebruiker zijn eigen persoonsgegevens exporteren. Het exitpakket bevat geen Toegangsgegevens (artikel 7.2).

16.2 **Abonnement opzeggen.** Tenantbeheerders kunnen het abonnement opzeggen via het factuurportaal. Het eindigt aan het einde van de
lopende factuurperiode; de betaalde functies stoppen dan en er wordt niets verwijderd.

16.3 **SeQontrol verlaten.** Een Tenantbeheerder kan kiezen voor 'SeQontrol verlaten'. De Organisatie blijft werken tot het einde van de
proefperiode of, bij een betalende Klant, tot het einde van de kalendermaand, en de facturering stopt op het moment van die keuze. Na die
datum staat de Organisatie op 'verwijdering gepland'.

16.4 **Verwijdering gepland.** Een Organisatie met 'verwijdering gepland' wordt 30 dagen bewaard. In die tijd kunnen Tenantbeheerders het
exitpakket downloaden, kunnen Gebruikers hun eigen gegevens exporteren, en kan de Klant de verwijdering ongedaan maken door contact op te
nemen met JeffOps of, na onbetaalde bedragen, door te betalen. Een Tenantbeheerder die het exitpakket heeft gedownload, kan kiezen voor
directe verwijdering.

16.5 **Verwijdering.** Na de 30 dagen verwijdert JeffOps de Organisatie en de Klantgegevens uit de Dienst, en geeft een ondertekende
verwijderverklaring af met wat is verwijderd en wanneer de laatste back-up verloopt. JeffOps bewaart alleen de identificatie van de
Organisatie, de verwijderdata, de verklaring, het eigen logboek van handelingen door beheer en support van JeffOps, en wat de wet
voorschrijft, zoals facturen.

16.6 **Back-ups.** Verwijderde gegevens blijven in databaseback-ups staan tot die verlopen. Met de back-ups kunnen de databases
worden teruggezet naar een tijdstip binnen de laatste 7 dagen. Microsoft Azure verwijdert de back-upbestanden binnen nog eens 7 dagen,
zodat verwijderde gegevens na uiterlijk 14 dagen in geen enkele back-up meer staan. Back-ups worden
alleen gebruikt om de Dienst na een storing te herstellen.

16.7 Na verwijdering kan JeffOps geen Klantgegevens meer terughalen.

## 17. Opschorting

17.1 JeffOps mag de toegang van de Klant geheel of gedeeltelijk opschorten, of een Koppeling of controle stoppen, als:

- dat nodig is om een beveiligingsrisico of ernstige schade aan de Dienst, andere klanten of derden te voorkomen;
- de Klant artikel 5 ernstig schendt; of
- de wet of een bevoegde autoriteit dat vereist.

17.2 JeffOps beperkt de opschorting tot wat nodig is, meldt die direct met de reden aan de Klant, tenzij de wet dat verbiedt, en heft haar
op zodra de reden weg is.

17.3 Alleen-lezen wegens onbetaalde bedragen volgt artikel 11.

## 18. Looptijd en beëindiging

18.1 Deze overeenkomst geldt voor onbepaalde tijd, vanaf de aanvaarding tot de Organisatie is verwijderd.

18.2 De Klant kan de overeenkomst altijd beëindigen door op te zeggen (artikel 16.2) of SeQontrol te verlaten (artikel 16.3). Er is geen
opzegtermijn en geen beëindigingsvergoeding.

18.3 JeffOps kan de overeenkomst beëindigen met een opzegtermijn van ten minste 90 dagen, per e-mail aan de Tenantbeheerders.

18.4 Elke partij kan de overeenkomst met directe ingang schriftelijk beëindigen als de andere partij:

- de overeenkomst ernstig schendt en dat niet binnen 30 dagen na een schriftelijke ingebrekestelling herstelt; of
- failliet wordt verklaard, surseance van betaling of een wettelijke schuldsanering krijgt, of haar bedrijf beëindigt.

18.5 Beëindigt JeffOps de overeenkomst volgens artikel 18.3, of beëindigt de Klant haar wegens een tekortkoming van JeffOps, dan betaalt
JeffOps de betaalde bedragen voor de periode na de einddatum terug.

18.6 Na het einde geldt artikel 16 voor de gegevens. Bepalingen die naar hun aard doorlopen, zoals de artikelen 16, 20, 21, 22 en 28,
blijven na het einde van de overeenkomst gelden.

## 19. Garanties en uitsluitingen

19.1 JeffOps levert de Dienst met redelijke zorg en vakmanschap, zoals beschreven in deze overeenkomst en de documentatie van de Dienst.

19.2 Voor het overige wordt de Dienst geleverd zoals hij is. JeffOps garandeert niet dat de Dienst foutloos is, dat hij elke zwakke plek of
wijziging vindt, of dat de systemen van de Klant veilig zijn of aan een wet of norm voldoen.

19.3 De Klant staat ervoor in dat hij het recht heeft de systemen, domeinen en websites die hij toevoegt te koppelen, te scannen en te
bewaken, en de Toegangsgegevens en toestemmingen te geven die hij geeft.

## 20. Aansprakelijkheid

20.1 De totale aansprakelijkheid van JeffOps onder of in verband met deze overeenkomst, op welke grond ook, is beperkt tot de bedragen die
de Klant (of bij een doorverkochte Organisatie de Partner voor die Organisatie) JeffOps heeft betaald in de 12 maanden vóór de gebeurtenis
die de schade veroorzaakte.

20.2 JeffOps is niet aansprakelijk voor indirecte schade, waaronder gederfde winst, gemiste besparingen, gederfde omzet, schade door
bedrijfsstagnatie, reputatieschade, en verlies of beschadiging van gegevens anders dan door een tekortkoming van JeffOps in haar
beveiligingsverplichtingen.

20.3 JeffOps is alleen aansprakelijk voor directe schade. Onder directe schade wordt alleen verstaan:

- redelijke kosten om de oorzaak en omvang van de schade vast te stellen;
- redelijke kosten om de prestatie van JeffOps aan de overeenkomst te laten beantwoorden;
- redelijke kosten om schade te voorkomen of te beperken, voor zover die de directe schade daadwerkelijk hebben beperkt.

20.4 De beperkingen in dit artikel 20 gelden niet bij schade door opzet of bewuste roekeloosheid van JeffOps, of
waar het Nederlandse recht geen beperking toestaat.

20.5 Een vordering vervalt als de Klant haar niet binnen 12 maanden nadat hij de schade ontdekte, of redelijkerwijs had kunnen ontdekken,
schriftelijk bij JeffOps meldt.

20.6 Aansprakelijkheid ontstaat alleen als de Klant JeffOps direct schriftelijk in gebreke heeft gesteld met een redelijke termijn om de
tekortkoming te herstellen, en JeffOps ook daarna tekortschiet, tenzij herstel onmogelijk is.

20.7 De Klant vrijwaart JeffOps voor aanspraken van derden die het gevolg zijn van een schending door de Klant van artikel 5 of artikel
19.3.

## 21. Intellectueel eigendom

21.1 Alle intellectuele-eigendomsrechten op de Dienst, waaronder de software, recepten, controles, teksten en vormgeving, berusten bij
JeffOps of haar licentiegevers.

21.2 JeffOps geeft de Klant een niet-exclusief, niet-overdraagbaar recht om de Dienst voor de eigen organisatie te gebruiken zolang deze
overeenkomst loopt.

21.3 De Klant behoudt alle rechten op de Klantgegevens. Hij geeft JeffOps het recht om Klantgegevens alleen te gebruiken zoals artikel 15
toestaat.

21.4 Geeft de Klant feedback of suggesties, dan mag JeffOps die vrij gebruiken.

## 22. Geheimhouding

22.1 Elke partij houdt vertrouwelijke informatie van de andere partij geheim en gebruikt die alleen voor deze overeenkomst. Klantgegevens,
Toegangsgegevens, beveiligingsbevindingen en niet-openbare informatie over de Dienst zijn vertrouwelijk.

22.2 Dit geldt niet voor informatie die openbaar is zonder schending van dit artikel, die de ontvangende partij al had of zelf heeft
ontwikkeld, of die zij volgens de wet of een bevel van een rechter of autoriteit moet verstrekken. In dat laatste geval meldt zij dat eerst
aan de andere partij, als de wet dat toestaat.

22.3 Dit artikel geldt tot vijf jaar na het einde van de overeenkomst, en voor Toegangsgegevens en Klantgegevens zolang JeffOps ze bewaart.

## 23. Overmacht

23.1 Geen partij is aansprakelijk voor een tekortkoming door omstandigheden buiten haar redelijke invloed, zoals een storing bij een
cloudleverancier, in de stroomvoorziening of op internet, een grootschalige cyberaanval op infrastructuur buiten haar beheer, oorlog of
maatregelen van overheden. Betalingsverplichtingen over de periode vóór de overmacht blijven bestaan.

23.2 Duurt overmacht langer dan 60 dagen, dan mag elke partij de overeenkomst schriftelijk beëindigen.

## 24. Wijzigingen van deze overeenkomst

24.1 JeffOps mag deze overeenkomst wijzigen. Elke versie heeft een versienummer en datum; eerdere versies zijn op verzoek beschikbaar.

24.2 JeffOps meldt een wijziging per e-mail aan de Tenantbeheerders (en Partners), ten minste 30 dagen voordat die ingaat, met een
samenvatting van wat er verandert.

24.3 Aanvaardt de Klant de wijziging niet, dan kan hij de overeenkomst beëindigen voordat de wijziging ingaat, volgens artikel 18.2. Wie
de Dienst na de ingangsdatum blijft gebruiken, aanvaardt de wijziging.

24.4 Een wijziging die alleen nodig is om aan de wet te voldoen, of die alleen in het voordeel van de Klant is, mag eerder ingaan.

## 25. Berichten

25.1 JeffOps stuurt berichten naar de e-mailadressen van de Tenantbeheerders, via de Dienst, of voor facturering naar het
factuur-e-mailadres.

25.2 De Klant stuurt berichten naar support@seqontrol.com.

25.3 E-mail geldt als schriftelijk.

## 26. Rangorde

26.1 Bij strijdigheid tussen documenten geldt deze volgorde: (1) de Verwerkersovereenkomst, voor de verwerking van persoonsgegevens; (2)
deze overeenkomst; (3) de lijst van subverwerkers; (4) de documentatie van de Dienst.

## 27. Overige bepalingen

27.1 De Klant mag deze overeenkomst alleen overdragen met schriftelijke toestemming van JeffOps. JeffOps mag haar, samen met de
onderneming die SeQontrol levert, overdragen aan een opvolger, zoals een vennootschap waarin de eigenaar van JeffOps de onderneming
inbrengt; zij meldt dat vooraf aan de Klant.

27.2 Is een bepaling ongeldig, dan blijft de rest van kracht, en vervangen partijen de ongeldige bepaling door een geldige die het doel
ervan zo dicht mogelijk benadert.

27.3 Deze overeenkomst vormt, met de Verwerkersovereenkomst en de lijst van subverwerkers, de volledige afspraak tussen partijen over de
Dienst.

27.4 Waar een Nederlandse en een Engelse versie bestaan, mogen partijen op beide vertrouwen; wijken ze af, dan gaat de Nederlandse versie
voor.

## 28. Toepasselijk recht en bevoegde rechter

28.1 Op deze overeenkomst is Nederlands recht van toepassing. Het Weens Koopverdrag (CISG) is niet van toepassing.

28.2 Geschillen worden voorgelegd aan de bevoegde rechter van de Rechtbank Midden-Nederland, locatie Utrecht.
