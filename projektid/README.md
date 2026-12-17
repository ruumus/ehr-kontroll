# projektid/

Siia pane konkreetsete projektide ülevaatuse kaustad, nt `projektid/<töö nr>/ylevaatus/audit.csv`. Kausta sisu **ei commitita** (vt `.gitignore`), sest projektiandmed on privaatsed.

Kui soovid projekti logi versioonihaldusesse panna, tee projekti kaustast eraldi privaatne git-repo.

Uue ülevaatuse alustamine:

```
python tools/kontroll.py uus projektid/<töö nr>/ylevaatus v01 "Ees Perenimi"
```
