# Allikad ja viidete nimekiri

Projekti kontrollitakse **kolmel tasandil**. Iga tasand sisaldab nõudeid, mida teistes ei ole.

1. **Riiklikud õigusaktid ja standardid** kehtivad igale projektile.
2. **Kohaliku omavalitsuse dokumendid** (üldplaneering, linna määrused, läbivaatamise kord) kehtivad selle linna projektidele.
3. **Objekti lähtedokumendid** (PT või DP, tehnilised tingimused, geoalus) kehtivad ainult sellele objektile.

Kontrollpunktide veerus **Alus** viidatakse allpool toodud lühenditele. **Iga kontrollpunkt peab tuginema mõnele siin loetletud allikale.** Punkti, millel alust pole, juhendisse ei lisata.

## Kuidas kasutada

- **Määruste sätete vastu kontrollitakse otse Riigi Teataja tekstist.** Kohalduvate aktide loetelu on failis [`maarused/loetelu.csv`](maarused/loetelu.csv). Tööriist laadib iga akti kehtiva redaktsiooni kohalikuks koopiaks, uuendab seda, kui koopia on üle 30 päeva vana, ja lisab auditisse rea **iga sätte** kohta (vt [`maarused/README.md`](maarused/README.md)). Juhendis endas määruste teksti ei hoita.
- Riigi Teataja lingid on kujul `…/akt/<id>?leiaKehtiv`: link avab akti **kehtiva** redaktsiooni. Kontrolli redaktsiooni kuupäev enne ülevaatust ja kirjuta see auditilogisse (AL-01).
- Standardid on tasulised ja litsentseeritud, seega neid repos ei ole. **Kontrollija peab ise omama iga standardit, mille vastu ta kontrollib** (AL-04). Hoia oma koopiaid kaustas [`evs/`](evs/README.md): selle sisu gitti ei lähe.
- Kui standard kontrollijal puudub, märgi sellele tuginev punkt `?` ja kirjuta märkusesse „standard puudub kontrollijal". Standardi nõuet ei kontrollita mälu ega teisese allika järgi.

## 1. Riiklikud õigusaktid

Auditis sätete kaupa (loetelu.csv): kõik 13 akti. Täielikult M97, M57, M51, M67, M85, M36; ülejäänutel on ulatus kitsendatud ainult sätetele, mis ei puuduta ehitusprojekti (kasutusluba, eriehitised, järelevalve, registri pidamine, teostusmõõdistamine, mõõtmismeetodid, arvutusvalemid). Iga akti ulatus ja põhjendus on loetelus.

