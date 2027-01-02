# PROGRESS.md — voortgang Thuis Dashboard

*Bijgewerkt: 7 november 2026, versie **v299**.*

## Huidige stand

- **De nieuwste versie is v299** (telefoon: weer standaard donker; licht kan met `theme: licht` of `automatisch`). v214 is door de gebruiker getest en geïnstalleerd via HACS. Alle onderdelen werken en zijn door de gebruiker getest:
  - laden met pauzeren en hervatten;
  - weer;
  - afval;
  - kamers;
  - meldingen;
  - de rustige telefoonstijl.
- **Getest met Home Assistant 2026.11.0** (7 november 2026, door de gebruiker): alles werkt, ook na de overstap van HACS naar de Marketplace. De code gebruikt geen van de onderdelen die in 2026.11 uit de frontend zijn verwijderd.
- De code is nagelopen in v178: ESLint gaf 0 fouten, kamers worden één keer per update berekend en ongebruikte code is weg. `node --check` en lint zijn schoon bij v299.

## Gerealiseerde functies (per tab)

**Thuis**

- Aanwezigheid met kaart en logboek.
- Thermostaat met stepper en geschiedenis.
- Weer:
  - Buienradar, met Met.no als terugval, hele graden, plaats en bron;
  - regen voor de komende 2 uur en een radarkaart.
- Energie nu.
- Camera's met livebeeld.
- Verlichting.
- Rolluiken. In de geschiedenis staat de bron van de beweging: app, gebruiker of automatisering.
- Apparaten:
  - wasmachine, vaatwasser en oven/magnetron;
  - programma en resterende tijd, plus 7 dagen geschiedenis.
- Afval: MORGEN/VANDAAG, een rustige stand als er niets aan de beurt is, en een afvalvenster voor 2 weken.
- Agenda.
- Laadkaart als de auto is aangesloten. Een tik opent het Oprit-paneel.
- Meldingen:
  - rook, CO en water als rode kaart, weg te vegen;
  - entiteiten die ontbreken;
  - een batterij op of onder 5% (rookmelder op of onder 20%).

**Kamers**

- Kamers uit de ruimtes en verdiepingen van HA, met `room_order` en `room_merge`.
- Kamerkaarten met lampen, rolluiken, een grijze temperatuur in de statusregel en apparaten met "Nog xx min".
- Kamerpaneel:
  - sensorpillen voor water, rook en CO, beweging, licht (lux, eigen pil op de telefoon), deur, raam, camera en slimme stekker;
  - apparaten en Stand-by;
  - scènes;
  - geschiedenis.
- Oprit: de laadpaal met de knoppen Laden, Pauze en Stop. Pauze zet de stroom op 0 A en de laadpaal is leidend.

**Nu**

- Zonnepanelen met de opwek per paneel op een foto van het huis.
- Energiestroom.
- Zonvoorspelling.

**Energie**

- Stroom, gas en water: vandaag, verloop, kosten en bewaking.

**Auto**

- Accu, laden met een schuif voor de stroom, klimaat, banden en locatie.
- Verversen: automatisch "Geforceerd ophalen" als de auto aan de laadpaal hangt.

## Versiegeschiedenis (kort)

