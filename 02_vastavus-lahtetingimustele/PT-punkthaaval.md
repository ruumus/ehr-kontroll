# 02.1 Projekteerimistingimused punkthaaval

**Eesmärk:** iga PT punkt on projektis täidetud ja selle kohta on tõend (joonis + koht või seletuskirja punkt + lk). See on kõige olulisem kontroll. Kui enesekontroll tehakse ainult määruse nr 97 vastu, jäävad PT punktid kontrollimata ja neist tuleb suur osa arhitektuuriteenistuse ja linnainseneri märkustest. `[TV-01]` `[TV-15]` `[TV-16]`

## Kuidas teha

1. Kopeeri PT tekst täies mahus tabelisse, **üks punkt = üks rida**.
2. Iga rea juures märgi, kus see on täidetud. Kui PT ütleb „näidata asendiplaanil" või „esitada joonis", siis seletuskiri ei ole tõend.
3. Kui PT punkt on numbriline (kõrgus, sokkel, %, pind), kirjuta kõrvale projekti tegelik arv ja võrdle.

## Tartu PT tüüpstruktuur ja kontroll

Allpool on Tartu PT tüüppunktid (Tartu PT tüüptekstide põhjal). Kontrolli alati konkreetse PT teksti järgi.

| ID | Nõue (tüüptekst) | Kus peab olema | Kontrolli | Tüüpviga |
|---|---|---|---|---|
| PT-3.1 | Ehitusala: vt lisa 1; lubatud ehitisealune pind | **Asendiplaan** | Ehitusala piir kantud asendiplaanile; hoone on ehitusalas; ehitisealune pind ≤ lubatud | Ehitusala ainult seletuskirja lisana `[TV-01]` |
| PT-0 | Väljakujunenud tänavapoolne ehitusjoon | **Asendiplaan** | Ehitusjoon kantud; hoone kaugus tänavapoolsest piirist mõõdetud | Puudus `[TV-01]` |
| PT-3.2 | Täisehitus ≤ X % (arvutus asendiplaanil) | Asendiplaan | Arvutus tabelina: iga ehitis + summa + % | |
| PT-3.3 | Hoonete arv krundil | Asendiplaan | Kõik säilivad + uued kokku lugeda | Säilivad abihooned unustati kokku lugeda `[TV-19]` |
| PT-3.5 | Korruste arv | Lõige, vaated | | |
| PT-3.6 | Lubatud suurim kõrgus ±0,00-st | **Vaated**, lõige | Harja/korstna kõrgus vaatel numbrina | Vaadetel kõrgusi polnud `[TV-03]` |
| PT-3.7 | Sokli kõrgus planeeritud maapinnast | Vaated, lõige | Sokkel igal vaatel ja lõikel vahemikus | Sokkel jäi osaliselt PT vahemikust välja `[TV-18]` |
| PT-3.8 | Katus, kalle, katusekate | Vaated, katuseplaan | | |
| PT-3.11 | Välisviimistlus, värvilahendus kataloogi alusel | Vaated | Toonid koodiga (RAL/NCS) | |
| PT-3.12 | Vertikaalplaneerimine asendiplaanil, katendid; sademevee käitlemise lahendus ehitusprojekti koosseisus | **Asendiplaan**, seletuskiri | Planeeritud kõrgused, kalded, katendite leppemärgid; sademevee lahendus koos mahuga | „Täpsustatakse põhiprojektis" `[TV-15]` `[TV-16]` |
| PT-3.13 | Piirded, kõrgus, naabrite kõrgusjoon, **esitada joonis** | Piirde joonis, asendiplaan | Joonis olemas; teatis vajadusel | `[TV-12]` |
| PT-3.14 | Haljastus, EVS 939-3, min %, kõrghaljastus % | Asendiplaan + seletuskiri | Haljastus % ja kõrghaljastus % arvutusena asendiplaanil | Ainult seletuskirjas `[TV-01]` |
| PT-3.15 | Parkimine (EVS 843), oma krundil | Asendiplaan | Kohtade arv ja mõõdud | |
| PT-3.16 | Jäätmekäitlus (ehitamine + kasutamine) | Seletuskiri, asendiplaan | | |
| PT-3.17 | Hoone number (näidata joonistel) | Vaade, asendiplaan | | |
| PT-3.18 | Välisvalgustus sissepääsudel ja numbrimärgil | Vaade, seletuskiri | | |
| PT-4.1 | Insenertehniline lahendus (VK, elekter, side, küte, vent); tehnilised tingimused | Seletuskiri, asendiplaan | Trassid asendiplaanil | Trassid „täpsustatakse põhiprojektis" `[TV-14]` |
| PT-5.1 | M97, energiatõhusus, müra; **energiamärgis** | Lisad | | |
| PT-5.2 | Koostab või kontrollib pädev spetsialist | Tiitel, nurgatempel | Kontrollija nimi ja kutse templis | Väli „Kontrollis" tühi `[TV-20]` |
| PT-5.3 | Geoalus M 1:500, Geoarhiiv, viide tegijale (ettevõtja, töö nr, aeg, kõrgussüsteem) | Asendiplaan + seletuskiri | | |
| PT-5.4 | Põhijoonised 1:100 (1:50, 1:200) | Templid | | |
| PT-5.5 | Viide LV korraldusele PT määramise kohta | Seletuskiri | | |
| PT-6 | Kaasamine (Päästeamet, naabrid) | – | Teadmiseks: naabrid kaasatakse, seega naabrusõigused (vari, sademevesi, müra) peavad olema lahendatud | |

## „Täpsustatakse põhiprojektis" kontroll

Otsi seletuskirjast (Ctrl+F) sõnu **„täpsustatakse", „põhiprojekt", „hiljem", „vajadusel"**. Iga leiu kohta küsi:

- Kas PT, ÜP või linn nõuab seda ehitusloa staadiumis? Kui jah, tuleb lahendus anda kohe.
- Kas see mõjutab naabreid (sademevesi, müra, vari)? Kui jah, tuleb lahendus anda kohe.
