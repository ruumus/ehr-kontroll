# Tüüpvead

Levinud vead, mille kohta menetleja (Tartu LV arhitektuuri ja ehituse osakond, AEO) on ehitusloa menetluses märkuse teinud. Iga vea juures on toodud, miks see tavaliselt sisse jääb, millele nõue tugineb ja millised juhendi punktid selle katavad.

Veerg **Alus** eristab:
- **otsene alus:** dokument ütleb nõude sõna-sõnalt;
- **tuletatud alus:** nõue on vajalik selleks, et saaks kontrollida otsese nõude täitmist (EhS § 13 lg 2: ehitusprojekti kohaselt peab olema võimalik ehitise nõuetele vastavust kontrollida).

## Juurpõhjused

| # | Juurpõhjus | Tüüpvead | Juhendi vastumeede |
|---|---|---|---|
| J1 | PT punkte ei kontrollita punkthaaval; kontrollitakse ainult M97 vastu | TV-01, TV-15, TV-16, TV-03 | 02.1 PT-punkthaaval |
| J2 | „Täpsustatakse põhiprojektis": PT nõuded lükatakse edasi | TV-12, TV-14, TV-15, TV-16 | 00 põhimõte 3, 02.1 otsingusamm |
| J3 | EHR taotluse vormi ei võrrelda seletuskirjaga | TV-04…TV-11 | 07, koondtabelid 04.3 ja 04.4 |
| J4 | Geoalus lõhutakse BIM-tarkvarasse importimisel | TV-13, TV-14 | 05.1 AS-21…26 |
| J5 | Joonestustarkvara mallid: vaadetel pole kõrgusi, summad ümardamata väärtustest | TV-03, TV-08 | 05.3, 06.1 |
| J6 | Kohaliku omavalitsuse nõuded pole kontrollnimekirjas | TV-12, TV-15, TV-17 | 01.3, 01.4, 04.7 |
| J7 | Kasutusohutuse läbivaatust ei tehta | TV-02 | 04.2 KU-* |
| J8 | Varasemates kontrollides leitud puudused jäävad sulgemata | TV-01, TV-14, TV-15 | 08.1 |

## Arhitektuuriteenistus

### TV-01. Asendiplaanilt puuduvad ehitusala, ehitusjoon, ±0,00, kaugus tänavapoolsest piirist, haljastuse ja täisehituse %

