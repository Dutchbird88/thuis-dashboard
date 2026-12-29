# Thuis Dashboard

Eigen dashboardkaarten voor Home Assistant, in een donkere stijl die lijkt op een iPhone-app. Er is een indeling voor de telefoon (met een tabbalk onderin) en een voor de computer of tablet.

| Kaart | Tabblad | Inhoud |
|---|---|---|
| `custom:thuis-card` | Thuis | aanwezigheid, thermostaat, weer, camera's, verlichting, rolluiken, apparaten, afval, agenda |
| `custom:kamers-card` | Kamers | alle kamers per verdieping, met een kamerpaneel per kamer (alleen op de telefoon) |
| `custom:zonnepanelen-card` | Nu | zonnepanelen, opwek per paneel, energiestroom |
| `custom:verbruik-card` | Energie | stroom, gas en water, verloop, bewaking |
| `custom:auto-card` | Auto | accu, laden, klimaat, banden, locatie |


### Auto: laadfoto en zonneladen (telefoon)

Zodra de auto aan de laadpaal hangt, toont de Auto-pagina een laadkaart (status, tijd tot vol, vermogen, energie en kosten van deze sessie, laadstroom, Pauzeren/Hervatten en Stoppen). Met een tweede foto wisselt de autofoto naar een foto met laadkabel, met een groene lichtgloed over de kabel tijdens het laden.

```yaml
type: custom:auto-card
image: /local/auto.jpg                 # gewone foto
image_charging: /local/auto-laden.jpg  # zelfde uitsnede, met laadkabel
charge_cable_box: '898 465'            # breedte en hoogte van image_charging in pixels
charge_cable: 'M 0 430 C ...'          # SVG-pad van de kabel op die foto (voor de lichtgloed)
solar_switch: input_boolean.zonneladen # schakelaar Zonneladen in de laadkaart (alleen als hij bestaat)
charger_session: null                  # kWh van de huidige laadsessie; leeg = zelf zoeken bij de laadpaal
```

## Installeren met HACS

1. Ga naar **HACS → ⋮ → Aangepaste repositories**.
2. Vul de URL van deze repository in en kies als type **Dashboard**.
3. Zoek **Thuis Dashboard**, klik op **Downloaden** en herlaad de browser.

HACS voegt de resource zelf toe. Heb je het bestand eerder met de hand in `/config/www/` gezet? Verwijder die oude resource dan bij **Instellingen → Dashboards → ⋮ → Resources**. Anders laadt de kaart twee keer.

## Instellingen

Er zitten geen persoonlijke gegevens in de code. Je eigen entiteiten, personen en kamers zet je in de YAML van je dashboard, bijvoorbeeld:

```yaml
- type: custom:thuis-card
  grid_power: sensor.p1_meter_xxxx_active_power
  persons:
    - entity: person.naam
      name: Naam
      picture: /local/avatar.jpg
  covers:
    - cover.woonkamer
```

Gebruik voor `custom:kamers-card` dezelfde instellingen als voor `thuis-card`.

### Lichte weergave (telefoon)

Op de telefoon kun je kiezen voor een lichte weergave met `theme`:

```yaml
- type: custom:thuis-card
  theme: licht   # donker (standaard), licht, automatisch of glas (licht glas, alleen telefoon)
  language: en   # Engelse weergave (Brits Engels); standaard Nederlands
```

- `donker` (standaard): de donkere weergave.
- `licht`: lichte achtergrond, doorschijnende tegels en een glazen menubalk. Het thermostaatvenster krijgt een aan/uit-knop.
- `automatisch`: volgt de lichte of donkere stand van je telefoon.

Zonder `theme` is de kaart donker. Wil je licht of automatisch, zet `theme` dan op elke kaart (Thuis, Kamers, Nu, Energie, Auto). Op de computer blijft de app altijd donker.

### HomePod (telefoon)

Heb je een HomePod of HomePod mini in Home Assistant (via de integratie **Apple TV**), dan toont de app die vanzelf:

- op Thuis een muziektegel op de plek van de afvaltegel zolang er muziek speelt, met albumhoes, titel en een pauzeknop. Na 2 minuten pauze of stilte komt de afvaltegel terug. Veeg je de muziektegel weg, dan blijft hij weg tot je na een pauze opnieuw gaat luisteren;
- in het kamervenster een pil voor de HomePod in die ruimte;
- met een tik een venster met vorige, afspelen/pauzeren, volgende en het volume.

