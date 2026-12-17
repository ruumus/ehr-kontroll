# Kuidas juhendit kasutada

## Põhimõtted

1. **Mine järjekorras 01 → 08.** Iga kaust eeldab, et eelmine on läbitud.
2. **Iga rida lõpeb tõendiga.** „OK" ei ole tõend. Tõend on joonise number ja koht või seletuskirja punkt ja lehekülg, kus nõue on täidetud. Kui tõendit ei leia, on rida puudulik.
3. **„Täpsustatakse põhiprojektis" ei ole vastus**, kui PT, üldplaneering või linn nõuab seda asja ehitusloa staadiumis. Kontrolli seda iga kord, kui selline lause seletuskirjas esineb.
4. **Kirjelda ehitist, mitte kasutaja kavatsust.** Kui seade suudab kütta, on see küttesüsteem, isegi kui seda plaanitakse kasutada jahutuseks.
5. **Iga punkt tugineb nõudele.** Veerus „Alus" on õigusakti säte, standard, kohalik dokument või PT. Kontrollija ei lisa nõudeid, mida ükski allikas ei sea. Standardi vastu kontrollib ainult see, kellel standard on olemas (vt [00_allikad.md](00_allikad.md), AL-04).
6. **Ära jäta teadaolevat puudust lahtiseks.** Kui varasem kontroll leidis puuduse, peab see enne esitamist olema parandatud või kirjalikult põhjendatud (fail `08_enne-esitamist/lahtised-punktid.md`).

## Kuidas tagada, et ükski punkt ei jää kontrollimata

1. **Igal kontrollpunktil on püsiv tunnus** (nt `AS-03`, `PT-3.6`). Tunnust ei muudeta ega kasutata uuesti. Uus punkt saab uue numbri.
2. **Ülevaatus algab kõigi punktide nimekirjast, mitte mälust.** Käsk `python tools/kontroll.py uus …` lisab logisse rea **iga** juhendi punkti kohta. Ühtegi punkti ei saa vahele jätta, ilma et see logis tühjaks jääks.
3. **Iga punkt saab seisu ja tõendi.** `✓` ilma tõendita ja `–` ilma põhjenduseta on tööriista järgi viga.
4. **Tööriist näitab, mis on puudu.** `python tools/kontroll.py seis …` loetleb lahtised (`✗`, `?`, täitmata) punktid ja juhendi punktid, mida logis pole kordagi. Projekt on esitamiseks valmis alles siis, kui see nimekiri on tühi.
5. **Linna (või kellegi teise) kontrollinimekiri seotakse juhendiga.** Tartu läbivaatamise korra iga punkt on seotud juhendi punktiga (01.4). Kui linna punktile pole juhendis vastet, lisatakse juhendisse uus punkt.

## Auditilogi

Iga projekti kohta peetakse logi projekti enda kaustas, nt `<projekti_kaust>/ylevaatus/audit.csv` (eraldaja `;`). Projekti kaust võib olla eraldi (privaatne) git-repo. Seda juhendi repot ei kasutata konkreetsete projektide andmete hoidmiseks.