| Versie | Wijziging |
|---|---|
| ≤ v156 | Losse kaart via `/config/www/` (niet meer in gebruik). |
| v157 | Naar GitHub en HACS. Persoonlijke gegevens uit de code, naar de YAML. |
| v170–v171 | Kamers uit HA-ruimtes en -verdiepingen, `room_order`/`room_merge`. Sensoren in het kamerpaneel. Rode veiligheidsmelding op Thuis. |
| v172–v175 | Rookmelder leest rook én CO. Watersensor-teksten. Kamerkaart rustiger (temperatuur grijs, "Nog xx min"). |
| v176–v177 | Laadkaart op Thuis. Bron in de rolluik-geschiedenis. |
| v178–v180 | Code opgeschoond. Melding bij ontbrekende entiteiten. Batterijmeldingen (5%) met uitzonderingen. |
| v181 | Fix: paneelnummers "undefined". |
| v183 | Sensorpillen, Stand-by-lijst, laadpaal als apparaat bij Oprit. |
| v184–v189, v195–v199 | Laden: laadpaal leidend, pauze via 0 A, hervatten met de BYD-start als terugval, knoppen Laden/Pauze/Stop, stille foutafhandeling. |
| v190–v194 | Weer: Buienradar als standaard, één bron, hele graden, plaats en bron. Opmaak van de laadkaart. |
| v200–v203 | Slimme-stekkerpil, camera-pil met detecties, beweging met lux en temperatuur. |
| v204–v205, v210–v212 | Afval: logica rond 15:00 en MORGEN, rustige stand, afvalvenster voor 2 weken, "Vandaag opgehaald", "Zonder datum". |
| v206 | Telefoon: pulserend camerabolletje weg. |
| v207–v208 | Magnetronstand van de oven. De auto ververst bij openen van de app en tijdens laden. |
| v209 | Bron in de kamergeschiedenis. Geschiedenis van de apparaten. |
| v213–v214 | Rustige telefoonstijl (`CALM`) met effen vensters. Titels gecentreerd. |
| v215 | Namen via `_nm()`: eerst `hass.formatEntityName` (register, HA 2025.10+), dan `friendly_name`, dan apparaat- + entiteitnaam uit het register. Getest: beeld gelijk aan v214, ook zonder `friendly_name`. |
| v216 | Telefoon, kamerpaneel: lux als eigen pil na Beweging ("340 lux" / Donker, Schemerig, Helder, Zonnig; maan onder 10 lux). Computer ongewijzigd. |
| v217 | Telefoon, afvalkaart: label VANDAAG/MORGEN vervangen door bolletje + "Vandaag" (zacht amber) / "Morgen" (zacht blauw). Kopje Afval met het groene recycle-icoon uit `RIC`. Computer ongewijzigd. |
| v218 | Nieuw recycle-icoon in de gevouwen vorm van het officiële symbool (brede banden, ronde vouwen, donkerder groene vouw). Bolletje Vandaag/Morgen met zachte gloed in de eigen kleur, zoals het online-bolletje van de laadpaal; de onbedoelde groene gloed van `.dot` is weg. |
| v219 | Telefoon: horizontaal vegen = vorig/volgend tabblad (linkerrand 30 px blijft voor het HA-menu; op Thuis naar rechts doet niets; op Auto naar rechts = Thuis). Vegen over pillenrijen, camera, wegveegbare kaarten, schuiven, grafieken en vensters telt niet. Tik op het actieve tabblad = terug naar boven. |
| v220 | Telefoon, pagina Nu: tegel Mijn huis (eigen huisfoto, zon/huis/net met stromende bolletjes: amber zon→huis, groen huis→net, blauw net→huis), twee meters Opwekking nu (W, tot `max_power`) en Opgewekt vandaag (kWh, tot de verwachting), dezelfde grafiek en panelen als op de computer (alle panelen even groot). Tik op het huis = foto met panelen als venster. Oude tegels (foto, grote meter, energiestroom, 30 dagen) verborgen op de telefoon. Computer pixelgelijk. |
| v221 | Telefoon, pagina Nu: groene grafiek Opbrengst met keuze Week/Maand/Jaar (jaar = 12 maanden uit een jaar dagcijfers, 1x per uur opgehaald); meter Opgewekt vandaag tot 20 kWh; panelen als raster 5×2 in de kleuring van de computer, met Omvormers › om de indeling per dakkant open te klappen. Computer pixelgelijk. |
| v222 | Telefoon, pagina Nu: gele grafiek heet "Vandaag" zonder piekregel (verwacht blijft); Opbrengst zonder gemiddeldelijn; bij Week de opbrengst boven elke staaf en alle dagen als weekdag (geen overlap meer van "Vandaag"). Computer pixelgelijk. |
| v223 | Telefoon, pagina Nu: regel Omvormers toont rechts het aantal online in plaats van het pijltje, met bolletje: groen alles, oranje een deel, rood geen (overdag), grijs "In rust" als de zon onder is. Tik klapt nog steeds de details open. Computer pixelgelijk. |
| v224 | Telefoon, pagina Nu: grafiek Vandaag alleen over het deel van de dag met zon (tot nu en tot het einde van de verwachting); verwachting per uur in het midden van het uur en zonder platte staart na zonsondergang; Opbrengst met strakkere schaal (vier ronde stappen boven de hoogste waarde). Computer pixelgelijk. |
| v225 | Herstel van v224: de verwachtingspunten stonden al in het midden van het uur (`_fetchStats`), v224 schoof ze nog een half uur op, waardoor de stippellijn een uur te laat liep. Nu niet meer verschoven; de lijn begint en eindigt op 0 aan het begin en eind van de uren met zon. |
| v226 | Telefoon, pagina Nu: de grafiek Opbrengst opent standaard op Week in plaats van Maand. |
| v227 | Telefoon, pagina Nu: de meter Opgewekt vandaag loopt tot de beste dag van de afgelopen 30 dagen (incl. vandaag), naar boven afgerond op een even getal (minimaal 4; zonder gegevens 20). |
| v228 | Nu (telefoon én computer): opgewekt vandaag komt alleen nog van de ECU-teller (`solar_today`), zonder eigen schatting uit het vermogen. Verwachting: `fcPeriods` herkent of HA de waarde op het einde (oud, reeks begint met 0 bij zonsopkomst) of het begin van de periode zet, rekent korte periodes om naar watt en zet elk punt in het midden van de periode. Controleren met echte gegevens. |
| v229 | Telefoon, pagina Nu: Mijn huis als stroom zon — huis — net. Rondjes op het midden van het huis, rechte stroomlijnen die het huis in lopen (amber zon→huis, groen huis→net, paars net→huis; snelheid naar vermogen; stil en grijs zonder stroom). Verbruik onder het huis in de kleur van de bron (groen/blauw/paars) met alleen het label "Verbruik". Kleuren van de pagina Energie. Computer pixelgelijk. |
| v230 | Telefoon, Mijn huis: stroomlijnen vaste lengte 50 px en vóór de foto (z-index 2), zodat ze niet meer achter het huis of de boom wegvallen. Foto op het oude formaat. |
| v231 | Telefoon, Mijn huis: stroomlijnen weer achter de foto, maar beginnen direct (3 px) bij de rondjes en zijn langer, zodat ze zichtbaar het huis in lopen. |
| v232 | Telefoon, Mijn huis: het verbruik staat dichter op het label "Verbruik" (kleinere regelhoogte). |
| v233 | Telefoon, Mijn huis: rondjes van zon en net op dezelfde afstand van de rand als titel en status; huis en stromen 8 px hoger, meer ruimte boven het verbruik. Huis even groot. |
| v234 | Telefoon, Mijn huis: ring van 288° om het huis met glans. Amber = aandeel zon in het verbruik, paars = net, dunne groene buitenrand = deel van de opwek dat naar het net gaat; zachte gloed in de kleur van de bron. Verbruik groot boven in de ring, zon en net als glazen labels in de onderhoeken. Stromende lijnen vervallen. Computer pixelgelijk. |
| v235 | Terug naar v233 voor Mijn huis (huis met stroomlijnen zon — huis — net, ronde meters eronder). De ring van v234 paste niet: te druk met de ronde meters eronder. Alternatieven (statusregel, gloed, platte meters) bekeken en niet gekozen. |
| v236 | Lichte weergave voor de telefoon (`theme`: donker/licht/automatisch, onthouden in `thuis-thema`). Zachte pastelachtergrond, doorschijnende tegels (74%), glazen menubalk en vensters, teal voor aan, blauw actief tabblad, ronde witte knoppen, licht blauwgrijze iconen bij uit. Thermostaatvenster: dunne boog blauw → warm, °C en "doel", min/max onder de boog, aan/uit-knop (alleen licht). Energie en Auto houden hun kleuren, donkerder voor leesbaarheid. Computer en donkere telefoon pixelgelijk aan v235. |
| v237 | Lichte weergave is de standaard op de telefoon (zonder `theme` en zonder onthouden keuze). Computer blijft donker. |
| v238 | Geen onthouden thema meer (`thuis-thema` wordt gewist): een oude keuze `automatisch`/`donker` hield de app donker. Elke kaart volgt alleen zijn eigen `theme`, standaard licht. |
| v239 | Licht verbeterd: Picnic-tijd en resttijd apparaten waren wit op wit (inline `color:#fff`), koppen Bediening/Rolluiken/Agenda zwart, geen extra wit vlak achter Bediening, Agenda en camera, statuslabels donkerder (Bezig blauw, Vandaag rood). Bovenste rand (statusbalk, `theme-color` en HA-kleuren) volgt het thema: licht `#f6f7fb`, donker `#0a111d`. |
| v240 | Op verzoek weer standaard donker (de gebruiker kiest voor donker). Lichte weergave blijft beschikbaar met `theme: licht`/`automatisch`. Telefoon zonder `theme` pixelgelijk aan v235. |
| v241 | Telefoon: Picnic-kaart subtieler (optie C): gedempt Picnic-rood, rand `rgba(255,120,120,.14)`, "Vandaag"/"Onderweg" zacht rood `#ffc2c2`, balk zonder gloed. Rood blijft voor alarmen. |
| v242 | Telefoon: Picnic-kaart meer ruimte voor het icoon (optie C): afstand 22 px, icoon 58 px. |
| v243 | Telefoon: thermostaat- en lampvenster weer in eigen kleur (oranje bij verwarmen, blauw anders, lampkleur bij een lamp); de effen `#111827` van v213 geldt nu alleen voor de andere vensters. Ondertitel "Verwarmen" wit op oranje. |
| v244 | Telefoon: tabbalk zonder kleur per tabblad (optie A): actief wit, de andere tabbladen grijzer (`rgba(235,240,248,.55)`). |
| v245 | Telefoon (Nu): meter Opgewekt vandaag kreeg de oranje gloed van de computermeter (`.val`); nu een groene gloed (`#mg2`). |
| v246 | Telefoon (Thuis): camerabeeld 196 px hoog in plaats van 220 px (optie A); een breedbeeld past vrijwel precies. |
| v247 | Vensters omlaag vegen: volgt de vinger direct (geen transitie tijdens het slepen), sluit bij >110 px of een snelle veeg (>24 px en >0,45 px/ms), achtergrond vervaagt mee, glijdt weg bij sluiten. De veeg wordt opgeëist (`preventDefault`, niet-passieve touchmove), zodat de HA-app niet ververst en de pagina eronder niet meeschuift; ook op de donkere achtergrond. |
| v248 | Telefoon: HomePod (mini). Automatisch herkend (`_isSpeaker`: model/naam "homepod", of `speakers:` in de YAML). Thuis: kaart "Nu speelt" (`#hpc`, `_updMedia`; ook kort gepauzeerd tot 30 min, wegvegen met handtekening id+titel). Kamervenster: pil `.ksp.hpp` (eerste pil, grijs bij niets). Venster `hp` (`_updHpSheet`, elke seconde): hoes, titel/artiest, voortgang, vorige/afspelen/volgende, volume (`volume_set` bij loslaten). Nieuw icoon `HPICON` (HomePod mini). Computer ongewijzigd. |
| v249 | HomePod: elke HomePod kwam twee keer voor (twee mediaspelers per apparaat). `_spkDedupe` houdt per apparaatnaam één speler (die speelt, anders de meeste mediagegevens). Is de HomePod naar de kamer genoemd, dan heet de pil "HomePod mini" (het model). |
| v250 | HomePod-kaart op Thuis alleen bij afspelen (gepauzeerd bleef hij staan); na pauzeren met de kaartknop nog 2 min (`_hpKeep`). Wegvegen onthoudt de titel, niet welke speler. Vensters: eerst de richting bepalen; opzij vegen (pillen, scènes) sluit het venster niet meer, sluiten pas bij een duidelijke beweging omlaag (>10 px en 1,5× meer omlaag dan opzij). |
| v251 | Telefoon: muziek als tegel op de plek van de afvaltegel (ontwerp A: vage hoes als achtergrond, hoes, pauzeknop, titel, artiest · kamer, voortgang). Luistersessie (`_hpSes`, localStorage `thuis-muziek`): loopt door zolang de muziek niet langer dan 2 min stilstaat. Tegel zichtbaar bij afspelen en tot 2 min na pauze/stilte; wegvegen verbergt hem voor de hele sessie (handtekening = start van de sessie). Afvaltegel komt terug zodra de muziektegel weg of weggeveegd is (`#mAf.hpon`). Brede kaart "Nu speelt" vervalt. |
| v252 | HomePod-hoes: eerst op de achtergrond laden (`_hpArt`), pas tonen als het lukt (anders het HomePod-icoon, geen kapot plaatje); bij een fout tot 4x opnieuw met oplopende wachttijd. Heeft de spelende speler geen hoes, dan die van de tweede speler van dezelfde HomePod. |
| v253 | HomePod-hoes nog robuuster: alle bronnen (beide spelers van dezelfde HomePod), om en om gewoon laden en ophalen met de eigen inlog (`hass.fetchWithAuth` → blob), tot 20 pogingen (oplopend, hooguit elke 15 s). Bij AirPlay vanaf de iPhone levert HA soms helemaal geen hoes; dan blijft het icoon. |
| v254 | Telefoon (Kamers): helderheidsschuif in de kamerkaart, alleen als het licht aan is (variant B). Toont het gemiddelde van de lampen die aan zijn; bij loslaten `light.turn_on` met `brightness_pct` voor die lampen, helemaal links = alles uit. Geen nieuwe opbouw tijdens slepen (`_kslDrag`), tik op de schuif opent de kamer niet. |
| v255 | Kamerschuif in Hue-stijl (variant 1): dunne donkere balk, vulling van doorzichtig naar licht, kleine witte knop met schaduw. Kaartkleuren blijven zoals ze waren (gebruiker: rustiger dan Hue-kleuren). |
| v256 | Kamerschuif als dunne lichtbalk langs de onderrand (variant B): kaart blijft 76 px, geen knop, balk wordt dikker tijdens slepen; aanraakvlak 22 px. Picnic: binnen het tijdvak "Onderweg · elk moment" in plaats van aftellen tot het einde van het tijdvak (HA krijgt geen live ETA van Picnic). |
| v257 | Picnic: live aankomst (`sensor.picnic_estimated_arrival_of_next_delivery`, of een Picnic-sensor met "estimated_arrival"/"arrival", of `picnic: { live: … }`). Tijdstip of minuten; toont "Onderweg · nog X min" (binnen 30 min), "elk moment" als hij er bijna/al is. Zonder die sensor zoals v256. |
| v258 | Picnic: na bezorgen (`last_order_delivery_time` hoort bij dit tijdvak) "Picnic is bezorgd · 18:52 · Bezorgd x min geleden", na 15 min weg. Eerst bleef de kaart staan tot het einde van het tijdvak. |
| v259 | Picnic "bezorgd" robuuster: Picnic-sensoren ook op entiteitnaam (als de vertaalsleutel ontbreekt), en bezorgd ook als `last_order_status` afgerond is en `last_order_slot_start` gelijk aan het tijdslot van vandaag. Na bezorgen springt het live tijdvak terug naar het tijdslot; dat gaf weer "Onderweg". |
| v260 | Kamers: opzij vegen over een hele verlichte kaart regelt de helderheid (vanaf de huidige stand, zoals Hue/Woning); op de balk beginnen = absolute stand. Op en neer = scrollen, tikken = kamer. Verlichte kaart heeft `touch-action: pan-y`, dus de tabbladwissel slaat hem over (de dunne balk was te lastig te raken en gaf een tabbladwissel). |
| v261 | Telefoon: geen datum meer onder de titel Kamers (`#kDate` verborgen), meer ruimte. |
| v262 | Privacy: vaste reservecoördinaten voor de buienradar verwijderd. Nu `_homeLL()`: `zone.home`, anders `hass.config`; zonder locatie geen radar. |
| v263 | Codecontrole, fouten opgelost (geen zichtbare wijzigingen behalve foutmeldingen die wegvallen): Auto-Pauze annuleert de herstartpoging; tabblad-vegen en enkele klik-luisteraars maar één keer koppelen (stapelden bij setConfig); caches leeg bij `_build`; timers (HomePod, kaart, camera) stoppen bij verlaten; weersverwachting alsnog aanmelden als de weer-entiteit later komt; vergelijkingen met `innerHTML` (svg/&) vervangen door eigen sleutel (meldingen, alarm, muziektegel, Kamers-chips); geschiedenis: laat antwoord overschrijft geen ander venster, geen volledig logboek bij lege lijst; kamernamen veilig in reguliere expressies (`reEsc`); hoescache begrensd en blob-URL's vrijgegeven; Picnic-ids ook zonder Picnic onthouden; Energie: geen valse waterlekmelding zonder watermeter; Nu: geen "NaN online", paneelaantal uit de echte panelen, zon-chip komt terug, grafieken direct na setConfig; geen "null" naar het HA-venster; themakleur alleen als een kaart van de app zichtbaar is; Auto-ring crasht niet zonder klimaat; camera-miniaturen alleen herladen bij nieuwe URL. |
| v264 | Vervolg codecontrole: Energie vraagt statistieken op in kWh/m³/W (`STAT_UNITS`) en rekent live meterstanden om (`toStatUnit`: Wh, MWh, L, kW); daggrenzen met kalenderdagen (`dayAdd`) rond zomer-/wintertijd (Nu, Energie, agenda; meerdaagse afspraak op kalenderdagen); Kamers: entiteiten per apparaat via een index (`_devEnts`) in plaats van het hele register per sensor; weervenster houdt een geopende radar vast bij verversen; thermostaatgeschiedenis haalt automatiseringen in porties van 40 op (te lange URL). |
| v265 | Bovenbalk (statusbalk) kleurt direct zodra een kaart verschijnt (`chromeApply` in elke `connectedCallback`). Sinds v263 wachtte hij op de vaste controles (0,5–10 s) en bleef zo lang licht. |
| v266 | Bovenbalk terug naar het gedrag tot v262 (gebruiker): op de telefoon altijd direct de kleur van de app, ook zonder zichtbare kaart. De beperking uit v263 ("alleen als een kaart zichtbaar is") is teruggedraaid. |
| v267 | Telefoon: poging om de scrollbalk van de HA-app te verbergen (`hideScrollbars`): vanaf de kaart omhoog door shadow roots elk verticaal scrollend element markeren (`data-thuis-sb`) en in diens root `::-webkit-scrollbar { display: none }` + `scrollbar-width: none` zetten; ook `html`/`body`. Werkt op de iPhone (gebruiker). |
| v268 | Telefoon: ook geen scrollbalk in de vensters (`.sheet` en alles erin). |
| v269 | Vensters: `-webkit-overflow-scrolling: touch` uitgezet op de telefoon; daardoor tekende iOS een eigen scrollbalk die `::-webkit-scrollbar` negeert. Soepel scrollen is op iOS 13+ standaard. |
| — | Testpagina `test/mock.html` en testscript `test/test.js` in de repo (controles, 17 screenshots, pixelvergelijking met `--vergelijk`). Git-geschiedenis opgeschoond: de oude reserve-coördinaten (tot v261) zijn in alle commits vervangen door een neutrale waarde. |
| v270 | Telefoon: ovenkaart "koelt af" compact en rustig oranje (ontwerp C) met een schatting "koel rond HH:MM" (afkoelen volgens Newton, uit metingen en geschiedenis). Thermostaattegel: "Op temperatuur" grijs, alleen het vinkje groen. Computer ongewijzigd (pixelvergelijking). |
| v271 | Telefoon: Wake on LAN-tegels op Thuis onder Bediening, tussen de lampen (computer- en servericoon). Uit = grijs, tik = wekken, "Wordt gewekt…" in blauw, aan (Ping-sensor) in lichtgroen. Vanzelf gevonden via de integraties Wake on LAN en Ping (zelfde ruimte); optioneel `wake_on_lan:` in de YAML. Computer ongewijzigd. |
| v272 | Telefoon: detailvenster voor computer/server (Wake on LAN): bovenin de historie van vandaag uit de Ping-sensor (balk, totaal, laatste sessies), klokje = 7 dagen, daaronder de aan-knop in de stijl van het lampvenster. "Wordt opgestart…" in plaats van "Wordt gewekt…". Nieuwe instelling `hide_lights` om lampen onder Bediening te verbergen. Computer ongewijzigd. |
| v273 | Telefoon: klokje in het venster van computer/server opent een tijdlijn zoals bij lampen en rolluiken: grafiek 24 uur aan/uit, "Opstarten gevraagd" met wie, "Aan" met opstarttijd en "Uit". Vervangt de 7-dagenbalken. |
| v274 | Telefoon: Wake on LAN-apparaten ook als pil in het kamervenster van hun ruimte (Aan/Uit/Wordt opgestart…); tik opent het computervenster, sluiten gaat terug naar de kamer. |
| v275 | `hide_lights` herkent nu ook het begin van een lampnaam ("Tuin" → "Tuinverlichting"), een los woord en de ruimte in HA (alle lampen in die ruimte). |
| v276 | Telefoon, Nu: scène in de stijl van HomeWizard met eigen tekeningen voor dag, schemer en nacht (`photo.dusk`/`photo.night`), Opwek en Zelfvoorzienend in de lucht, Net en Teruglevering onder het huis, bewegende leiding (paars afname, groen terug), gele lijn langs de regenpijp en glans op de panelen bij opwek. Dagcijfers uit het Energie-dashboard. Zonder schemer-/nachttekening en op de computer ongewijzigd. |
| v277 | Scène op Nu: ontbreekt een tekening, dan een andere tekening als reserve en anders alleen een lucht in de kleur van het tijdstip (geen kapot-plaatje-icoon). |
| v278 | Scène op Nu: leiding als T zoals HomeWizard; afname paars van links het huis in, teruglevering groen van het huis naar rechts. |
| v279 | Scène op Nu: de balk bovenin (achter klok en batterij) krijgt de kleur van de lucht; op de andere tabbladen weer de kleur van de app. |
| v280 | Scène op Nu: bewegende streepjes (afname, teruglevering, zon) via de Web Animations API, zodat ze ook op de iPhone lopen. |
| v281 | Scène op Nu: menu onderaan weer zichtbaar, compactere tekening, kleinere letters, live afname/teruglevering in watt, rustigere animatie die meeschaalt met het vermogen. |
| v282 | Opgewekt vandaag: valt de ECU-teller na zonsondergang terug naar 0 (of is hij onbereikbaar), dan de opwek uit de 5-minutenmetingen van vandaag (`_todayKwh`). Geldt voor de meter, de scène, Week en Jaar. |
| v283 | Scène op Nu (ontwerp C): huis hoger en compacter, dichter bij Opwek en Zelfvoorzienend; lichte gloed in de grond bij afname (paars) of teruglevering (groen). |
| v284 | Scène op Nu (ontwerp B): lijnen stoppen boven het dak, 0 W grijs, alles iets hoger, maantje in de titel na zonsondergang, zachtere gloed in de grond. |
| v285 | Scène op Nu: gele lijn langs de regenpijp weggehaald (de glans op de panelen toont de opwek al). |
| v286 | Nu (telefoon): 's nachts toont de eerste meter Morgen verwacht (kWh) in plaats van Opwekking nu 0 W; de zon staat weer in de titel. |
| v287 | Scène op Nu: Opwek links en Zelfvoorzienend rechts uitgelijnd, met hoekige lijntjes naar het dak (naar het voorbeeld van de gebruiker). |
| v288 | Scène op Nu: terug naar de opzet van vóór v287 (lijnen aan de binnenkant), Opwek en Zelfvoorzienend iets lager en dichter bij het dak. |
| v289 | Scène op Nu: Opwek en Zelfvoorzienend 8 px hoger, zodat de lijnen net boven het dak stoppen. |
| v290 | Kamers: een op Thuis weggeveegde apparaatkaart (bv. oven koelt af) verdween ook uit het kamervenster; nu niet meer. Kamerkaart: "59°" in plaats van "Nog 59°" bij een afkoelende oven. |
| v291 | Scène op Nu: kWh-waarden bij Opwek en Zelfvoorzienend dichter onder het label (iets hoger, meer ruimte boven het dak). |
| v292 | Oven: "koelt af" alleen nog boven 70° (was 50°); "koel rond" rekent ook tot 70°. |
| v293 | Nu (telefoon): grafiek Vandaag stopt 's avonds bij het einde van de opwek en heeft een strakkere schaal; dagtotaal naast "Vandaag"; in Opbrengst is alleen vandaag (of de aangetikte staaf) fel groen. |
| v294 | Opbrengst (telefoon): Maand loopt van de 1e tot en met de laatste dag van de maand en Week van maandag tot en met zondag (dagen die nog komen leeg), in plaats van de laatste 30/7 dagen. |
| v295 | Telefoon: het actieve tabblad onderin is lichtblauw (de kleur van Thuis) in plaats van wit. |
| v296 | Thuis: de chip Lampen telt de lampen in het hele huis (alle kamers), niet alleen de lampen onder Bediening. |
| v297 | Telefoon: apparaatkaarten (vaatwasser, oven, wasmachine, Stand-by-lijst) in dezelfde kleur, rand en gloedrand als de andere tegels, icoon in een rondje. |
| v298 | Apparaatkaarten: icoon weer zoals het was (zonder rondje); alleen rand, gloed en kleur gelijk aan de andere tegels. |
| v299 | Apparaatkaarten krijgen nu echt de tegelkleur, rand en gloedrand (de regel werd door de rustige telefoonstijl overschreven). Laad- en Picnic-kaart en de afkoelende oven houden hun eigen kleur. |
| v300 | Apparaatkaarten: nog sterkere regel (ook op id en in het kamervenster), zodat de tegelkleur altijd wint. |
| v301 | Nu: oranje bolletje in de paneelmelding blijft rond (niet meer platgedrukt). |
| v302 | Nu (scène): de twee meters zijn weg; onder Opwek staat klein "nu 1,24 kW" in groen (alleen bij opwek). |
| v303 | Nu: "nu …" strak onder de kWh (waarde als blok, vaste regelhoogte), "nu" wit, waarde groen. |
| v304 | Nu (scène): live "Zon" in het midden tussen Afname en Teruglevering; "nu …" bovenin weg. |
| v305 | Nu (scène): bovenin live Zon en Verbruik (zon + afname − teruglevering), onderin alleen Afname en Teruglevering; na zonsondergang "morgen X kWh" in de kop van Vandaag. Dagcijfers (`_fetchGridDay`) worden niet meer opgehaald. |
| v306 | Statusbalk: luchtkleur van Nu alleen als de Nu-kaart echt zichtbaar is (HA houdt soms een verborgen tabblad aan); de scène zet de balk bij elke update opnieuw. |
| v307 | Telefoon: één centrale kaartkleur (`--tile` #192c49 / `--tile2` #1c304f, `--card`, rand `--card-bd`), de kleur van de Rolluiken-chip, op alle tabbladen en in de vensters; statuskleuren blijven. Computer ongewijzigd. |
| v308 | v307 teruggedraaid op verzoek: kaarten weer in de vorige kleur (de nieuwe blauwe kaartkleur maakte vooral de grafiektegels te blauw). Niet opnieuw voorstellen. |
| v309 | Nieuw thema `glas` (ontwerp van de gebruiker, licht glas). Eerst Kamers 1:1: lichte lucht, witte glaskaarten (69 px, hoek 18), icoon in blauw vlak, crème kaart + oranje schakelaar + schuif met knop bij licht aan, "1 aan", rolluiktekst grijs, chips en tabbalk in glas. Standaard op Kamers (telefoon); `theme: donker` zet het terug. |
| v310 | Thema `glas` ook op Thuis (standaard, telefoon), 1:1 naar het ontwerp: diepblauwe lucht bovenin met witte titel, gekleurde ringen om de profielfoto’s, witte glaschips en -kaarten, meldingen als één regel (bel, aantal, eerste melding, pijltje; tik klapt de lijst uit), thermometer linksboven in de thermostaattegel en een witte stepper. Statusbalk `#23466b`. |
| v311 | Glas op Thuis: het blok Bediening (en Agenda) heeft geen eigen achtergrond meer; alleen de losse tegels zijn glas. |
| v312 | Glas op Thuis: onderkant van de achtergrond lichtblauw zoals Kamers (keuze A). |
| v313 | Glas op Kamers: bovenin dezelfde donkerblauwe lucht als Thuis met witte titel (iOS legt een donkere waas achter de statusbalk, die op de lichte bovenkant een grijze band gaf); chips iets witter; statusbalk overal `#23466b`. |
| v314 | v313 teruggedraaid op verzoek: Kamers weer met de lichte bovenkant (v312). Statusbalk op Kamers `#c6d9ee` met donkere tekst (`--app-header-text-color`), en een vaste strook in de luchtkleur achter de statusbalk (`env(safe-area-inset-top)`), zodat de lucht doorloopt. |
| v315 | Statusbalk bij glas: Thuis en Kamers zetten de balk bij elke update opnieuw (hooguit elke 1,5 s), zoals de scène op Nu; hij bleef soms in de kleur van het vorige tabblad. |
| v316 | Vaste strook achter de statusbalk op Kamers (v314) weer weg: die gaf een harde rand waar de inhoud onder verdween. |
| v317 | Proef statusbalk Kamers: bij een lichte glas-pagina ook `color-scheme: light` (html en meta), zodat iOS een zwarte klok gebruikt en geen donkere waas achter de statusbalk legt. |
| v318 | Statusbalk: na een kleurwissel stuurt het dashboard zelf een `theme-update` naar de HA-app (externalBus), zodat de app de nieuwe balkkleur overneemt (proef). |
| v319 | Statusbalk met Kiosk: de balk bovenin is de verborgen kopbalk van HA. De kleur wordt nu ook gezet op `home-assistant`, `home-assistant-main`, `ha-panel-lovelace` en `hui-root`, en de kopbalk in `hui-root` krijgt zelf de achtergrondkleur. |
| v320 | Oorzaak grijze balk gevonden: iOS legt in de donkere modus van de iPhone een donkere waas achter de klok (met de iPhone op licht kleurt de balk mee). De proeven v317–v319 (color-scheme, theme-update, kleur op HA-elementen) weer weggehaald. |
| v321 | Kamers (glas): de achtergrond begint bovenin exact in de balkkleur `#c6d9ee` (zonder blauwe vlek rechtsboven), zodat de balk naadloos in de pagina overloopt. |
| v322 | Thema `glas` nu op alle tabbladen (standaard): Nu, Energie en Auto met lichte lucht en witte glastegels (`GLASS2`); groepen zonder eigen vlak (Vandaag op Energie); Nu-scène: grond onder het huis loopt over in licht, cijfers donker. Statusbalk wordt ook op Nu/Energie/Auto bij elke update gezet. Computer ongewijzigd. |
| v323 | Thermostaattegel (glas) weer in de indeling van het origineel: groot getal linksboven, huisje rechts, status eronder, witte stepper; thermometer-icoon weg. Het ontwerp met icoonvlakken is afgewezen. |
| v324 | Op verzoek voorlopig weer donker als standaard (`theme` leeg = donker, pixelgelijk aan v308). Het glas-thema blijft beschikbaar met `theme: glas` per kaart. |
| v325 | Pillen (donker, telefoon, Thuis/Kamers/kamervenster) met glas-effect naar voorbeeld: subtiele rand in de eigen kleur, glanslijn bovenin, verloop licht→donker; uit = grijs glas. Alarm en waarschuwing ongewijzigd. |
| v326 | Pillen die uit staan doorschijnend (wit 3–7,5 %) in plaats van grijs, zodat actieve pillen beter opvallen (keuze A). |
| v327 | Pillen: uit nog doorschijnender (wit 1–4,5 %, geen schaduw); pillen zonder eigen kleur (zoals Beweging bij beweging) kregen geen achtergrond en krijgen nu amber glas (`var(--c, #ffb547)`). |
| v328 | Donker, telefoon, alle tabbladen (`TIDY`): maten gelijkgetrokken (hoek 20 px, binnenruimte 14/16 px, kolommen gelijk) en tegels met een zachte rand zonder blauwe gloed (keuze C). Statuskleuren (lampen aan, laden, alarm, Picnic, oven) houden hun gloed. |
| v329 | Wasmachinekaart (telefoon): tijdens het wassen stijgen kleine doorzichtige zeepbellen op aan de rechterkant (keuze A, niet bij pauze; uit bij "beweging beperken"). Icoon met animatie blijft. Testpagina: `was=1`, view `thuis-telefoon-was`. |
| v330 | Zeepbellen alleen bij wassen en spoelen; niet bij centrifugeren, pompen, drogen, kreukbescherming of pauze. |
| v331 | Apparaatkaart bij klaar (wasmachine, vaatwasser, oven; donker, telefoon) zacht groen: groene waas linksboven en dunne groene rand (keuze B). |
| v332 | Eigen venster voor bewegingssensoren (telefoon, ontwerp A): tik op de pil Beweging in het kamervenster → groot icoon (geel bij beweging), temperatuur/lux/aantal vandaag, tijdbalk van vandaag en de laatste 6 bewegingen met duur. Sluiten gaat terug naar de kamer. Test: `venster-beweging`. |
| v333 | Bewegingsvenster: klokje (geschiedenis 7 dagen: per dag tijdbalk en periodes met beweging, tussenpozen < 3 min samengevoegd) en schuiven over de tijdbalk toont het tijdstip en de dichtstbijzijnde beweging (witte lijn, label rechtsboven). Test: `venster-beweging-historie`. |
| v334 | Bewegingsvenster: tijdbalk hoger (34 px, in de geschiedenis 24 px), makkelijker om over te schuiven. |
| v335 | Uitgeschakelde kamers, lampen en rolluiken (donker, telefoon, overal) ~10% lichter (4% wit door de tegelkleur), voor meer contrast. |
| v336 | Vaatwasserkaart (telefoon): tijdens het afwassen stijgen zachte stoomwolkjes op aan de rechterkant (keuze A; niet bij pauze of gepland, uit bij "beweging beperken"). Testpagina `vaat=1`, view `thuis-telefoon-vaat`. |
| v337 | Fix: "Vaat is klaar" kreeg het groene klaar-effect niet (de id-regel `#dish` uit `TIDY` won); nu ook groen, net als de wasmachine en de oven. |
| v338 | Thuis (telefoon): actieve pillen (Lampen aan, Rolluiken dicht, Zon, Auto laadt, Regen) staan altijd vooraan; de rest in de vaste volgorde. |
| v339 | Camera op Thuis: valt de live-stream weg ("De WebRTC-stream kon niet worden gestart"), dan start hij vanzelf opnieuw (controle elke 10 s en bij terugkomen in de app). Lukt dat 3× binnen 2 min niet, dan 5 min stilstaande camerabeelden en daarna weer live. |
| v340 | Camera: de korte WebRTC-melding bij het opstarten wordt verborgen; zolang de stream opstart staat het laatste stilstaande beeld als achtergrond in plaats van zwart. Herstarten pas als de fout langer dan 10 s blijft. |
| v341 | Camera laadt weer vlot: niet meer herstarten zolang er beeld loopt, en bij terugkomen in de app de stream niet meer altijd afbreken (alleen na 3 s zonder beeld). |
| v342 | Thuis (telefoon, donker): bovenin een lucht in de kleur van het weer, met rustige wolken, regen, sneeuw, mist, onweer of sterren; de statusbalk kleurt mee. |
| v343 | Thuis (telefoon): de weerlucht loopt door tot halverwege de pagina, zodat onderin geen vlak donker stuk meer is. |
| v344 | Thuis (telefoon): pillen die aan staan zijn op de weerlucht doorschijnend glas met amber rand en tekst, in plaats van mosterdbruin. |
| v345 | Thuis: weer de donkere achtergrond van v341 (weerlucht en glaspillen van v342–v344 teruggedraaid op verzoek). |
| v346 | Standaardthema weer `glas` (licht) op alle kaarten, om te testen; donker blijft beschikbaar met `theme: donker`. |
| v347 | Standaardthema weer donker. |
| v348 | Thuis (telefoon): thermostaattegel zonder − en +, met thermometer, status en "Doel"; afvaltegel zonder kopje. |
| v349 | Thermostaattegel: groter gradenteken, status en Doel dichter bij elkaar; afvaltegel verticaal gecentreerd. |
| v350 | Thermostaattegel: "Doel" lijnt uit met de tekst "Verwarmt"/"Op temperatuur". |
| v351 | Afvaltegel: bij "Geen afval" staat de bak weer rechtsboven, zodat hij niet over de tekst valt. |
| v352 | Muziektegel: alleen de titel (loopt door als hij niet past), grotere afspeelknop. |
| v353 | Kamervenster: klimaattegel in het nieuwe ontwerp (past weer), HomePod-pil niet meer extreem breed en lange titel loopt door. |
| v354 | Lamptegels in ontwerp L: grote gloeilamp rechts die sterker gloeit naarmate de lamp feller staat, één kleur, overal gelijk uitgelijnd. |
| v355 | Lamptegels: lamp kleiner en links, met meer ruimte eromheen. |
| v356 | Lamptegels: gelijke achtergrond voor alle lampen die aan zijn, zachtere gloed; computer en server in dezelfde opzet als de lampen. |
| v357 | Lamptegels: geel vlak voor lampen die aan zijn (zoals de server groen), iconen iets kleiner. |
| v358 | Lampen schakelen in beeld direct (niet meer wachten op Home Assistant), vooral merkbaar op Thuis. |
| v359 | Thuis (telefoon): verjaardagkaart uit de agenda op de plek van de afvaltegel, weg te vegen zoals de muziekkaart. |
| v360 | Thuis (telefoon): agenda weggehaald (verjaardagen blijven werken). |
| v361 | Wasmachinekaart (telefoon) in het ontwerp van de gebruiker: resterende tijd groot, rechts klaartijd en waterverbruik (of de fase). |
| v362 | Wasmachinekaart (telefoon) exacter naar het ontwerp: vaste glanzende bellen en stofplooien in plaats van de bewegende bellen, maten en plaatsing zoals het voorbeeld. |
| v363 | Wasmachinekaart: achtergrond met een zachte berg stof rechts, zoals in het voorbeeld. |
| v364 | Wasmachinekaart rustiger: geen overlappende tekst meer, stof weg (alleen zachte gloed en drie bellen), ondertitel zonder "Bezig". |
| v365 | Wasmachinekaart (telefoon) volgens het stijlblad: actief blauw met fase-pil en klaartijd, klaar groen, storing oranje, aan grijs. |
| v366 | Wasmachinekaart (telefoon) naar het ontwerp van de gebruiker: diep donkerblauw met lichtinval rechtsboven, icoon + titel + programma + resterende tijd links, statuslabel (effen) + Klaar om rechts, balk over de hele breedte; geen scheidingslijn, bellen of gloed. Ook Gepland. |
| v367 | Wasmachinekaart (telefoon) exact naar het voorbeeld: kleinere letters zodat niets meer over elkaar loopt, nieuwe wasmachine (witte kast, ronde deur; wassen = was draait rond in klotsend water, centrifugeren = wazige ring), effen label zonder icoon, Klaar met "Sinds". |
| v368 | Wasmachinekaart: programmatekst even groot als "resterend" (12 px). |
| v369 | Wasmachinekaart: "Klaar 21:14" in plaats van "Klaar om", rechterkolom smaller. |
| v370 | Vaatwasserkaart (telefoon) in de stijl van de wasmachinekaart: nieuwe vaatwasser met borden in het venster, sproeiarm bovenin die water omlaag spuit (rustig tempo); standen Afwassen, Gepauzeerd, Gepland, Vaat klaar (Sinds), Storing, Aan. |
| v371 | Wasmachine- en vaatwasserkaart: tijd als "1 u 24" (niet "1:24"), icoon 44 px, geen tijd meer in het display van de vaatwasser (lichtstreepje), minder ruimte onder de balk. |
| v372 | Fix: in het kamervenster stonden de oude en de nieuwe apparaatkaart (vaatwasser/wasmachine) onder elkaar; nu alleen de nieuwe. |
| v373 | Fix: weggeveegde verjaardag (en muziek/Picnic) kwam bij het openen van de app terug, omdat de agenda dan nog niet geladen was. |
| v374 | Picnic-kaart (telefoon) in de stijl van wasmachine en vaatwasser (optie A): tijdvak groot, label Verwacht (zacht rood) / Onderweg (rood) / Bezorgd (groen), "Over 9 u" / "Nog 12 min", rode balk tijdens het tijdvak. |
| v375 | Picnic-kaart: tijdvak en "Bezorgd" 22 px in plaats van 27 px. |
| v376 | Picnic-kaart: meer ruimte tussen het busje en de tekst (20 px). |
| v377 | Fix: Picnic-busje bleef op de iPhone dicht op de tekst (bij krappe ruimte `.tight` werd de afstand 12 px); nu altijd 20 px. |
| v378 | Fix: weggeveegde verjaardag kwam later op de dag terug (sig veranderde als een agenda een keer niet laadde of de namen in een andere volgorde kwamen). Nu alleen terug bij een nieuwe dag of een extra jarige. |
| v379 | Picnic-balk volgt de live aankomsttijd ("Nog 3 min" = bijna vol) in plaats van het tijdvak. |
| v380 | Picnic-balk pas zichtbaar bij "Nog 5 min" of minder (loopt in 5 min vol). |
| v381 | Lampen, rolluiken en kamers die uit staan krijgen dezelfde blauwgrijze rand als thermostaat, afval en de apparaatkaarten. |
| v382 | Ovenkaart (telefoon) in de stijl van wasmachine en vaatwasser (optie A, gloed): oranje label en balk, resterende tijd groot, Klaar groen; "Koelt af" niet meer op de telefoon. Magnetron in dezelfde kaart. |
| v383 | Lamp-, computer- en servertegels: icoon in een ronde knop (optie B, aan = warm geel), en tik-reactie (tegel even iets kleiner) op lampen en rolluiken. |
| v384 | Fix: 's ochtends stond bij Vandaag en in Opbrengst nog de opbrengst van gisteren (ECU-teller nog niet gereset); een teller die sinds middernacht niet veranderd is telt nu als 0. |
| v385 | Kamervenster (telefoon): tik op de pil van een deur of raam, of op de lux-pil, opent een historievenster zoals bij Beweging (vandaag + klokje 7 dagen). Licht: grafiek met gewone schaal, hoogste, licht sinds, gemiddeld, wisselingen donker/schemerig/helder. |
| v386 | Telefoon, Nu: weer de tegel Mijn huis van v220–v228 (huis links; rechts Zonnepanelen, Huisverbruik en Net onder elkaar met stromende bolletjes; meters eronder). De scène met tekeningen alleen nog met `photo.scene: true`. Computer ongewijzigd. |
| v387 | Telefoon, Nu: tegel Mijn huis gebruikt `photo.house` (los huis) als die er is, anders `photo.image`. Meters Opwekking nu/Morgen verwacht en Opgewekt vandaag verborgen op de telefoon. |
| v388 | Telefoon, venster deur/raam: titel opgeschoond (dubbele woorden weg, los "Deur"/"Raam" weg als de naam het al bevat) en de kamer als ondertitel in plaats van achter de titel; de stand staat al onder het icoon. |
| v389 | Weggeveegde kaarten (verjaardag, muziek, Picnic, apparaten) worden ook in Home Assistant bewaard (`frontend/set_user_data`, sleutel `thuis-verborgen`) en bij het openen samengevoegd. Oorzaak: de app wisselt tussen het adres thuis en het adres van buiten, elk met een eigen localStorage, waardoor een weggeveegde kaart onderweg terugkwam. |
| v390 | Telefoon, Nu: kaarten onder Mijn huis verfijnd. Vandaag met dagcijfers (opgewekt, nu, teruggeleverd uit `_fetchGridDay`); Opbrengst met drie cijfers (totaal, gemiddeld, beste), week zonder as, ronde staven, lege dagen als laag streepje; Panelen per dakkant (`.mside`/`.mpg`), donkere tegels die van onderen vollopen met amber naar vermogen, zwak paneel met oranje rand. Computer pixelgelijk. |
| v391 | Nu: een `</div>` te veel na de tegel Mijn huis (sinds v386) sloot het raster te vroeg af, waardoor de kaarten eronder zonder tussenruimte tegen elkaar stonden. Weggehaald: weer 10 px tussen de kaarten; computer weer gelijk aan v385. |
| v392 | Telefoon, Nu: panelen weer in de oude stijl (oranje tegels met rasterlijnen en gloed naar vermogen, oranje label bij een zwak paneel); de indeling per dakkant blijft. |
| v393 | Nu: het venster bij tikken op het huis gebruikt `photo.detail`, en bij ingestelde scènetekeningen de standaardfoto (waar de paneelvlakken bij horen) in plaats van de dagtekening; lukt die niet, dan de dagtekening zonder paneelvlakken (die lagen ernaast). |
| v394 | Telefoon, Nu: het huis in Mijn huis is niet meer aanklikbaar. Nieuw `photo.house_panels` (hoeken in % van het plaatje): de panelen op het losse huis lichten amber op, sterker naarmate het vermogen hoger is (`#mHp`, `--hp` = vermogen / `max_power`); zonder opwek uit. |
| v395 | Telefoon, Nu: de panelen op het losse huis als raster van losse vakken (`photo.house_grid`, standaard 3 × 2; nummers uit `photo.panels` of `photo.house_numbers`), elk vak gloeit oranje zoals zijn paneeltegel (`--p`), met lichte randjes, zoals vroeger op de foto. |
| v396 | Telefoon, Nu: zonder `house_panels` toont Mijn huis dezelfde foto als de computer (`photoSrc`: `detail`, bij scènetekeningen de standaardfoto) met dezelfde paneelvlakken uit `photo.panels` en dezelfde gloed (`_mPhoto`, `#mPs`, zonder labels). |
| v397 | Telefoon, Kamers: kamerkaarten die uit staan in de kleur en rand van de tegels op Nu (`#132036`→`#0f1828`, rand `rgba(130,170,255,.12)`); lamp- en rolluiktegels blijven zoals ze waren. |
| v398 | Telefoon, Kamers: de statusregel toont alleen wat afwijkt: "1 aan" bij licht, geen "Uit" en geen "Open" (rolluiken) meer, een open raam of deur oranje vooraan (`.ko`); de helderheidsbalk en het opzij vegen om te dimmen zijn weg (geen `.ksl`/`.sl` op de telefoon). Computer ongewijzigd. |
| v399 | Telefoon, Nu: Vandaag toont rechtsboven "3,8 kWh opgewekt" (geen verwacht/teruggeleverd/nu meer), daaronder "Zelfvoorzienend vandaag" met groen percentage, balk (groen = eigen zon, paars = net) en kWh van zon en net (opgewekt − teruggeleverd tegenover afname uit `_fetchGridDay`). Met de vinger door de grafiek schuiven (pointer-events, `touch-action: pan-y`). Computer ongewijzigd. |
| v400 | Telefoon, Nu (ontwerp van de gebruiker): Mijn huis zonder kopje; daaronder twee tegels: "Vandaag opgewekt" (kWh, label +/−% t.o.v. gisteren, gisteren in kWh) en "Zelfvoorzienend" (groene ring met %, kWh zon/net). De zelfvoorzienend-balk en "opgewekt" in de kop van Vandaag zijn weg; schuiven door de grafiek blijft. Computer ongewijzigd. |
| v401 | Telefoon, Nu: de grafiek Vandaag toont weer het dagtotaal naast de titel en rechts de verwachting ("verwacht X kWh", na zonsondergang "morgen X kWh"). |
| v402 | Telefoon, Nu: bij de grafiek Vandaag geen dagtotaal meer naast de titel (staat in de tegel erboven) en rechts altijd de verwachting van vandaag met het stippellijntje, ook na zonsondergang (niet meer "morgen"). |
| v403 | Telefoon, Nu: Opbrengst met volle groene staven (vandaag amber), alleen de bovenkant afgerond, en "kWh" achter alle drie de cijfers. Computer ongewijzigd. |
| v404 | Telefoon, Nu: Opbrengst bij Week compacter (grafiek 176 px, schaal tot net boven de hoogste dag, minder lege ruimte boven de staven) en de dag van vandaag vet en wit onder de staaf. |
| v405 | Telefoon, Nu: tegel "Vandaag opgewekt" zonder zonnetje, gelijk aan de tegel "Zelfvoorzienend". |
| v406 | Telefoon, Nu: ring Zelfvoorzienend toont het net in paars (`--grid-in`) in plaats van grijs; bolletje "net" ook paars. |
| v407 | Telefoon, Nu: onder de titel de status van de panelen (bolletje + "Alle panelen online"/"In rust"/aantal online, 14 px, uitgelijnd met "Zonnepanelen") in plaats van de datum; status rechtsboven in Mijn huis verborgen. |
| v408 | Telefoon, Nu: minder ruimte bovenin: lege kopregel in Mijn huis weg, status 3 px onder de titel, 16 px tot de tegel. |
| v409 | Telefoon, Nu: kop nog compacter (status direct onder de titel, regelhoogte 16 px, 12 px tot de tegel). |
| v410 | Telefoon, Nu: status dichter onder de titel (`#date` margin-top −3 px). |
| v411 | Telefoon, Nu: status 's avonds "Panelen in rust" (was "In rust"). |
| v412 | Telefoon, Nu: iets meer ruimte tussen titel en status (3 px) en een witregel (24 px) tot de eerste kaart. |
| v413 | Telefoon, Thuis: laadkaart in de opbouw van wasmachine/vaatwasser (ontwerp gebruiker, teal): huidige auto-icoon met ringen uit de bliksem en gloed (optie B), naam (`car_name` of apparaatnaam), "Laden · Thuis", groot %, "± resterend", rechts label, kW en "Klaar"; gepauzeerd/aangesloten grijs. `_evWx`. |
| v414 | Telefoon, laadkaart rustiger: onder de naam "Nog 8 u 44" i.p.v. "Laden · Thuis", groot alleen het percentage; klasse `.wx.evx` (de klasse `.ev` van de agenda gaf extra ruimte), kaart even hoog als de wasmachine. |
| v415 | Telefoon, laadkaart: icoon weer auto + laadpaal met lichtpuls door de kabel (`.evp`), kolom 56 px; label helderder teal `#12B5A2`; pil Auto toont met laadkaart in beeld de actieradius (`_carRange`, `car_range` of sensor in km bij het apparaat van `car_battery`). |
| v416 | Telefoon, laadkaart: icoon = auto zonder bliksem-rondje + kleine wallbox dicht ernaast; tijdens laden stromen lichtbolletjes (`animateMotion`) door de kabel naar de laadpoort, die oplicht (optie B uit bewegende mockup). |
| v417 | Telefoon, laadkaart: icoon = huidige auto met bliksem + laadkabel aan de zijkant met lichtpulsen (optie A); wallbox weg; icoon even groot als de wasmachine (44 px kolom), tekst lijnt uit. |
| v418 | Telefoon, laadkaart naar het ontwerp van de gebruiker: getekende groene Seal van voren met breed dak en wallbox (`EVSEAL_ON`/`EVSEAL_OFF`, verlopen `evs*`), gloeiende rand en kabel met lichtpuls tijdens laden, grond-gloed; icoon 76 px; tijd lichtblauw; percentage 30 px. |
| v419 | Telefoon, kamervenster met de laadpaal (Oprit): alleen de nieuwe laadkaart met de knoppen Laden/Pauze/Stop; de oude opmaak stond er dubbel boven (`.evone .was.xchg:has(> .wx)`). |
| v420 | Telefoon, laadkaart: getekende Seal standaard in mint (lichte mintgrijze lak); `car_color: mint | wit | groen` (`evPaint`/`EVPAINT`). |
| v421 | Telefoon, laadkaart: Seal opnieuw getekend naar foto's van de gebruiker (smalle scherpe koplampen met ledlijn, puntige inlaten met V-lichtstrepen, zwart glazen dak, dunnere stijlen, spoiler); laadkabel loopt achter de auto de flank in; onder de naam "8 u 44 resterend" (zoals de wasmachine). |
| v422 | Nu: opbrengst per dag (Opbrengst week/maand/jaar en "t.o.v. gisteren") uit uurstatistieken van de ECU-teller (`dayKwh`): hoogste punt nadat de teller die dag verandert. Eerder de stand aan het einde van de dag, die na een reset van de ECU na zonsondergang te laag was (za 0,1 i.p.v. 4,4 kWh). |
| v423 | Telefoon, Thuis: vluchtkaart `#flt` (`_updFlight`, ontwerp B): afspraak met vluchtnummer vandaag; routelijn met vliegtuigje, tijden, Onderweg/Gepland/Geland, vertraging oranje; live uit Flightradar24 (`_fr24`, `sensor.*additional_tracked`, vlucht automatisch via `text.*add_track`), anders agendatijden. Klasse `.wx.flx` (niet `.fl`). Testpagina `vl=1|laat|plan|land|agenda`. |
| v424 | Vluchtkaart: het invoerveld van Flightradar24 heet `text.flightradar24_add_to_track`; werd niet gevonden, dus de vlucht werd nooit gevolgd en er kwamen geen live gegevens. |
| v425 | Vluchtkaart: weggeveegd blijft weg tot de stand verandert (gepland → onderweg → geland); sig bevat nu de stand. |
| v426 | Vluchtkaart: laatste live gegevens bewaard (localStorage `thuis-vlucht`), zodat de kaart na de landing "Geland" met de echte tijd houdt als Flightradar24 de vlucht uit de lijst haalt (auto-cleanup). |
| v427 | Vluchtkaart: alleen live gegevens van de vlucht die bij de afspraak hoort (geplande vertrektijd binnen 12 uur), niet die van een volgende dag met hetzelfde nummer. |
| v428 | Vluchtkaart: logo van de maatschappij in een wit vlakje (`airline_logo`, standaard pics.avs.io, `{code}` = IATA), anders een opstijgend vliegtuig van opzij; regel met hoogte/snelheid/toestel weg; eerder landen groen (`b.fder`), vertraging oranje (`b.fdlt`). |
| v429 | Vluchtkaart: logo's standaard van Google Flights (vierkant beeldmerk, bijv. KLM-kroontje) i.p.v. pics.avs.io (breed woordlogo, te klein in het vlakje); 5 px ruimte in het witte vlak. |
| v430 | Vluchtkaart: vliegtuigje op de routelijn groter (28 px) en precies op de lijn gecentreerd. |
| v431 | Vluchtkaart: vliegtuigje zonder CSS-rotatie (in de svg gedraaid en gecentreerd; Safari zette het te hoog), rand in de kaartkleur zodat de lijn er niet doorheen loopt, balk stopt bij de staart; bij Geland geen stippellijn. |
| v432 | Vluchtkaart: na de landing stuurt Flightradar24 de vlucht soms zonder tijden; ontbrekende velden worden aangevuld uit `thuis-vlucht`, zodat de kaart niet terugvalt op de agendatijden. |
| v433 | Vluchtkaart: tijden in de lokale tijd van de luchthaven (vertrek/aankomst, `airport_*_timezone_offset`); bij Geland groot de landingstijd + "geland"; tik opent de vlucht in Flightradar24 (callsign). |
| v434 | Thuis: pil Rolluiken telt alle rolluiken uit de kamers (net als Kamers), niet alleen de rolluiken onder Bediening (`covers` in de YAML). |
| v435 | Geschiedenis rolluik/lamp: `significant_changes_only=0`, zodat ook positiewijzigingen zonder statuswissel (bv. 28% dicht met de handzender, status blijft open) in lijst en grafiek staan; huidige stand als laatste punt. |
| v436 | Telefoon, kamervenster: tik op een losse temperatuursensor (`#rmTh[data-tmo]`) opent venster `mo` met temperatuur (`_updTempSheet`, `_tempSvg`): hoogste/laagste/vocht, lijngrafiek met schuiven, met ‹ › door de laatste 7 dagen bladeren; klokje = 7 dagen (`_tempLog`). `_moKind` = temp bij device_class temperature. |
| v437 | Temperatuurvenster: huidige temperatuur groot (44 px, `.most.tbig`). |
| v438 | Nu (telefoon): panelen als echte zonnepanelen (zilveren lijst, cellen); per dakkant staand of liggend via `panel_orientation`. |
| v439 | Liggende panelen even groot als staande (gedraaid), 3 per rij. |
| v440 | Energie (telefoon) opnieuw: ontwerp G met periodekiezer bovenin (Nu/Dag/Week/Maand/Jaar, terug in de tijd), per soort een kaart met grafiek om door te schuiven, maandblok met kostenhistorie, exacte kleuren; geen Net nu. Computer ongewijzigd. |
| v441 | Energie (telefoon): vergelijken met dezelfde dagen vorig jaar; venster "Kosten en verbruik" met schakelaar Kosten/Verbruik (per soort, maanden en jaren) en verbruik in de verdeling. |
| v442 | Kosten en verbruik: staven niet meer afgerond op de overgangen (gestapeld en bij de nullijn). |
| v443 | Energie (telefoon): grafieken bijna over de hele kaartbreedte en scherpe lijnen bij 5-minutengegevens. |
| v444 | Energie (telefoon): schaal van de grafieken past strak om de gegevens (zoals de oude app). |
| v445 | Energie: schaal nog strakker (tot 6 vakken), bijv. 520/−500 W → 600 … −600 in plaats van 1.000 … −500. |
| v446 | Energie: grafieken zoals de oude app: minder hulplijnen (500 · 0 · −500), stroom vloeiender (15 min gemiddeld), geen piek door de live waarde aan het eind. |
| v447 | Energie: afname/teruglevering benoemd, grafieken compacter met eenheden, waarden bij de gekozen staaf en vergelijken op twee regels. |
| v448 | Energie: vakje bij het schuiven staat naast de lijn en bedekt het rondje niet meer. |
| v449 | Energie: schuiven toont de waarde in de kop van de kaart in plaats van een vakje in de grafiek (keuze A). |
| v450 | Kosten en verbruik rustiger (keuze A): één groot getal met één vergelijking, soorten eronder, Vergelijken ingeklapt. |
| v451 | Apparaatkaarten (telefoon): bij klaar is de balk echt helemaal vol (stopte eerst net voor het eind). |
| v452 | Energie: het kostenblok onderaan springt mee met de periodekiezer (vandaag, gisteren, deze week, maand, jaar) en vergelijkt met dezelfde periode vorig jaar. |
| v453 | Energie: kostenblok bovenaan, sluipverbruik/aansluiting als duidelijke kaart, schakelaar "Kosten | Verbruik" in het venster. |
| v454 | Energie: weer de strak meeschalende grafiekschaal (zoals v445). |
| v455 | Energie: tarieven per datum (`tariffs`), zodat vorig jaar met de prijzen van toen en 2027 zonder salderen wordt berekend. |
| v456 | Apparaatkaarten (wasmachine, vaatwasser, oven, laden) in de nieuwe indeling: status onder het programma, tijd groot rechts, dunnere balk, klaar groen, storing oranje. Picnic en vlucht ongewijzigd. |
| v457 | Vaatwasser klaar: "Sinds …" toont het echte tijdstip waarop hij klaar was (niet meer de eindtijd-sensor, die na afloop een tijd in de toekomst kon geven). |
| v458 | Ovenkaart (telefoon): warme oranje gloed, "Voorverwarmen" met 145° → 200° en daarna "Bakken", volledige naam "Boven-/onderwarmte". |
| v459 | Energie (telefoon): de oranje melding "Hoge piek op je aansluiting" is weg (staat al onderaan); de waterlekmelding blijft. |
| v460 | Energie (telefoon): gas tegenover buitentemperatuur: Dag/Week "buiten gem. 6°" (Week ook per dag), Maand/Jaar "8% zuiniger bij zelfde weer" (graaddagen, zonder basisverbruik); bij schuiven de temperatuur van die dag. |
| v461 | Energie: buitentemperatuur ook zonder langetermijnstatistiek (historie) en anders uit het weer van HA; bij Week en Jaar alle dagen/maanden onder de staven. |
| v462 | Energie: gas weer rustig (geen temperatuur of vergelijking in de kop; bij Dag geen tekst onder het getal), temperatuur alleen onder de dagen bij Week en bij het schuiven; waterlekmelding weg. |
| v463 | Camerascherm op de telefoon: live beeld met wisselen tussen camera's, en de gebeurtenissen van 7 dagen (persoon, auto, pakket, aanbellen, dier, beweging) als lijst of tijdlijn, met filter. |
| v464 | Camerascherm: plaatjes per gebeurtenis uit UniFi Protect (via de media-browser van HA); zonder plaatje één icoon. |
| v465 | Camerascherm: tik op een gebeurtenis speelt de opname van UniFi af in het grote beeld, met "Terug naar live". |
| v466 | Camerascherm: afspelen robuuster (adres met geldigheid, video pas daarna laden) en een melding met de reden als een opname niet afspeelt. |
| v467 | Camerascherm: geen label "Opname …" meer in het beeld; "Terug naar live" staat in de balk naast de tijd (die tijdens het afspelen de tijd van de opname toont). |
| v468 | Camerascherm: iconen in de app-stijl (persoon blauw, beweging, auto, nieuw: pakket, bel, pootje) in de lijst, de tijdlijn en bij de camera bovenaan. |
| v469 | Camerascherm: geen "Live"-label meer in het beeld. |
| v470 | Camerascherm: kop met icoon, naam en Live weg; camerakeuze als ronde kiezer (stijl Energie); camera-icoon uit de balk weg. |
| v471 | Camera als venster (zoals lamp/rolluik): live beeld, Recent van alle camera's, geschiedenis zoals bij beweging (klokje), Alles in Protect. |
| v472 | Alles in Protect opent de Protect-app (`unifi-protect://`). |
| v473 | Camera: afspeelknopje op de plaatjes netjes gecentreerd (pijltje stond te hoog). |
| v474 | Alles in Protect als gewone link in een nieuw venster (de HA-app hield de vorige manier tegen). |
| v475 | Alles in Protect opent de website van UniFi (de HA-app op iOS houdt `unifi-protect://` tegen). |
| v476 | Camera: geen link meer naar Protect, alleen de hint "Bekijk de volledige historie in de Protect-app". |
| v477 | Camera: titel "Camera's", geen ondertitel; blauwe achtergrond alleen bij de opname die speelt. |
| v478 | Camera: in Recent van een deurbel alleen het aanbellen (geschiedenis toont alles). |
| v479 | Camera: plaatjes sneller (alvast op de achtergrond laden, weg naar UniFi-map onthouden, eerst de 5 nieuwste). |
| v480 | Energie (telefoon): kostenblok weer onderaan, met "incl. vaste kosten". |
| v481 | Tabblad Kamers: icoon met vier vakjes in plaats van de bank. |
| v482 | Lamp- en rolluiktegels in volle kleuren (lamp aan goudgeel, rolluik dicht blauw). |
| v483 | Lampgeel #F5CE55; pillen op Thuis met zachte tint in de kleur van de tegels. |
| v484 | Matte stijl op de telefoon: centraal kleurenpalet, effen vlakken zonder verloop/gloed/randen, volle kleuren voor lampen en rolluiken, lijn-iconen op kamers/lampen/rolluiken, nieuwe schakelaars, rustige navigatiebalk. |
| v485 | Teruggezet naar v482 (v483 en v484 ongedaan gemaakt). |
| v486 | Lamptegel aan: originele gele lamp in een goud rondje, zoals het rolluik. |
| v487 | Bedieningskaarten: subtiele rand van 1 px in een lichtere tint van de eigen kleur, ook bij aan. |
| v488 | Statuspillen (Thuis, Kamers): effen getinte vlakken met rand van 1 px, statustekst in de accentkleur; geen verloop, glans of gloed. |
| v489 | Kamers: kamerkaart met licht aan in de stijl van de lamptegels op Thuis (vol goud). |
| v490 | Apparaatkaarten effen getint per status met rand van 1 px, statustekst en balk in de accentkleur; meldingen effen; alarm blijft rood. |
| v491 | Neutrale kaarten (bezig/aan/gepland, meldingen, Picnic) in de ondergrond en rand van thermostaat/afval. |
| v492 | Laden, storing en oven zonder tint; klaar houdt groen. Bediening uit in de kleur van thermostaat/afval. |
| v493 | Computer/server aan: volle groene kleur (`#5aa882`, donkere tekst). |
| v494 | Rookmelder: detailvenster (ring in statuskleur, batterij/wifi/vervangen, Laatste controle, geschiedenis 7 dagen). |
| v495 | Nest Protect-icoon in het rookmeldervenster en de pillen (alleen Nest/Google). |
| v496 | Nest Protect-icoon: witte streep over de lichtring weg. |
| v497 | Wake on LAN: "Opstarten…" in plaats van "Wordt opgestart…". |
| v498 | Pillen in het kamervenster in de stijl van de statuspillen. |
| v499 | Picnic-kaart in de indeling van de andere apparaatkaarten; rode balk blijft. |
| v500 | Rolluik (open): dun randje om het icoonrondje. |
| v501 | Licht aan in effen donkergeel (`#4a3c17`, rand `#7a6226`, wit/`#FFD54F`, schakelaar `#F4B92E`) op Kamers, Thuis en in het kamervenster (keuze Y2). |
| v502 | Pil Lampen bovenaan (Thuis, Kamers) in hetzelfde donkergeel (`#4a3c17`, rand `#7a6226`, tekst `#FFD54F`). |
| v503 | Groen en blauw in dezelfde stijl als het geel (keuze B): server/PC aan `#21462f`/`#3f7d57`/`#8BE6AC`, rolluik dicht `#203a66`/`#4469a8`/`#A9CAFF`, witte naam; ook de pillen Rolluiken/Regen en de server-/opstartpillen in het kamervenster. |
| v504 | Geel van licht aan iets lichter en frisser (`#56491a`, rand `#8f7430`, rondje `rgba(255,222,110,.42)`), in balans met groen en blauw (keuze B). |
| v505 | Advies ChatGPT (keuze A): geel warmer en minder verzadigd (`#57461f`), server/PC aan gedempter groen (`#1e3b2b`), randen van actieve kaarten ~25% minder zichtbaar (geel `#806637`, groen `#33604a`, blauw `#3a5d96`); ook in de pillen. |
| v506 | Rondje achter de lamp (licht aan) ~10% donkerder (`rgba(255,222,110,.34)`). Kleurstelling hiermee vastgesteld (gebruiker). |
| v507 | Rondje achter de actieve lamp nog iets donkerder (`rgba(255,214,100,.24)`). |
| v508 | Rondje achter de actieve lamp nog donkerder (`rgba(255,214,100,.12)`): bijna de kaartkleur, de lamp valt er nu duidelijk uit. |
| v509 | Rondje achter de server/PC (aan) even donker als bij de lampen (`rgba(95,215,140,.12)`). |
| v510 | Rondje achter een dicht rolluik even donker als bij lampen en server (`rgba(110,160,255,.12)`). |
| v511 | Gereedmelding (apparaat klaar) in hetzelfde groen als server aan (`#1e3b2b`, rand `#33604a`, tekst en balk `#8BE6AC`). |
| v512 | Computer/server tijdens opstarten blauw (zoals rolluik dicht) in plaats van groen. |
| v513 | Thermostaattegel: warm water (Toon `burner_info` 2) toont een rode kraan, "Warm water" en daaronder "al X min" (uitgelijnd), in plaats van status en doel. |
| v514 | Zachtere gloed om de avatars (aanwezigheid), keuze A: `0 0 7px -2px` in plaats van `0 0 16px -2px`. |
| v515 | Advies ChatGPT: tabbalk donker en bijna dicht (geen bruine gloed meer van gele tegels), temperatuur 5% kleiner, voortgangsbalk iets meer contrast. Vluchtkaart in de opbouw van de andere kaarten (ontwerp G): bestemming, groot de landingstijd, routelijn; geland = groen. |
| v516 | Tabbalk in Liquid Glass-stijl (keuze E, naar een voorbeeld van de gebruiker): blauwgrijs glas met glansrand, gekozen tabblad donker verzonken in lichtblauw, de andere wit. |
| v517 | Nieuwe Auto-pagina op de telefoon: eigen autofoto groot, accu en bereik, glazen snelknoppen (slot, klimaat, ramen, kofferbak) en een lijst die laden, klimaat, banden, deuren, locatie en laadkosten als venster opent. |
| v518 | Auto-pagina: vensters sluiten weer met het kruisje en door ernaast te tikken (aanraken ging door naar de pagina eronder); de autofoto is weer helemaal zichtbaar (geen vervaging meer aan de randen). |
| v519 | Auto-vensters in de stijl van de andere vensters (klimaat zoals de thermostaat, laden zoals de lamp, banden en deuren, vergrendeling); Rounded-iconen in de Auto-lijst (speld voor locatie); Auto-pil op Thuis toont alleen km en staat vóór Zon als er geen zon-opbrengst is. |
| v520 | Auto-pagina zoals Tesla: lijst Laden, Klimaat, Bediening (slot, deuren, ramen, op afstand), Locatie, Banden; Laadkosten weg (staat in Laden); vensters met dezelfde effen achtergrond; auto kleiner. |
| v521 | Auto: vergrendelen direct, ontgrendelen en kofferbak openen met een tweede tik in de app zelf (geen tussenscherm van Home Assistant meer). |
| v522 | Auto: ontgrendelen en kofferbak openen met één tik (geen tweede tik meer). |
| v523 | Auto: snelknop Vergrendeld vergrendelt/ontgrendelt direct; snelknop Kofferbak alleen als de kofferbak op afstand open kan. |
| v524 | Auto-pagina (telefoon): versienummer klein onderaan, om te zien of de nieuwste versie geladen is. |
| v525 | Auto: snelknoppen Claxon en Lichten erbij, Ramen eruit (ramen sluiten blijft in Bediening). |
| v526 | Auto: snelknop Kofferbak verwijderd. |
| v527 | Thuis (telefoon): de Auto-pil heeft als icoon de Seal van de laadkaart. |
| v528 | Thuis: het Seal-icoon in de Auto-pil in de Rounded-stijl van de andere iconen, met zichtbare banden. |
| v529 | Energie (telefoon): geen zwarte randen meer links naast de periodekiezer (de strook erachter is doorzichtig). |
| v530 | Thermostaat (telefoon): effen achtergrond zoals de andere vensters, oranje boog bij verwarmen; nieuwe geschiedenis per dag (lijn met doel, ketel aan, programma's, wijzigingen van die dag). |
| v531 | Thermostaat-geschiedenis (telefoon): schuiven door de grafiek loopt soepel (houdt de vinger vast, zoals het temperatuurvenster) en het bolletje van nu verdwijnt tijdens het schuiven. |
| v532 | Vluchtkaart (telefoon) als Live Activity (ontwerp D): kop met logo, vluchtnummer en status, route groot (AMS → BCN met Nederlandse stadsnamen) met de lijn en "nog …" ertussen, onderin vertrek- en landingstijd. |
| v533 | Vluchtkaart (telefoon) weer in de opbouw van de apparaatkaarten (H1): rechts groot hoe lang nog met de landingstijd en afwijking, onderin de balk met een vliegtuigje. |
| v534 | Nu (telefoon): zonadvies onder Vandaag opgewekt/Zelfvoorzienend: verwachte zon per uur en de beste tijd om te wassen of te laden (overdag vandaag, daarna morgen). |
| v535 | Camera (telefoon): plaatjes in Recent robuuster ophalen uit UniFi Protect (tijd uit het event-id, plaatje-adres zelf maken, onthouden map vernieuwen, ondertekend adres als terugval). |
| v536 | Camera (telefoon): tik op "Recent" toont een diagnose per camera (wat er in de mediabron van UniFi Protect gevonden is, gekoppeld en geladen); laden ook zonder `fetchWithAuth`. |
| v537 | Camera: diagnose toont ook de nieuwste gebeurtenis in de mediabron en het tijdverschil van de nieuwste detecties. |
| v538 | Camera: ook de map "Last 24 Hours" van UniFi Protect ophalen (de nieuwste gebeurtenissen ontbraken in "Last 7 Days"); gevonden plaatjes blijven ook na verversen staan. |
| v539 | Weervenster vernieuwd (ontwerp A): samenvatting, regen komende 2 uur, per uur, regenkans per dag en tegels voor wind, zon, vochtigheid, luchtdruk, zicht en neerslag. |
| v540 | Nu (telefoon): geen % na een donkere dag, Zelfvoorzienend met "eigen zon"/"van het net", zonadvies zonder advies bij weinig zon, verwachting overal uit dezelfde bron. |
| v541 | Nu (telefoon): zonadvies alleen bij zonnig of wisselend weer, met een kleinere kop en lagere staafjes. |
| v542 | Nu (telefoon): Vandaag opgewekt met balk t.o.v. de verwachting; de pagina toont bij openen meteen de laatste gegevens. |
| v543 | Sneller openen: Energie toont meteen de laatste gegevens; Thuis meteen de agenda (verjaardag, vlucht) en de weersverwachting. |
| v544 | Nu (telefoon): grafiek Vandaag toont in blauw wat je zelf van je zonnestroom gebruikt, met het percentage erboven (zoals Homey). |
| v545 | Nu (telefoon): "zelf gebruikt" weer uit de grafiek Vandaag gehaald (te druk). |
| v546 | Lettertype overal (telefoon en computer): systeemletter SF Pro (iPhone/Mac), Segoe UI (Windows) via `FONT`/`FONTCSS`; was Roboto van HA. |
| v547 | Kruisje (✕) in de vensters weer even groot: sluitknoppen houden de letter van HA (SF Pro tekent ✕ kleiner). |
| v548 | Neutrale en uitgeschakelde kaarten op Thuis/Kamers lichter (`#1a2740`→`#162236`, rand `#34465F`). |
| v549 | v548 teruggedraaid (gebruiker: te licht); weer `#132036`→`#0f1828` zoals de tegels op Nu. |
| v550 | Vensters op de telefoon donkerder: `#0a111d` (was `#111827`), zo donker als de pagina, zodat kaarten die uit staan loskomen (keuze B). |
| v551 | Vluchtkaart (telefoon, keuze A): gate achter de status uit Flightradar24 (gepland = vertrekgate, onderweg = aankomstgate, geland = bagageband, anders aankomstgate); alleen als die bekend is. |
| v552 | Vluchtkaart (telefoon): gate als geel bordje (zoals Schiphol) rechts onder de grote tijd; gepland vertrekgate, onderweg/geland aankomstgate (geen bagageband); onderweg de landingstijd naast de status. |
| v553 | Vluchtkaart (telefoon, keuze A): vliegtuigje op de voortgangsbalk 28 px (was 22), precies in het midden van de balk. |
| v554 | Vluchtkaart (telefoon): bordje "Gate D7" zoals Schiphol (woord Gate gewoon, code vet); geland met gate: "Geland · Op tijd" (of de afwijking) naast de status, rechts alleen tijd en bordje. |
| v555 | Rolluikenvenster (telefoon, keuze A): tik op de pil Rolluiken (Thuis en Kamers) = venster met alle rolluiken als ramen (3 naast elkaar), Alles open/dicht, tik = open/dicht/stop, omhoog/omlaag vegen = stand; volgorde via `cover_order`. |
| v556 | Rolluikvenster (telefoon, keuze B): schuif licht doorschijnend `rgba(255,255,255,.09)` met randje; viel weg op de donkere vensters van v550. |
| v557 | Rolluikvenster (telefoon, keuze A): stijl van het lampvenster met blauw licht (`.sheet.cvsh`), donkere schuif, knoppen 72 px; vervangt de lichte schuif van v556. |
| v558 | Rolluikenvenster (telefoon, keuze A): ramen als rolluik (kast boven, geleiders opzij, geribbelde blauwe lamellen, onderlat, geen tussenstijl); tik = omlaag, volgende tik = omhoog (`_rlTap`, ook tijdens bewegen omkeren, geen Stop). |
| v559 | Rolluikenvenster: Stop-knopje weer zichtbaar tijdens bewegen; tik op Stop = stoppen, tik elders op het raam = omkeren. |
| v560 | Thuis (telefoon) rustiger: huisje in de thermostaattegel grijs in de hoek, Geen afval gedempt, kopjes 18 px halfvet, puntjes van de camera in het beeld (bij één camera verborgen). |
| v561 | Camerapuntjes weer onder het beeld (gebruiker); de andere punten van v560 blijven. |
| v562 | Lampenvenster (telefoon, keuze A): tik op de pil Lampen (Thuis en Kamers) = venster met Alles uit, dan de lampen die aan staan en de rest; tegels zoals Bediening, sluiten van het lampvenster gaat terug naar dit venster. |
| v563 | Lampenvenster: lampjes in de bovenste tegels ontbraken soms op de iPhone; na het inschuiven (450 ms en 1,2 s) wordt de lijst opnieuw getekend. |
| v564 | Lampenvenster: geen gloedfilter (drop-shadow) op de lampjes; Safari tekende ze half. Het opnieuw tekenen van v563 is weg. |
| v565 | Lampenvenster per ruimte (volgorde van Kamers): ruimtes met licht aan eerst, daarin eerst wat aan staat; ruimtenaam uit de lampnaam; ruimtes zonder licht aan ingeklapt als "Uit in N ruimtes". Geen aantal en geen Uit-knop per ruimte (gebruiker). |
| v566 | Auto-pagina (telefoon): knop ‹ Thuis weg, "Op slot" onder de titel, geen "Geparkeerd · …" en geen "Niet aangesloten" (alleen bij laden/rijden/aangesloten een regel), Bediening rechts "Alles dicht"/"Open" in plaats van het slot. |
| v567 | Auto-pagina (telefoon) zoals de Tesla-app: titel links, batterijtje met bereik en % eronder (teal bij laden, tik = Laden), regel alleen bij laden/rijden/aangesloten ("Laden · 3,7 kW · vol om …"); groot getal, balk en Op slot weg. |
| v568 | Auto-pagina: knop Klimaat oranje bij verwarmen en blauw bij koelen; titel iets hoger; tik op de autofoto = Bediening. |
| v569 | Auto-pagina: titel op dezelfde hoogte en in dezelfde maat (26 px, halfvet) als Kamers, Nu en Energie. |
| v570 | Vensters (telefoon, keuze B): sluiten (✕) en historie als ronde knop van 38 px, wit op licht glas, in alle vensters (Thuis, Kamers, camera, Energie, Auto). |
| v571 | Kamervenster (telefoon): kopjes 18 px halfvet en het huisje in de klimaattegel grijs, zoals op Thuis. |
| v572 | Kamervenster: standaardscènes van Hue ook verborgen als de Hue-ruimte anders heet dan de kamer (bijv. "Overloop Lentebloesem" bij Zolder); de naam uit de scène-id wordt vooraan weggehaald. |
| v573 | Sluit- en historieknoppen in de vensters (telefoon, keuze A): glas zoals de tabbalk (blauwgrijs, blur, dunne rand, glanslijn, zachte schaduw). |
| v574 | Sluit- en historieknoppen (keuze C): zacht neutraal glas zonder schaduw, zoals iOS (het blauwgrijze glas van v573 oogde nep op het warme lampvenster). |
| v575 | Statuspillen op Thuis (telefoon) in hun geheel 10% kleiner (`zoom: .9`), zodat de volgende pil zichtbaar in beeld komt i.p.v. een dun randje. |
| v576 | Statuspillen op Kamers (telefoon) ook 10% kleiner, gelijk aan Thuis. |
| v577 | Pillen in het kamervenster (`.kspills`, sensoren, HomePod, computer, stekkers, camera) ook 10% kleiner, gelijk aan Thuis en Kamers. |
| v578 | Auto: bij openen van de Auto-pagina (of terugkomen in de app op die pagina) de auto laten verversen, hooguit 1x per 2 min (slot stond na het parkeren nog op ontgrendeld); locatie buiten de zone Thuis = "Niet thuis" als hij stilstaat (was "Onderweg"). |
| v579 | Meldingenkaart op Thuis (telefoon, keuze A): zonder kop, grotere iconen in de Rounded-stijl (zoutvaatje zoals 🧂 met bijna leeg/leeg, druppel, moersleutel, driehoek) in een rond vlak, ronde knop met vinkje i.p.v. "Gedaan". |
| v580 | Meldingen ook in het kamervenster (telefoon): als losse kaart onder de pillen in de ruimte van het apparaat/de sensor (vinkje werkt op beide plekken); titel en tweede regel dichter op elkaar, glas van het zoutvaatje duidelijker. |
| v581 | Auto-pagina (telefoon) zoals Tesla: aangesloten = laadkaart onder de snelknoppen (status, vol om, kW · +kWh · € · A, balk, schakelaar Zonneladen, Pauzeren/Hervatten · Stoppen), foto wisselt naar `image_charging` met groene ademende gloed over de kabel (`charge_cable`, begin vervaagd), foto 88% breed; regel Laden en de groene regel onder de titel verdwijnen tijdens aansluiten; laden = groen `#3BCE6B` op de Auto-pagina. |
| v582 | Auto-pagina: foto groter (volle breedte, max. 420 px) met vervaagde randen (geen zichtbaar vlak meer), automatisch verversen van de auto zonder foutmelding van HA ("connection lost"). |
| v583 | Auto-pagina: batterijregel onder de titel 5 px hoger (marge 1 px). |
| v584 | Auto-pagina, laadkaart: drie vakjes Vermogen · Geladen · Kosten (groot, lijntjes ertussen) onder de balk i.p.v. de grijze regel; geen tweede regel onder Zonneladen; bij gepauzeerd ademt de kabel blauw. |
| v585 | Auto-pagina: laadkaart ook bij een openbare paal (eigen paal los, auto niet thuis, stekker van de auto erin): Vermogen (uit de auto), Sinds, Geladen +%; geen knoppen en geen Zonneladen. Testpagina `ev=publiek`. |
| v586 | Thuis: pil Auto toont "· laadt" ook als de auto zelf laadt (binary_sensor battery_charging van het auto-apparaat), dus ook aan een openbare paal. |
| v587 | Auto-pagina: groen bliksemschichtje achter het percentage tijdens laden (zoals in de goedgekeurde mockup). |
| v588 | Auto-pagina, openbare paal: middelste vak "Vol om" (geschat uit accu, accuformaat en vermogen, +5%) in plaats van "Sinds". |
| v589 | Thuis: thermostaat- en afvaltegel uitgelijnd (keuze F): afval in het midden, bovenkant van het getal, de baknaam en de container op dezelfde hoogte (gemeten). |
| v590 | Thuis: afvaltegel met vaste regelhoogtes (Rest 28 px, Morgen 16 px, regels 15 px), zodat de iPhone dezelfde afstanden toont als de testpagina. |
| v591 | Kamers (telefoon): eigen kamericonen via `room_images` (map met `<kamer>-aan.png`/`-uit.png`); licht aan = iets lichtere donkere rij in plaats van goud, geel alleen in schakelaar en "aan". |
| v592 | Bediening (telefoon): lampen aan, computer/server aan en rolluik dicht als donkere tegel met een zachte tint van de eigen kleur en dun randje (keuze D), in plaats van de volle kleur. |
| v593 | Statuspillen bovenaan Thuis en Kamers (en server/opstarten in het kamervenster) in dezelfde zachte tint als Bediening. |
| v594 | Kamers (telefoon): kamers met licht aan in dezelfde zachte gele tint als Bediening (was een donkere rij zonder tint). |
| v595 | Kamers (telefoon): eigen kamericonen groter (66 × 58 px, keuze C); de tegels blijven even hoog en de tekst schuift maar 4 px op. |
| v596 | Kamers (telefoon): kamericonen toch 58 × 52 px (keuze B, gebruiker); tegels even hoog, tekst 2 px verder. |
| v597 | Kamers (telefoon): titelicoon = vier lichtblauwe vakjes in de Rounded-stijl (`rooms4`, symbool `gRooms4`), gelijk aan het tabbladicoon, zoals zon bij Nu en blad bij Energie (keuze B); de computer houdt het paarse bankje. |
| v598 | Tabbalk: tabblad "Nu" heet nu "Zon" (telefoon en computer; pad `pv-installatie` blijft); voorkomt verwarring met de periode Nu op Energie. |
| v599 | Telefoon: apparaat klaar (wasmachine, vaatwasser, oven, laadkaart; Thuis en kamervenster) en gelande vlucht in de zachte groene tint met randje zoals Server aan (keuze B), in plaats van de volle groene kaart `#1e3b2b`. |
| v600 | Telefoon: zachte overgang bovenin achter klok en batterij (`.sbfade`, 1B); Energie: afname en teruglevering even veel decimalen, zoals gas (2C); Zon: grafiek Vandaag met schaal rechts en "W", zoals Energie (3B). |
| v601 | Telefoon: overgang bovenin korter (statusbalk × 1,25 i.p.v. × 1,75) en alleen het laatste stuk vervaagt; viel over de paginatitels. |
| v602 | 3D-iconen in de hele app (telefoon, donker) via `icons:` in de YAML: Bediening, pillen, thermostaat, afval, weer, meldingen, camera, verjaardag, warm water, HomePod, kamervenster, Kamers (kamericonen uit `<icons>/kamers`), Zon, Energie, Auto-lijst en -vensters, Thuis-pil Auto. Tabbalk, BYD-foto en Auto-snelknoppen ongewijzigd; zonder `icons` of bij een plaatje dat niet laadt het oude icoon. |
| v603 | 3D-iconen ook in de detailvensters (beweging, deur/raam, licht, temperatuur, rookmelder) en het Picnic-busje uit de iconen-map. |
| v604 | Picnic: het 3D-busje uit de iconen-map wint van het standaardplaatje `/local/picnic.png` (dat stond in de standaard `agenda_icons`, waardoor v603 niet werkte). |
| v605 | Telefoon, 3D-iconen: rolluiktekst en -icoon gelijk met de lampen, computer/server-icoon kleiner (44 px). Nieuwe lampen (contour) alleen als bestanden. |
| v606 | Telefoon, 3D-iconen: rolluik kleiner (tegel 40 px, pil 27 px), zodat het even zwaar oogt als de lampen. |
| v607 | Telefoon, 3D-iconen: vlam bij verwarmen (gas.png) en animerende Miele-wasmachine (wassen/centrifugeren/stil, SVG's in iconen/wasmachine). |
| v608 | Telefoon: Picnic-busje 10% groter, titels van Picnic en apparaatkaarten (wasmachine, vaatwasser, oven, vlucht) op één lijn. |
| v609 | Telefoon: laadkaart op Thuis met de 3D-auto en een teal bliksembolletje bij laden, titel op één lijn met Picnic en apparaten. |
| v610 | Telefoon: laadkaart met de matte BYD en laadpaal (laden met lichtpuls, aangesloten grijs), keuze B; laadknoppen in het kamervenster weer zichtbaar (v609 verborg ze). |
| v611 | Telefoon: knoppen Alles open/dicht alleen tekst; stippellijnen op Zon precies onder de iconen. |
| v612 | Telefoon, Zon: avondversie van het losse huis (photo.house_night) na zonsondergang; panelen lichten op via house_panels. |
| v613 | Telefoon: rolluik-icoon toont de echte stand (pantser schuift mee met het percentage dicht), nieuwe rolluikplaatjes in iconen/bediening. |
| v614 | Telefoon: lampen 10% kleiner, slot/band in Auto-vensters zonder cirkel, scènes zonder voorvoegsel van de Hue-ruimte, HomePod-plaatjes 512 px in iconen/homepod. |
| v615 | Telefoon: HomePod-venster zonder hoes wisselt het plaatje mee bij afspelen/pauze. |
| v616 | Herstel: HomePod-venster toonde geen hoes of plaatje meer (fout in v615). |
| v617 | Telefoon: het bolletje van een lamp die aan is gloeit warm (keuze D1). |
| v618 | Iconen automatisch bijwerken: `tools/iconen_bijwerken.py`, map `iconen/` met dezelfde indeling als dashboard-iconen. |
| v619 | Telefoon: tabbalk donkerblauw glas, dunnere rand, minder glans; gekozen tabblad donkerder (keuze B). |
| v620 | Telefoon: tabbalk weer zoals v516 (v619 teruggedraaid). |
| v621 | Telefoon: 3D-weericoon ook in de weerregel bovenaan Thuis. |
| v622 | Telefoon: batterijscherm (Aandacht / In orde, met batterijtype van Battery Notes) en pil Batterijen op Thuis bij bijna leeg. |
| v623 | Batterijscherm: eigen 3D-iconen voor dimmer, beweging binnen/buiten, deur/raam, waterlek, temperatuur en batterij vol (in `iconen/`, komen vanzelf via de automatisering). |
| v624 | Batterijscherm: Smart button krijgt het icoon van de Hue dimmer. |
| v625 | Batterijscherm: batterijtype per model (Hue, IKEA) als Battery Notes niets geeft. |
| v626 | Batterijscherm: Nest Protect 6× AA. |
| v627 | Telefoon: Auto als vijfde tabblad in de tabbalk. |
| v628 | Telefoon: actief tabblad in het blauw van de HA-app (`#6CB5F7`). |
| v629 | Auto: klimaat met status `unknown` telt als uit (stond ten onrechte op "aan"). |
| v630 | Auto: vensters sluiten met omlaag vegen (de HA-app ververst niet meer). |
| v631 | Thuis (telefoon): vaste regel Onderhoud · Batterijen onderaan, opent het batterijscherm. |
| v632 | Zon (telefoon): antraciet panelen met warm licht van binnenuit naar de opbrengst. |
| v633 | Zon (telefoon): panelen groter, staand en liggend even groot. |
| v634 | Thuis: ruimte rond Onderhoud gelijk aan Rolluiken, kaart even hoog als de tegels. |
| v635 | Camera-icoon: UniFi G4 Pro; een deurbel houdt het deurbel-icoon. |
| v636 | Kamervenster: camerapil toont de laatste echte detectie uit de geschiedenis (geen spook-"Aangebeld" na een herstart). |
| v637 | Kamervenster: deurbelpil toont alleen aanbellen. |
| v638 | Kamervenster: laadpaal als 3D-plaatje. |
| v639 | Batterijmeldingen pas vanaf 10% (was 20%): pil, Onderhoud, batterijscherm en rookmelder. |
| v640 | Vaatwasser als 3D-plaatje: wassen (bewegend), drogen, klaar, stil. |
| v641 | Verjaardagkaart alleen bij "jarig" in de titel (niet meer bij "verjaardag"). |
| v642 | Kleuren van wat aan staat duidelijker (keuze B): Bediening, rolluiken, pillen, Kamers en de apparaatkaarten. |
| v643 | Apparaatkaarten: alleen de kaart Klaar/Gereed gekleurd, actieve kaarten weer neutraal. |
| v644 | Venster Activiteiten (tik op profielfoto's): kaart en personen, met daaronder een tijdlijn met stippen. |
| v645 | Activiteiten: personen weer exact zoals de oude lijst (tijd onder de tekst, label thuis/weg/zone rechts). |
| v646 | Activiteiten per dag (knop "Andere dag kiezen" met kalender), deuren bij elke opening en rolluiken in de tijdlijn. |
| v647 | Activiteiten: deuren van apparaten (wasmachine, vaatwasser, oven, koelkast …) niet meer in de tijdlijn. |
| v648 | Activiteiten: computer en server aan/uit (Ping-sensor), met wie hem opstartte. |
| v649 | Activiteiten: overal naam boven, tijd eronder en de status als label rechts. |
| v650 | Engelse weergave (Brits Engels) voor de hele app: twee keer tikken op de begroeting wisselt; ook `language: en` in de YAML. |
| v651 | Engels: "Done at", "Shutter …", "nog 8 u 44 min" goed vertaald; personen als Person 1/2 en eigen namen te vervangen met `en_names`. |
| v652 | Engels: afvaltegel zonder maand bij datums in deze maand, zodat de tekst niet onder de bak doorloopt. |
| v653 | Personenkaartjes: "since yest. 23:36" en lange tekst blijft binnen het kaartje. |
| v654 | Energie (telefoon): kleuren en gloed van de computergrafiek Verloop, water als lijn per 5 minuten. |
| v655 | Energie (telefoon): gloed ook zichtbaar op de iPhone (SVG-filter in plaats van CSS drop-shadow). |
| v656 | Energie (telefoon): gloed om lijnen en staven iets zachter. |
| v657 | Energie (telefoon): lijnen zakken bij Nu niet meer onder de nullijn. |
| v658 | Thermostaatvenster en klimaatvenster van de auto: zachte warme gloed bij verwarmen. |
| v659 | Weervenster (telefoon): tegels weg, buienradar meteen open onder Per uur. |
| v660 | Weervenster: regentekst noemt het einde van de eerste bui en een latere bui apart. |
| v661 | 1 januari: "Gelukkig Nieuwjaar!" op Thuis en kort vuurwerk bij het openen. |
| v662 | Nieuwjaar ook vandaag (31 december 2026) als test. |
| v663 | Vuurwerk start meteen bij het openen (was pas na 10 s). |
| v664 | Nieuwjaarseffect weer alleen op 1 januari. |
| v665 | Vuurwerk zichtbaar op de iPhone: vonkjes met de Web Animations API in de eigen kaart, geen canvas meer. |
| v666 | Vuurwerk weer als canvas, in de pagina zelf, en pas starten als de app echt in beeld is. |
| v667 | Vuurwerk start meteen bij het openen (kwam pas na ~10 s). |
| v668 | Activiteiten: wasmachine en vaatwasser ook bij het starten, en bij klaar hoe lang het programma liep. |
| v669 | Glasontwerp B3 op Thuis en Kamers (telefoon): dubbel tikken op de datumregel wisselt donker ↔ glas. |
| v670 | Glasontwerp weer weg (origineel is mooier). |

## Volgende stappen

- Uit de codecontrole van v263: bewust niet gedaan (gebruiker, november 2026): `_update` van Nu/Energie overslaan als niets veranderde. Zo laten.

1. **Gebruiker helpen bij de overgang naar de Marketplace** (HA 2026.11): GitHub koppelen en de repository opnieuw toevoegen als dat nodig is.

## Open ideeën (uitgesteld, alleen na een mockup en akkoord)

- **Energie-pagina vernieuwen.** Het laatste concept: een keuze Dag/Week/Maand/Jaar met chips Stroom/Gas/Water en een gasgrafiek.
- **Rustige stijl ook voor Energie en Auto** op de telefoon (Nu is vernieuwd in v220).
- **Lichte weergave.** De mockup is gemaakt. Het advies is donker te blijven, eventueel automatisch wisselend.
- Een balk "Geen verbinding" als HA niet bereikbaar is.
- Minder beweging, voor `prefers-reduced-motion` en iOS.
- Een knop "Alles uit".
- Een melding als een raam of deur open staat terwijl niemand thuis is.
- Het accupercentage schatten tussen twee keer verversen van de auto.
- De kWh van de sessie op de laadkaart (`sensor.laadpaal_totale_laadsessie`).
- De testpagina met de nep-`hass` (zonder persoonlijke gegevens) bewaren in de repo, bijvoorbeeld in `tools/`. Dat kan alleen in overleg, want het is extra code.

## Punten aan de kant van de gebruiker (geen codewerk)

- De afvalkalender (`calendar.…cyclus`) was *unavailable*. Het afvalvenster valt dan terug op de sensoren per bak.
- Twee rookmelders (Nest Protect) waren *unavailable*.
- Buienradar levert geen verwachting, dus Met.no wordt gebruikt.
- De batterij van een Hue-knop stond op 1%. Hue-knoppen zijn uitgezonderd van meldingen.
- Twee deur- of raamsensoren hebben nog geen ruimte in HA.
- Zet de debug-logging van de Zaptec-integratie weer uit.
- Bij HA 2026.11: koppel GitHub voor de Marketplace.
