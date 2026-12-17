# 08.1 Lahtiste punktide sulgemine

**Eesmärk:** ükski varem leitud puudus ei lähe esitamisse teadmata kujul. Tüüpiline olukord: puudus on varasemas kontrollis kirjas, aga jääb parandamata ja linn märgib selle ära. `[TV-14]` `[TV-15]`

| # | Kontrolli | Kust | Tüüpviga |
|---|---|---|---|
| LP-01 | `python tools/kontroll.py ava <projekti_kaust>/ylevaatus` ei näita ühtki `✗` ega `?` punkti | Auditilogi | |
| LP-02 | Kõik varasemad kontrolltabelid (ka väljaspool auditilogi, nt vanad .md failid) on üle vaadatud ja nende read logisse kantud | Projekti kaust | Varasemate kontrolltabelite read jäid logisse kandmata `[TV-14]` |
| LP-03 | Iga teadlikult parandamata jäetud punkt on logis seisuga `–` ja põhjendusega (kes otsustas, miks) | Auditilogi | |
| LP-04 | Teadlikult parandamata punkti risk on tellijale teada (nt „linn võib küsida") | | Tellija otsusel muutmata jäetud punktid tulid menetluses märkusena tagasi `[TV-18]` |
| LP-05 | Kõik eelmise menetluse linna märkused (kui on kordusesitamine) on logis seisuga `✓` ja tõendiga | Auditilogi, linna kiri | |
