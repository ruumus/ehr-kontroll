# 04.4 Tehnosüsteemid

## Põhimõte

Kirjelda **mida seade suudab**, mitte milleks kasutaja seda plaanib kasutada. EHR tehnilised andmed iseloomustavad ehitist, mitte kasutaja käitumist (Kliimaministeeriumi selgitus). `[TV-07]`

## Kontroll

| # | Kontrolli | Kust | Tüüpviga |
|---|---|---|---|
| TS-01 | **Kõik soojusallikad** on loetletud ühes kohas (põhiküte, lisaküte, järelküte, kamin/ahi, elektriboiler, õhk-õhk soojuspumbad) | Seletuskiri küte + energiaarvutus | Kamin ja vent järelküte olid tekstis, aga EHR-is mitte `[TV-10]` `[TV-11]` |
| TS-02 | Õhk-õhk soojuspump: kas seadmel on küttevõimekus? Kui jah, siis on see ka küttesüsteem | Seletuskiri jahutus | Kirjeldati ainult jahutusena `[TV-07]` |
| TS-03 | Ventilatsiooniseadme järelküte: elektriline või vesi? Elektriline = elektriotseküte | Seletuskiri vent + energiaarvutus | Järelküte oli energiaarvutuses, aga EHR-i ei kantud `[TV-10]` |
| TS-04 | Seadmete võimsused ja õhuhulgad | Seletuskiri | |
| TS-05 | Veevarustus: liitumine, sügavus, veemõõdusõlme asukoht ja külmumiskaitse | Seletuskiri, asendiplaan | |
| TS-06 | Kanalisatsioon: liitumine, toru, isevoolsus | Seletuskiri, asendiplaan | |
| TS-07 | Sademevesi: vt `krunt-ja-valisrajatised.md` KR-03…05 | | `[TV-15]` `[TV-16]` |
| TS-08 | Elekter: liitumisvõimsus, kaabli trass, tootmisliitumine (PV) | Seletuskiri, asendiplaan | |
| TS-09 | Side | Seletuskiri, asendiplaan | |
| TS-10 | Trassid asendiplaanil, mitte ainult „täpsustatakse põhiprojektis" | Asendiplaan | `[TV-14]` |
| TS-11 | Tehnilised tingimused taotletud / olemas | Lisad | |
| TS-12 | Välisosade müra naabri suunas | Seletuskiri | |

## Küttesüsteemide koondtabel EHR jaoks

| Seade | Liik | Kus kirjas (seletuskiri / energiaarvutus) | EHR küttesüsteemi valik | Hooneosad |
|---|---|---|---|---|
| Õhk-vesi soojuspump | põhiküte | | | |
| Õhk-õhk soojuspump | (küte + jahutus?) | | „õhk-õhk soojuspump" | |
| Ventilatsiooni elektriline järelküte | lisaküte | | „elektriotseküte" | |
| Kamin / ahi / pliit | lisaküte | | „ahi, kamin, pliit" | |
| Elektriline põrandaküte / radiaator | | | „elektriotseküte" | |
