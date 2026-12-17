# 08.2 Lõppkontroll enne EHR-i esitamist

| # | Kontrolli | Tüüpviga |
|---|---|---|
| LK-01 | `python tools/kontroll.py seis <projekti_kaust>/ylevaatus` lõpeb ilma lahtiste ja katmata punktideta | |
| LK-02 | Auditilogi on commititud ja push'itud; commit'i räsi on kirjas esitamise märkmes | |
| LK-03 | PDF-id on eksporditud **viimasest** versioonist (kuupäev templis = seletuskirja kuupäev) | |
| LK-04 | Failinimed = templi tähised; failide arv = jooniste loetelu + seletuskiri + lisad | |
| LK-05 | Lisad eraldi failidena: PT, ehitusala skeem, energiaarvutus, energiamärgis, tehnilised tingimused, geoloogia | Lisad polnud eraldi `[TV-22]` |
| LK-06 | Kõik failid digiallkirjastatud | |
| LK-07 | EHR taotlus: õige ehitis (kood), nimetus, otstarve, hooneosad, materjalid, küttesüsteemid, koordinaadid (vt 07) | `[TV-04]`…`[TV-11]` |
| LK-08 | Kõrvalehitiste teatised esitatud | `[TV-12]` |
| LK-09 | Ülevaatus on tehtud värske pilguga: vähemalt kaust 05 (joonised) ja 06 (numbrid) vaatas üle keegi, kes projekti ei joonestanud, või tehti vähemalt üks päev hiljem | |