De HomePods worden herkend aan het model of de naam. Wil je zelf kiezen welke mediaspelers meedoen:

```yaml
speakers:
  - media_player.homepod
```

### Computers wekken (Wake on LAN, telefoon)

Heb je de integratie **Wake on LAN** ingesteld, dan staat er op Thuis onder Bediening een tegel per computer of server, tussen de lampen:

- **Uit** (grijs): tik om te wekken;
- **Wordt opgestart…** (blauw): de opdracht is verstuurd, tot hij reageert (maximaal 3 minuten);
- **Aan** (groen): de computer is bereikbaar.

In het kamervenster van de ruimte waar de computer staat, verschijnt hij ook als pil; tik erop voor hetzelfde detailvenster. Tik op het rondje om meteen aan te zetten. Tik op de tegel voor het detailvenster: bovenin de historie van vandaag (wanneer hij aan was), daaronder de aan-knop. Met het klokje linksboven zie je de afgelopen 7 dagen.

Of een apparaat aanstaat, ziet de app aan een **Ping**-sensor. Voeg die toe via Instellingen → Apparaten en diensten → Integratie toevoegen → Ping (ICMP) en zet hem in dezelfde ruimte als de wekknop. Zonder Ping-sensor staat er "Aanzetten" en is er geen historie. Lang indrukken opent het venster van Home Assistant.

De knoppen worden vanzelf gevonden. Zelf kiezen of koppelen kan ook (`[]` zet de tegels uit):

```yaml
wake_on_lan:
  - button: button.computer_wekken
    ping: binary_sensor.computer_ping   # optioneel
    name: PC                            # optioneel
    icon: pc                            # pc of server
```

### Lampen verbergen onder Bediening

Wil je sommige lampen niet onder Bediening op Thuis zien (bijvoorbeeld buitenlampen), zet ze dan bij `hide_lights`, in de instellingen van de Thuis-kaart. Dit mag een entity-id zijn, (het begin van) een lampnaam of de naam van een ruimte in Home Assistant: dan verdwijnen alle lampen in die ruimte.

```yaml
hide_lights:
  - Tuin
  - light.schuur
```

### Zonnepanelen als scène (telefoon)

Op het tabblad Zon kan bovenaan een scène staan in de stijl van HomeWizard: je eigen tekening van het huis met de lucht erachter, bovenin de live **Zon** en **Verbruik**, onder het huis de live **Afname** en **Teruglevering**, en een leiding in de grond met een bewegend lichtje (paars van links het huis in bij afname, groen het huis uit naar rechts bij teruglevering, sneller bij meer vermogen). Als de panelen opwekken, glanst het zonnepaneel.

Lever drie tekeningen aan met precies dezelfde uitsnede (bijvoorbeeld 1672 × 941 px) en zet ze in `/config/www/`. De tekening wisselt met de stand van de zon: dag, schemering (zonnehoogte tussen −6° en 4°) en nacht. De lucht boven de tekening krijgt de kleur van de bovenrand.

```yaml
type: custom:zonnepanelen-card
photo:
  scene: true                      # zet de scène aan (anders de tegel Mijn huis)
  house: /local/huis.png           # optioneel: los huis (doorzichtig) voor de tegel Mijn huis
  house_night: /local/huis-avond.png  # optioneel: avondversie van dat huis, na zonsondergang (zelfde uitsnede)
  detail: /local/huis-foto.png     # optioneel: foto bij tikken op het huis (waar de panelen op oplichten)
  house_panels: [[26, 5], [52, 4], [54.5, 14.3], [28, 15.7]]   # optioneel: hoeken van de panelen op het losse huis, in % (x, y); elk paneel licht op naar zijn vermogen
  house_grid: [3, 2]               # optioneel: kolommen × rijen panelen binnen dat vlak
  image: /local/huis-dag.png       # overdag
  dusk: /local/huis-schemer.png    # zonsopkomst en -ondergang
  night: /local/huis-nacht.png     # nacht
  ground: 855                      # px vanaf boven: onderkant van de oprit (daar begint de grond)
  panels_box: [585, 210, 273, 80]  # optioneel: de zonnepanelen (x, y, breedte, hoogte in px)
```

