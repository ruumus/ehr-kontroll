# Määruste kohalik koopia

Siin kaustas on kohalduvate määruste koopiad Riigi Teatajast. **Repos on ainult `loetelu.csv` ja see fail.** Koopiad (`<lühend>.xml`, `<lühend>.json`) tekivad tööriistaga ega lähe gitti.

## Kuidas see töötab

1. `loetelu.csv` ütleb, milliste aktide vastu kontrollitakse: lühend, Riigi Teataja akti number (ükskõik milline selle akti redaktsioon), pealkiri, ulatus ja põhjendus.
2. `python tools/kontroll.py maarused` laadib iga akti **kehtiva** redaktsiooni Riigi Teataja avalikust API-st, kui koopia puudub.
3. Kui koopia on **vanem kui 30 päeva**, kontrollib tööriist igal kasutamisel, kas Riigi Teatajas on uuem redaktsioon. Kui on, laaditakse see alla ja teatatakse. `--uuenda` kontrollib kohe, vanusest sõltumata.
4. Koopia jagatakse sätete kaupa: iga lõige või punkt on üks kontrollpunkt (nt `M97-7.1.4` = § 7 lg 1 p 4, `M57-12a.1` = § 12¹ lg 1).
5. Kui Riigi Teatajat ei saa kätte (võrk puudub), kasutatakse olemasolevat koopiat ja antakse hoiatus.

## Veerg „ulatus“

Tühi = kõik sätted. Muidu paragrahvide vahemikud, nt `7-25,35-46`. Ulatust kitsendatakse ainult siis, kui ülejäänud sätted ei puuduta ehitusprojekti (nt registri pidamine, mõõtmismeetodid). Põhjus kirjutatakse veergu „markus“. Kõik ulatusse jäävad sätted lähevad auditisse; mittekohalduv säte märgitakse seal `–` koos põhjendusega.

## Mida tööriist ei loe

Määruste lisad (tabelid, vormid, leppemärgid) on Riigi Teatajas eraldi failid. Nende vastu kontrollitakse juhendi punktide kaudu (nt M34 lisa 1 leppemärgid: 05.1 AS-21…25).

## Lisad (tabelid)

Kui `ulatus` sisaldab `L1`, loetakse akti lisa 1 (PDF Riigi Teatajast, kohalik koopia `maarused/<lühend>_lisa1_<redaktsioon>.pdf`). Iga tabeli rida on üks säte, tunnus `<lühend>-L1.<rühm>.<rida>`. Selleks on vaja `pip install pdfplumber`. Uue redaktsiooni korral laetakse PDF uuesti ja muutunud read tulevad `kontroll.py muutunud` kaudu.
