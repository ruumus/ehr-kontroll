# 07.1 Ehitis ja koodid EHR taotlusel

**Eesmärk:** taotlusele on lisatud õige (juba olemasolev) ehitis, mitte uus duplikaat.

| # | Kontrolli | Alus | Tüüpviga |
|---|---|---|---|
| EK-01 | Kas PT või varasema menetlusega on uuele ehitisele juba EHR kood loodud? Vaata projekti `EHR_koodid.md` ja PT taotlust | M69 § 14 lg 2 | `[TV-04]` |
| EK-02 | Kui kood on olemas: taotlusel „Ehitis(ed)" vaates otsi ehitis lehe lõpus kaardil ja lisa see; **ära loo uut** | M69 § 14 lg 2 | Loodi uus kood, kuigi PT-ga oli kood juba olemas `[TV-04]` |
| EK-03 | Kui kogemata loodi uus: kustuta see taotlusest | | |
| EK-04 | Ehitise nimetus = otstarbe nimetus (nt „Üksikelamu") | Soovituslik | `[TV-05]` |
| EK-05 | Kasutamise otstarve koodiga (11101) | M51 | |
| EK-06 | Kõrvalehitised (piirdeaed jm) on lisatud eraldi teatisena, kui vaja | EhS lisa 1 | `[TV-12]` |
| EK-07 | Ehitisealuse kontuuri koordinaadid (txt/csv/wkt, L-EST97, meetrites) üles laaditud; DXF-i EHR ei võta | EHR juhend | |
| EK-08 | Lammutatud/säilivad ehitised on EHR-is õiges olekus | | |
| EK-09 | EHR-is on õiged isikud ja rollid (omanik, projekteerija, kontrollija) | TLV-kord 5.1.1.10 | |