Afname en teruglevering van vandaag komen uit het Energie-dashboard van Home Assistant. Lukt dat niet, geef dan zelf de meters op met `grid_import` en `grid_export` (totaaltellers in kWh). Zonder `scene: true` (of zonder `dusk` en `night`) staat de tegel "Mijn huis": het huis met rechts zon, huisverbruik en net.

### Panelen staand of liggend (telefoon)

Op Nu zien de panelen eruit als echte zonnepanelen. Standaard staan ze rechtop (staand). Liggen ze op een dakkant dwars, zet dat dan per dakkant (de sleutel uit `sides`):

```yaml
panel_orientation:
  voor: liggend
```

### Energieprijzen per periode

De Energie-kaart rekent met `prices` (per kWh en m³) en `fixed` (vaste kosten per dag, terugleverkosten per jaar). Wisselen je tarieven, bijvoorbeeld bij een nieuw contract, een nieuw belastingjaar of het einde van salderen, zet ze dan per datum in `tariffs`. Elke dag, maand en de vergelijking met vorig jaar wordt zo met de prijzen van dat moment berekend. Vóór de eerste datum gelden de tarieven van de eerste periode.

```yaml
- type: custom:verbruik-card
  tariffs:
    - from: '2026-01-01'
      import: 0.30          # stroom per kWh, incl. energiebelasting en btw
      export: 0.30          # teruglevering per kWh (met salderen gelijk aan import)
      gas: 1.35             # per m³
      electricity_day: -0.22  # vaste kosten stroom per dag (incl. netbeheer en vermindering energiebelasting)
      gas_day: 0.95         # vaste kosten gas per dag
      export_year: 0        # vaste terugleverkosten per jaar
    - from: '2027-01-01'
      export: 0.002         # zonder salderen: vergoeding min terugleverkosten per kWh
      export_year: 0
```

Wat in een periode ontbreekt, komt uit `prices` en `fixed`.

### Gas en buitentemperatuur (telefoon)

Bij Week staat onder elke dag klein de gemiddelde buitentemperatuur, en als je met je vinger door de gasgrafiek schuift, staat de temperatuur van die dag in de kop. De buitentemperatuur zoekt de kaart zelf: een temperatuursensor van Buienradar of met buiten/outdoor in de naam, en anders het weer van Home Assistant. Een eigen sensor (of weer-entiteit) kan ook:

```yaml
- type: custom:verbruik-card
  outdoor_temp: sensor.buiten_temperatuur
```

### Oven (telefoon)

Tijdens het voorverwarmen staat op de ovenkaart "Voorverwarmen" met de huidige en de ingestelde temperatuur (bijvoorbeeld 145° → 200°). Zodra de oven op temperatuur is, staat er "Bakken". De ingestelde temperatuur zoekt de kaart zelf (een instelling in °C van de oven, Home Connect). Lukt dat niet, geef hem dan op:

```yaml
- type: custom:thuis-card
  oven_setpoint: number.oven_temperatuur
```

### Laadkaart (telefoon)

Tijdens het laden staat op Thuis een kaart met de auto, het accupercentage, het vermogen en wanneer de accu vol is. Als naam gebruikt de kaart de naam van het apparaat van de accusensor. Een eigen naam kan ook:

```yaml
- type: custom:thuis-card
  car_name: Mijn auto
  car_color: mint   # kleur van de getekende auto: mint (standaard), wit of groen
```

Zolang de laadkaart in beeld is, toont de pil Auto bovenaan de actieradius. Die zoekt de kaart zelf (een sensor in km met range, bereik of actieradius bij je auto); geef anders `car_range: sensor.…` op.

### Vluchtkaart (telefoon)

Zet een vlucht in je agenda met het vluchtnummer in de titel, bijvoorbeeld `KL1675` (of `KL1675 AMS - BCN`), met vertrek als begin en aankomst als einde. Op de dag van de vlucht staat op Thuis een kaart met de route, de voortgang en de resterende tijd.

