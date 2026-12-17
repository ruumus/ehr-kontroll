# 08.1 Lahtiste punktide sulgemine

**Eesmärk:** ükski varem leitud puudus ei lähe esitamisse teadmata kujul.

| # | Kontrolli | Kust |
|---|---|---|
| LP-01 | `python tools/kontroll.py ava <projekti_kaust>/ylevaatus` ei näita ühtki `✗` ega `?` punkti | Auditilogi |
| LP-02 | Kõik varasemad kontrolltabelid (ka väljaspool auditilogi, nt vanad .md failid) on üle vaadatud ja nende read logisse kantud | Projekti kaust |
| LP-03 | Iga teadlikult parandamata jäetud punkt on logis seisuga `–` ja põhjendusega (kes otsustas, miks) | Auditilogi |
| LP-04 | Teadlikult parandamata punkti risk on tellijale teada | Auditilogi |
| LP-05 | Kõik eelmise menetluse linna märkused (kui on kordusesitamine) on logis seisuga `✓` ja tõendiga | Auditilogi, linna kiri |