| Lühend | Akt | Riigi Teataja | Mida sealt kontrollida | Kus juhendis |
|---|---|---|---|---|
| EhS | Ehitusseadustik | [105032015001](https://www.riigiteataja.ee/akt/105032015001?leiaKehtiv) | § 8, § 11 ohutus; § 13 projekt; lisa 1 luba/teatis | 01, 04 |
| M97 | MKM 17.07.2015 m nr 97 „Nõuded ehitusprojektile" | [118072015007](https://www.riigiteataja.ee/akt/118072015007?leiaKehtiv) | Kogu määrus punkthaaval | 03.1 |
| M57 | MKM 05.06.2015 m nr 57 „Ehitise tehniliste andmete loetelu ja arvestamise alused" | [110062015008](https://www.riigiteataja.ee/akt/110062015008?leiaKehtiv) | Kogu määrus punkthaaval | 06, 07.2 |
| M51 | MKM 02.06.2015 m nr 51 „Ehitise kasutamise otstarvete loetelu" | [105062015001](https://www.riigiteataja.ee/akt/105062015001?leiaKehtiv) | Otstarbe kood (lisa) | 07.1 |
| M67 | MKM 19.06.2015 m nr 67 „Teatiste, ehitus- ja kasutusloa ja nende taotluste vorminõuded…" | [126062015010](https://www.riigiteataja.ee/akt/126062015010?leiaKehtiv) | Taotluse andmed | 07 |
| M69 | Ehitisregistri põhimäärus | [126062015013](https://www.riigiteataja.ee/akt/126062015013?leiaKehtiv) | § 14 lg 2 ehitise kood | 07.1 |
| M34 | MKM 14.04.2016 m nr 34 „Topo-geodeetilisele uuringule ja teostusmõõdistamisele esitatavad nõuded" | [119042016003](https://www.riigiteataja.ee/akt/119042016003?leiaKehtiv) | Lisa 1: digitaalsel joonisel kasutatavad leppemärgid ja kihijaotus | 01.2, 05.1 |
| M85 | MKM 02.07.2015 m nr 85 „Eluruumile esitatavad nõuded" | [103072015034](https://www.riigiteataja.ee/akt/103072015034?leiaKehtiv) | Eluruumi kõrgus, valgus | 04.2 |
| SM17 | SiM 30.03.2017 m nr 17 „Ehitisele esitatavad tuleohutusnõuded ja nõuded tuletõrje veevarustusele" | [104042017014](https://www.riigiteataja.ee/akt/104042017014?leiaKehtiv) | Tuleohutus | 04.5 |
| M63 | EIM 11.12.2018 m nr 63 „Hoone energiatõhususe miinimumnõuded" | [113122018014](https://www.riigiteataja.ee/akt/113122018014?leiaKehtiv) | Energiatõhusus | 04.6 |
| M58 | MKM 05.06.2015 m nr 58 „Hoone energiatõhususe arvutamise metoodika" | [105072023291](https://www.riigiteataja.ee/akt/105072023291?leiaKehtiv) | Energiaarvutus | 04.6 |
| M36 | MKM 30.04.2015 m nr 36 „Nõuded energiamärgise andmisele ja energiamärgisele" | [106052015002](https://www.riigiteataja.ee/akt/106052015002?leiaKehtiv) | Energiamärgis | 04.6 |
| SoM | Sotsiaalministri määrus „Müra normtasemed elu- ja puhkealal, elamutes…“ | kehtiv redaktsioon vajab täpsustamist (RT näitab 2025. a redaktsiooni kehtetuna) | Tehnosüsteemide müra | 04.4 |
| KeM71 | KeM 16.12.2016 m nr 71 (välisõhus leviva müra normtasemed) | otsi pealkirja järgi | Välisseadmete müra | 04.4 |
| PlanS | Planeerimisseadus | otsi pealkirja järgi | § 125 lg 5 PT kehtivus | 01.2 |
| KeeleS | Keeleseadus | otsi pealkirja järgi | Eestikeelsed tekstid | 05.3 |

Lingid on kontrollitud 17.12.2026. Kui link avab kehtetu akti, otsi Riigi Teatajast akti pealkirja järgi.

## 2. Standardid

Kontrollija täidab veeru „Mul olemas" enne ülevaatust (oma koopias, mitte repos). Väljaannet kontrolli [evs.ee](https://www.evs.ee) poest: seletuskirjas viidatud väljaanne võib erineda.

| Lühend | Standard | Mida sealt kontrollida | Kus juhendis | Mul olemas |
|---|---|---|---|---|
| EVS 932 | EVS 932 „Ehitusprojekt" | Jooniste tähised, koosseis, vormistus | 03.2, 05 | ☐ |
| EVS 843 | EVS 843 „Linnatänavad" | Parkimiskohtade arv ja mõõdud | 04.1 | ☐ |
| EVS 939-3 | EVS 939-3 „Puittaimed haljastuses. Osa 3" | Puude kaitse ehitusel | 04.1, 04.7 | ☐ |
| EVS 842 | EVS 842 „Ehitiste heliisolatsiooninõuded" | Piirdekonstruktsioonide mürapidavus | 04.3 | ☐ |
| EVS 840 | EVS 840 „Radoonikindla hoone projekteerimine" | Radooniohutus | 04.3 | ☐ |
| EVS 812-3 | EVS 812-3 „Ehitiste tuleohutus. Osa 3: Küttesüsteemid" | Küttekolded, korstnad | 04.5 | ☐ |
| EVS 812-6 | EVS 812-6 „Ehitiste tuleohutus. Osa 6: Tuletõrje veevarustus" | Veevõtukoht ja kaugus | 04.1, 04.5 | ☐ |
| EVS-EN 1990…1997 | Eurokoodeksid koos rahvuslike lisadega | Konstruktsioonid, koormused | 04.3 | ☐ |
| EVS-EN 17037 | „Päevavalgus hoonetes" | Päevavalgus eluruumides | 04.2 | ☐ |
| EVS-EN ISO 9972 | „Hoonete soojusisolatsioon. Õhupidavuse määramine. Ventilaatori survetest" | Õhulekkearvu mõõtmine (M58 § 9 lg 3); vajalik kasutusloa etapis, ehitusloa etapis kasutatakse baasväärtust | 04.6 | ☐ |
| EVS-EN 12464-1 | „Valgustus. Töökohtade valgustus. Osa 1: Siseruumides töökohad" | Valgustus (M58 § 6 lg 4); elamus kasutatakse M58 tabelit 1, vaja ainult mitteelamul | 04.6 | ☐ |
| EVS-EN 16798-1 | „Hoonete energiatõhusus. Hoonete ventilatsioon. Osa 1" | Sisekliima lähteandmed; määrus seda ei nimeta, aga seletuskiri võib sellele viidata | 04.6 | ☐ |

Seletuskiri võib viidata ka teistele standarditele (M97 § 4 lg 4). Lisa iga sellise standardi rida oma ülevaatuse märkmetesse ja kontrolli punkt AL-04.

## 3. Kohalik tasand: Tartu

| Lühend | Dokument | Mida sealt kontrollida | Kus juhendis |
|---|---|---|---|
| TLV-kord | „Ehitusprojektide läbivaatamise kord Tartu Linnavalitsuses", kinnitatud 22.04.2025, protokoll nr 31 ([PDF](https://tartu.ee/sites/default/files/uploads/Arhitektuur_ja_ehitus/Ehitusprojektide_l%C3%A4bivaatamise_kord_2025.pdf)) | Linna enda kontrollnimekiri | 01.4 |
| ÜP | Tartu linna üldplaneering 2040+ | Arhitektuuriasum; p 3.1.2 piirded; p 16.3 sademevesi | 02.2 |
| TLV-m1 | Tartu LV 03.01.2023 määrus nr 1 „Tee liiklusväliseks otstarbeks kasutamise ja sulgemise kord" (kehtiv terviktekst 01.06.2026, RT 428052026021) | § 11 lg 4 sõidukite rehvide puhtus; § 10 sulgemine ja kaevetööd; § 11 puittaimede kaitse (sätted loetelus kui TLV-m1) | 04.7 |
| JHE | Tartu linna jäätmehoolduseeskiri | Jäätmekäitlus | 04.7 |

## 4. Objekti tasand

Need dokumendid hoitakse projekti privaatses kaustas (nt [`projektid/`](projektid/README.md)), mitte repos.

| Lühend | Dokument | Mida sealt kontrollida |
|---|---|---|
| PT | Projekteerimistingimused (või DP) koos lisadega | **Iga punkt eraldi**, vt 02.1 |
| TT | Võrguvaldajate tehnilised tingimused | Liitumised, trassid |
| GEO | Geodeetiline alusplaan ja aruanne | Alus, leppemärgid, kõrgused |
| EGT | Geoloogia (uuring või fond) | Vundament, immutamine |
| EA | Energiaarvutus | Soojusallikad, pinnad, U-arvud |

## Allikate kontroll

| # | Kontrolli | Alus |
|---|---|---|
| AL-01 | `kontroll.py maarused` on käivitatud ja ükski koopia pole üle 30 päeva vana; redaktsioonid on projekti failis satted.csv | – (töövõte) |
| AL-02 | Kohaliku omavalitsuse läbivaatamise korra uusim versioon on kasutusel | TLV-kord |
| AL-03 | Seletuskirja normide loetelu sisaldab ainult kehtivaid akte õigete numbrite ja kuupäevadega | M97 § 4 lg 4 |
| AL-04 | Kontrollijal on olemas iga standard, mille vastu ta kontrollib, sh seletuskirjas viidatud standardid; puuduva standardi punktid on `?` | – (töövõte) |
