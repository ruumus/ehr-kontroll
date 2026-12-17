# 07.1 Ehitis ja koodid EHR taotlusel

**Eesmärk:** taotlusele on lisatud õige (juba olemasolev) ehitis, mitte uus duplikaat.

| # | Kontrolli | Alus |
|---|---|---|
| EK-01 | Kas PT või varasema menetlusega on uuele ehitisele juba EHR kood loodud? Vaata PT taotlust/otsust ja EHR-i ehitiste otsingut | M69 § 14 lg 2 |
| EK-02 | Kui kood on olemas: taotlusel „Ehitis(ed)" vaates otsi ehitis lehe lõpus kaardil ja lisa see; **ära loo uut** | M69 § 14 lg 2 |
| EK-03 | Kui kogemata loodi uus: kustuta see taotlusest | M69 § 14 lg 2 |
| EK-04 | Ehitise nimetus on ehitise üldine nimetus, mitte projekti nimi; vastab kasutamise otstarbele | M69; EHR juhend |
| EK-05 | Kasutamise otstarve koodiga | M51 lisa |
| EK-06 | Kõrvalehitised (piirdeaed jm) on lisatud eraldi teatisena, kui vaja | EhS lisa 1 |
| EK-07 | Ehitisealuse kontuuri koordinaadid (txt/csv/wkt, L-EST97, meetrites) üles laaditud; DXF-i EHR ei võta | EHR juhend |
| EK-08 | Lammutatud/säilivad ehitised on EHR-is õiges olekus | M69; TLV-kord 5.1.2.1 |
| EK-09 | EHR-is on õiged isikud ja rollid (omanik, projekteerija, kontrollija) | TLV-kord 5.1.1.10 |