| Veerg | Sisu |
|---|---|
| kuupaev | Kontrolli kuupäev (AAAA-KK-PP) |
| ulevaataja | Kes kontrollis (nimi või „Tartu LV AEO") |
| projekti_versioon | Mis versiooni kontrolliti (nt „v01 (EHR PP.KK.AAAA)", „v02") |
| punkt | Juhendi kontrollpunkti tunnus |
| seis | `✓` täidetud · `✗` puudub · `–` ei kohaldu · `?` vajab otsust · tühi = kontrollimata |
| toend | Kus täidetud: joonis + koht või seletuskirja punkt + lk (kohustuslik `✓` korral) |
| markus | Selgitus, põhjendus (kohustuslik `–` korral) |
| allikas | Kust leid tuli: `ülevaatus`, `AEO-arhitektuur-1`, `Päästeamet` jne |

**Reeglid:**

- **Ridu ei muudeta ega kustutata.** Uus seis on uus rida. Punkti kehtiv seis on tema viimane täidetud rida. Nii jääb alles ajalugu: millal punkt ebaõnnestus, kes selle leidis ja millal ning millise tõendiga see suleti.
- **Logi on versioonihalduses (git), projekti enda privaatses repos, mitte selles juhendi repos.** Iga ülevaatusring ja iga parandus on eraldi commit (nt „<töö nr> v02: suletud AEO-arhitektuur-1"). Git näitab, kes ja millal rea lisas, ning kinnitab, et vanu ridu pole muudetud (`git log -p ylevaatus/audit.csv`).
- **Linna märkused kantakse logisse kohe** seisuga `✗` ja allikaga `AEO-<nimi>-<nr>`, iga märkus kõigi seotud punktide juurde. Kordusesitamisel peab iga selline punkt saama uue rea seisuga `✓` ja tõendiga.
- **Hilisem kontrollija** käivitab `python tools/kontroll.py seis <projekti_kaust>/ylevaatus`. Väljund näitab eraldi „Varem ebaõnnestunud ja nüüd suletud" punkte koos tõenditega, nii et saab veenduda, et iga varasem viga on parandatud.

Näide: [`naidis/audit.csv`](naidis/audit.csv) näitab, kuidas linna märkused logisse kantakse ja hiljem tõendiga suletakse.

## Töövoog ühe projekti jaoks

1. Loo projekti kaust ja logi: `python tools/kontroll.py uus <projekti_kaust>/ylevaatus v02 "Ees Perenimi"`. See laadib vajadusel määruste kehtivad redaktsioonid ja lisab rea iga juhendi punkti **ja iga kohalduva määruse sätte** kohta. Sätete tekst on failis `satted.csv`.
2. Käi kaustad 01 → 08 järjest läbi. Täida iga rea veerud `seis`, `toend`, `markus` (Excelis või tekstiredaktoris; ära muuda vanu ridu).
3. Määruse sätte read (`M97-7.1.4` jne) täida sama moodi: `✓` + tõend, `✗`, `?` või `–` + põhjendus, kui säte ei kohaldu.
4. Vaata lahtised punktid: `python tools/kontroll.py ava <projekti_kaust>/ylevaatus`
5. Paranda projekt, lisa parandatud punktidele uus rida seisuga `✓` ja tõendiga.
6. Salvesta logi projekti kausta (kui projekti kaust on eraldi privaatne git-repo, commit seal).
7. Pärast linna tagasisidet: lisa märkused logisse `✗` ridadena. Kui märkust ei katnud ükski juhendi punkt, leia säte, millele linn tugines, ja kontrolli kogu see akt punkthaaval juhendi vastu üle. Lisa juhendisse puuduvad sätted (ilma objekti andmeteta), mitte ühe vea kirjeldust.

## Kui määrus muutub

Kui määruse koopia on üle 30 päeva vana, kontrollib tööriist Riigi Teatajast uuemat redaktsiooni. Kui sätte tekst erineb sellest, mille vastu projekti kontrolliti, näitab `seis` seda punkti märgiga `↻` (lahtine). Käsk `python tools/kontroll.py muutunud <projekti_kaust>/ylevaatus <versioon> "<nimi>"` lisab logisse read ainult muutunud ja uute sätete kohta.

## Tabelite veerud

| Veerg | Sisu |
|---|---|
| # | Punkti tunnus kausta sees (nt `AS-03`) |
| Kontrolli | Mida täpselt vaadata |
| Kust | Joonis, seletuskirja peatükk, EHR vaade või väline allikas |
| Alus | Õigusakti säte, standard, kohalik dokument või PT punkt (kohustuslik) |

## Lühendid

| Lühend | Tähendus |
|---|---|
| EhS | Ehitusseadustik |
| M97 | MKM 17.07.2015 määrus nr 97 „Nõuded ehitusprojektile" |
| M57 | MKM 05.06.2015 määrus nr 57 „Ehitise tehniliste andmete loetelu ja arvestamise alused" |
| M51 | MKM 02.06.2015 määrus nr 51 „Ehitise kasutamise otstarvete loetelu" |
| M67 | MKM määrus nr 67 „Teatiste, ehitus- ja kasutusloa ja nende taotluste vorminõuded…" |
| M69 | Ehitisregistri põhimäärus |
| M34 | MKM 14.04.2016 määrus nr 34 „Topo-geodeetilisele uuringule ja teostusmõõdistamisele esitatavad nõuded" |
| SM17 | Siseministri 30.03.2017 määrus nr 17 (tuleohutus) |
| PT | Projekteerimistingimused |
| TLV-kord | Tartu LV ehitusprojektide läbivaatamise kord |
| ÜP | Üldplaneering |

Täielik nimekiri koos Riigi Teataja linkidega: [00_allikad.md](00_allikad.md).
| AEO | Tartu LV arhitektuuri ja ehituse osakond |