| Element | Otsene alus | Tuletatud alus |
|---|---|---|
| Ehitusala | PT (Tartu tüüptekst p 3.1): „Ehitusala: vt lisa 1." | EhS § 13 lg 2; M97 § 15 lg 1 (asendiplaanil ehitise asukoht krundil); M97 § 8 lg 9 (eelprojektis esitatakse asendiplaan seletuskirjas **ja joonistel**); TLV-kord p 5.2.1 (vastavus PT-le) |
| Ehitusjoon | PT või PT menetluse kiri (Tartu tüüptekst: „Ehitusala määramisel järgida väljakujunenud tänavapoolset ehitusjoont ja/või hoonestusstruktuuri (rütmi)"); ÜP arhitektuuriasumi tingimused | EhS § 13 lg 2; TLV-kord p 5.2.1 |
| ±0,00 | TLV-kord p 5.2.16 (1. korruse 0-kõrgusmärk asendiplaanil, seotud riikliku kõrgussüsteemiga); M97 § 11 lg 1 ja § 15 lg 2 (asendiplaan „nii plaaniliselt kui ka kõrguslikult ja seotult geodeetilise süsteemiga") | PT kõrguspiirang mõõdetakse ±0,00-st |
| Kaugus krundipiiridest | TLV-kord p 5.2.17 (hoone teljed märgitud ja seotud krundipiiridega) | M97 § 15 lg 1; ehitusjoone kontroll |
| Haljastuse % | PT (Tartu tüüptekst p 3.14): haljastuse ja kõrghaljastuse min osakaal | M97 § 15 lg 1 (asendiplaanil haljastuse lahendus); M97 § 8 lg 9; EhS § 13 lg 2 |
| Täisehituse % | PT (Tartu tüüptekst p 3.2): „arvutus näidata asendiplaanil" | – |

**Miks sisse jääb:** kui PT ütleb sõna-sõnalt „asendiplaanil" (täisehitus), kantakse see joonisele. Kui ei ütle, jääb info seletuskirja. Linna läbivaatamise korda enesekontrollis ei kasutata.

**Juhendis:** 02.1 PT-0, PT-3.1, PT-3.2, PT-3.14; 05.1 AS-01…06; 01.4.

### TV-02. Põrandaava (nt keldritrepp) ilma luugi või piirdeta

| Otsene alus | Tuletatud alus |
|---|---|
| EhS § 8 („Ehitis, ehitamine ja ehitise kasutamine […] peab olema ohutu"); EhS § 11 lg 1; TLV-kord p 5.2.13 (trepid, piirded, aknad, käsipuud) | M97 § 2 lg 1 |

**Miks sisse jääb:** olemasolevat või tüüpset lahendust käsitletakse konstruktsioonina, mitte kasutusohutuse küsimusena.

**Juhendis:** 04.2 KU-01…07; 05.2 PL-06; 05.3 LO-06; 03.1 KO-16.

### TV-03. Vaadetel puuduvad kõrgusmärgid

| Otsene alus | Tuletatud alus |
|---|---|
| PT kõrguspiirangud (Tartu tüüptekst p 3.6 suurim kõrgus ±0,00-st, p 3.7 sokli kõrgus maapinnast) | EhS § 13 lg 2; M97 § 16 lg 2 (arhitektuur plaanidel, **vaadetel** ja lõigetel); TLV-kord p 5.2.6 (info piisavus) ja p 5.2.1 |

Ükski õigusakt ei ütle sõna-sõnalt „vaadetel peavad olema kõrgusmärgid". Nõue on tuletatud: PT kõrguspiirangut saab kontrollida ainult kõrgustega vaatelt.

**Miks sisse jääb:** joonestustarkvara vaatemallis pole tasandite märgendeid; kontroll keskendub materjalidele.

**Juhendis:** 02.1 PT-3.6, PT-3.7; 05.3 VA-01…03.

## Ehitisregister

| # | Viga | Alus | Miks sisse jääb | Juhendis |
|---|---|---|---|---|
| TV-04 | Ehitusloa taotlusele luuakse uus ehitis, kuigi PT menetlusega on kood juba olemas | M69 § 14 lg 2 | Koodi pole projekti failides kirjas | 01.2 LD-06, 07.1 EK-01…03 |
| TV-05 | Ehitise nimetus erineb otstarbest (nt mitte „Üksikelamu") | Soovituslik | | 07.1 EK-04 |
| TV-06 | Üldkasutatav pind (kelder) ja tehnopind (tehnoruum) pole eraldi hooneosad, arvestatud eluruumi pinda | M57 § 26, § 27 lg 3 ja 4 | Pinnaliike ei jaotata | 06.1 PI-03…04, 07.2 HO-01…04 |
| TV-07 | Õhk-õhk soojuspump on kirjeldatud ainult jahutusena | Kliimaministeeriumi selgitus: tehnilised andmed iseloomustavad ehitist, mitte kasutaja plaanitud käitumist | Kirjeldatakse kavatsust, mitte võimekust | 04.4 TS-02, 07.4 KS-02, KS-06 |
| TV-08 | Eksplikatsiooni summa erineb kuvatud ridade summast (ümardamine) | M97 § 2 lg 1; M57 § 36 lg 2 | Tarkvara liidab ümardamata väärtused | 06.1 PI-01, PI-05 |
| TV-09 | EHR materjalides ainult põhimahu materjal (puudu nt olemasolev RB vahelagi, lamekatuse rullmaterjal) | M57 § 6 lg 3 ja 5 | Osamahud ja olemasolevad osad unustatakse | 04.3, 07.3 MA-04, MA-06 |
| TV-10 | Ventilatsiooni elektriline järelküte pole EHR-is „elektriotseküte" | e-ehituse juhend „ETA energiamärgise koostamine" p 4 | Energiaarvutuse andmeid ei kanta EHR-i | 04.4 TS-03, 07.4 KS-03 |
| TV-11 | Kamin/ahi/pliit pole EHR küttesüsteemides | M67 § 5 lg 1 ja 4 | Sama | 07.4 KS-04 |

## Ehitusprojektid (menetlus)

| # | Viga | Alus | Miks sisse jääb | Juhendis |
|---|---|---|---|---|
| TV-12 | Tänavaäärsele piirdeaiale pole ehitusteatist (ja kaevetöödega üle 30 cm ehitusprojekti) | EhS lisa 1; TLV-kord p 5.1.1.7 | Levinud eksiarvamus, et piirdeaiale teatist pole vaja; kontrollitakse ainult hoonet | 01.1 ME-01…03 |

## Geodeesia

| # | Viga | Alus | Miks sisse jääb | Juhendis |
|---|---|---|---|---|
| TV-13 | Geoaluse joonleppemärgid ja sümbolid on asendiplaanil kadunud või ühetaolised | M34 lisa 2; TLV-kord p 5.5.2 | Alus lõhutakse („exploded") BIM-tarkvarasse importimiseks | 01.2 LD-05, 05.1 AS-21…26 |

## Linnainsener

| # | Viga | Alus | Miks sisse jääb | Juhendis |
|---|---|---|---|---|
| TV-14 | Olemasolevad ja projekteeritavad tehnovõrgud pole eristatud, leppemärgid puudu | M97 § 2 lg 1; M97 § 15 lg 1 (tehnovõrkude koondplaan) | „Trassid täpsustatakse põhiprojektis" | 05.1 AS-09, 04.4 TS-10 |
| TV-15 | Vertikaalplaneerimine puudub; seletuskirjas pole lauset, et sademevett ei suunata naabritele ega tänavale | Tartu ÜP 2040+ p 16.3; PT (Tartu tüüptekst p 3.12); M97 § 15 lg 1; TLV-kord p 5.1.3.6 | Asendiplaanil ainult geoaluse olemasolevad kõrgused | 04.1 KR-03, 05.1 AS-07, 01.3 TA-02…03 |
| TV-16 | Immutamine kavandatud ilma geoloogiata, mahu ja talvise toimimiseta | Tartu ÜP 2040+ p 16.3; PT p 3.12; TLV-kord p 5.1.3.7 | „Imbväljak täpsustatakse põhiprojektis" | 01.2 LD-08, 04.1 KR-04…05 |

## Rajatised

| # | Viga | Alus | Miks sisse jääb | Juhendis |
|---|---|---|---|---|
| TV-17 | Seletuskirjas pole lõiku rehvide puhtusest ja ehitusprahi väljakandumise vältimisest | Tartu LV 03.01.2023 määrus nr 1 § 10; TLV-kord p 5.1.3.13 | Nõue ei tule M97-st | 04.7 EA-01, 01.3 TA-01 |

## Muud levinud vead

| # | Viga | Alus | Juhendis |
|---|---|---|---|
| TV-18 | Sokli kõrgus jääb osaliselt PT vahemikust välja; tellija otsusel muutmata jäetud punktid tulevad menetluses tagasi | PT (Tartu tüüptekst p 3.7) | PT-3.7, VA-03, AR-05, LP-04 |
| TV-19 | Abihoonete arv ületab PT lubatut (säilivad abihooned unustatakse kokku lugeda) | PT (Tartu tüüptekst p 3.3) | PT-3.3, ME-04 |
| TV-20 | Joonistel väli „Kontrollis" tühi või tarkvara vaikeväärtus | PT (Tartu tüüptekst p 5.2); TLV-kord p 5.1.1.8 | PT-5.2, VO-13 |
| TV-21 | Tuletõrje veevõtukoht puudub joonistelt | M97 § 22 lg 1 p 8 | AS-16, KO-13, KR-15, TU-08 |
| TV-22 | Energiaarvutus ja energiamärgis pole EHR-is eraldi failidena | PT (Tartu tüüptekst p 5.1) | LD-09, LK-05 |