Met de integratie [Flightradar24](https://github.com/AlexandrErohin/home-assistant-flightradar24) komen er live gegevens bij: echte vertrek- en landingstijd, vertraging, hoogte, snelheid en toestel. De kaart geeft het vluchtnummer zelf aan de integratie door ("Add to track"). Andere namen voor de entiteiten kun je opgeven:

```yaml
- type: custom:thuis-card
  flight_sensor: sensor.flightradar24_additional_tracked
  flight_track: text.flightradar24_add_to_track
  airline_logo: https://www.gstatic.com/flights/airline_logos/70px/{code}.png   # logo van de maatschappij ({code} = bijv. KL); of eigen logo's: /local/airlines/{code}.png
```

Het logo wordt van internet geladen (standaard de vierkante logo's van Google Flights). Lukt dat niet, dan staat er een vliegtuig.

### Camera's (telefoon)

Tik op de camera op Thuis: er opent een venster met het live beeld, een kiezer voor de camera's en **Recent** (de laatste 5 gebeurtenissen van alle camera's samen; van een deurbel alleen het aanbellen). Het klokje linksboven toont de geschiedenis van de gekozen camera (7 dagen). Bij UniFi Protect staat onderaan de hint "Bekijk de volledige historie in de Protect-app".

### Kamers

De kamers komen vanzelf uit de ruimtes en verdiepingen van Home Assistant (**Instellingen → Ruimtes, labels en zones**). Per ruimte toont de kaart de lampen, rolluiken, temperatuur, apparaten en sensoren van de apparaten in die ruimte. Ruimtes zonder lampen, rolluiken, thermostaat of sensoren worden overgeslagen.

Sensoren in het kamerpaneel: waterlek, rookmelder (ook met status als sensor, zoals Nest Protect), beweging, deur en raam. Bij rook, koolmonoxide of water verschijnt ook een rode melding op het Thuis-scherm.

De verdiepingen staan op volgorde van laag naar hoog (begane grond, eerste, tweede, zolder) met Buiten als laatste. De volgorde van de kamers binnen een verdieping kun je zelf bepalen:

```yaml
  room_order: [Woonkamer, Keuken, Hal, Toilet]
  room_merge:              # optioneel: ruimtes samen tonen als één kamer
    Zolder overloop: Zolder
```

Eigen kamericonen (telefoon, tabblad Kamers): zet per kamer twee plaatjes in `/config/www/kamers/`, met de naam van de kamer in kleine letters en streepjes, en `-aan` of `-uit` erachter, bijvoorbeeld `woonkamer-aan.png` en `woonkamer-uit.png` (kamer "Kamer 2" wordt `kamer-2-aan.png`). Het eerste plaatje toont de kaart als er licht aan is, het tweede als alles uit is. Ontbreekt een plaatje, dan blijft het gewone icoon staan. PNG met een doorzichtige achtergrond werkt het mooist.

```yaml
  room_images: /local/kamers        # map met <kamer>-aan.png en <kamer>-uit.png
  # of per kamer:
  # room_images:
  #   Woonkamer: /local/kamers/bank      # gebruikt bank-aan.png en bank-uit.png
  #   Keuken: { aan: /local/pan-aan.png, uit: /local/pan-uit.png }
```

**Engels / English:** tik twee keer op de begroeting ("Goedemorgen") op Thuis om tussen Nederlands en Engels te wisselen. De keuze wordt per toestel onthouden. Met `language: en` in de YAML staat Engels vast aan, zolang er op dat toestel niet zelf gewisseld is. Namen uit Home Assistant (apparaten, scènes) blijven zoals ze daar heten; veelgebruikte kamernamen worden wel vertaald.

In het Engels staan de personen als "Person 1", "Person 2" (volgorde van `persons`). Andere namen, bijvoorbeeld in kamer- of apparaatnamen, vervang je in het Engels met `en_names`:

```yaml
- type: custom:thuis-card
  en_names:
    Naam1: Kids room 1
    Naam2: Kids room 2
```

Eigen 3D-iconen voor de hele app (telefoon, donker thema): zet een map met plaatjes in `/config/www/` en geef die met `icons:` op bij elke kaart. De kaart gebruikt dan bijvoorbeeld `lamp-aan.png`, `afval/papier.png`, `weer/regen.png` en `auto/band.png` uit die map. Zonder `room_images` komen de kamericonen uit de submap `kamers`. Ontbreekt een plaatje of laadt het niet, dan blijft het gewone icoon staan. De tabbalk, de bewegende apparaaticonen en je eigen foto's van huis en auto blijven altijd zoals ze zijn.

```yaml
  icons: /local/dashboard-iconen
```

Bestandsnamen (PNG, doorzichtige achtergrond, ongeveer 192 × 192 pixels): `lamp-aan`, `lamp-uit`, `bediening/` (`pc-aan`, `pc-uit`, `pc-opstarten`, `server-aan`, `server-uit`, `rolluik-open`, `rolluik-dicht`), `afval/` (`gft`, `pmd`, `papier`, `rest`), `klimaat-blauw`, `klimaat-oranje`, `zon`, `zon-inactief`, `maan`, `wolk`, `weer/` (`half-bewolkt`, `regen`, `sneeuw`, `onweer`, `mist`, `wind`, `hagel`), `camera/` (`camera`, `persoon`, `pakket`, `deurbel`, `dier`), `meldingen/` (`batterij-leeg`, `zout`, `onderhoud`, `waarschuwing`), `beweging`, `beweging-inactief`, `deur-open`, `deur-dicht`, `raam-open`, `raam-dicht`, `water`, `rookmelder-ok`, `rookmelder-waarschuwing`, `rookmelder-alarm`, `stekker`, `scene`, `homepod-actief`, `homepod-rust`, `taart`, `warm-water`, `auto`, `auto/` (`slot-dicht`, `slot-open`, `locatie`, `band`), `huisverbruik`, `net-afname`, `net-teruglevering`, `energie`, `stroom`, `gas`, `sluipverbruik`, `aansluiting`, `nav-kamers-actief` en `kamers/<kamer>-aan` en `-uit`. Voor de wasmachine: `wasmachine/stil.svg`, `wasmachine/wassen.svg` en `wasmachine/centrifugeren.svg` (bewegende SVG's; een voorbeeld staat in de map `iconen/wasmachine` van deze repository). Voor de laadkaart: `byd/laden.svg`, `byd/aangesloten.svg` en `byd/stil.svg` (voorbeeld in `iconen/byd`).

**Iconen automatisch bijwerken.** De map `iconen/` in deze repository heeft dezelfde indeling als `/config/www/dashboard-iconen`. Het script `tools/iconen_bijwerken.py` haalt wat daar nieuw of gewijzigd is op en zet het in die map; eigen plaatjes blijven staan. Eenmalig instellen:

1. Script ophalen (Terminal): `mkdir -p /config/scripts && curl -fsSL -o /config/scripts/iconen_bijwerken.py https://raw.githubusercontent.com/Dutchbird88/thuis-dashboard/main/tools/iconen_bijwerken.py`
2. In `configuration.yaml`:
   ```yaml
   shell_command:
     iconen_bijwerken: python3 /config/scripts/iconen_bijwerken.py
   ```
   en Home Assistant herstarten.
3. Een automatisering die `shell_command.iconen_bijwerken` elk uur uitvoert (trigger `time_pattern`, `minutes: 7`).

Op de telefoon opent een tik op de pil **Rolluiken** een venster met alle rolluiken als ramen: tik = open of dicht (of stop als hij beweegt), omhoog of omlaag vegen = stand. De volgorde kies je met `cover_order` (namen of entity-ids; niet genoemde rolluiken komen erachter):

```yaml
  cover_order: [Keuken, Woonkamer, cover.slaapkamer]
```

Wil je de kamers liever zelf vastleggen, dan kan dat met een lijst `rooms:`:

```yaml
  rooms:
    - name: Woonkamer
      floor: Begane grond
      icon: sofa          # sofa, pot, door, toilet, bed, bath, desk, stairs, tree, drive, shed, wash
      climate: true       # temperatuur van de thermostaat
      lights: [light.woonkamer]
      covers: [cover.woonkamer]
      apps: [dish]        # was, dish, oven
      temp: sensor.temperatuur_woonkamer
      humidity: sensor.vochtigheid_woonkamer
      sensors: [binary_sensor.waterlek_keuken]
```

Als je een instelling weglaat, zoekt de kaart zelf zoveel mogelijk op: de eerste thermostaat, alle camera's, de Hue-kamers, de afvalsensoren van Afvalbeheer en alle agenda's.

## Versie

De versie staat in de browserconsole: `THUIS-ENERGIE-KAART vNNN`.
