# 01.2 Lähtedokumendid

**Eesmärk:** enne projekteerimist ja enne esitamist on kõik lähteandmed olemas, kehtivad ja projekti kaustas ühes kohas.

| # | Kontrolli | Kust | Alus | Tüüpviga |
|---|---|---|---|---|
| LD-01 | PT on määratud (korraldus nr ja kuupäev olemas), mitte ainult kavand | LV korraldus | EhS § 26–33 | Seletuskirjas viidati kavandile ilma korralduse numbrita |
| LD-02 | PT lisad (ehitusala skeem jm) on projekti kaustas ja neid on **joonisele kantud**, mitte ainult seletuskirja lisatud | PT lisa 1 | PT | Ehitusala skeem oli lisana, asendiplaanil puudus `[TV-01]` |
| LD-03 | Detailplaneeringu olemasolu kontrollitud (DP puudumisel PT) | Planeeringute register, PT | | |
| LD-04 | Geodeetiline alusplaan: ajakohane, õige mõõtkavaga (Tartu PT: M 1:500), registreeritud Geoarhiivis | Geoalus, aruanne | PT p 5.3 | |
| LD-05 | Geoalus on olemas **originaal-DWG-na** (mitte lõhutud/„exploded") ja seda kasutatakse asendiplaanil originaalkujul | Projekti kaust | M34 lisa 2 | Kasutati lõhutud („exploded") DWG-d, leppemärgid kadusid `[TV-13]` |
| LD-06 | **EHR koodid** on kirja pandud: lammutatav hoone, säilivad ehitised, PT menetlusega loodud uus ehitis | EHR, PT taotlus | M69 § 14 lg 2 | Ehitusloa taotlusele loodi uus kood, kuigi PT-ga oli juba kood olemas `[TV-04]` |
| LD-07 | Võrguvaldajate tehnilised tingimused (vesi, kanal, elekter, side, tootmisliitumine) on taotletud või on põhjendus, miks olemasolev liitumine sobib | Seletuskiri p 6 | M97 § 18–21 | |
| LD-08 | Ehitusgeoloogia: kui kavandatakse immutamist või vundament vajab, on olemas uuring või vähemalt EGT andmed (fond.egt.ee) | Seletuskiri, lisad | ÜP 2040+ p 16.3 | „Ehitusgeoloogilised uuringud puuduvad" + immutamine `[TV-16]` |
| LD-09 | Energiaarvutus ja energiamärgis on valmis ning EHR-i eraldi failidena lisamiseks olemas | Lisad | PT p 5.1 | Lisad polnud EHR kaustas eraldi failidena `[TV-22]` |
| LD-10 | Naaberkinnistute andmed (aadress, katastritunnus, hooned) on kirjas; arvesta, et neid kaasatakse menetlusse | Maa-amet, EHR | EhS § 42 lg 6 | |

## Projekti kausta „EHR koodid" plokk

Lisa iga projekti kausta (nt `EHR_koodid.md`):

```
Lammutatav hoone:        ...........  (EHR kood, lammutusprojekti töö nr)
Säilivad ehitised:       ...........
PT taotlusega loodud:    ...........  (dok. nr, kuupäev)  ← kasuta seda ehitusloa taotlusel!
Ehitusloa taotlus:       ...........  (dok. nr)
```
