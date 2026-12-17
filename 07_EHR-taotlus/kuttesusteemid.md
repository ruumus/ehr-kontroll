# 07.4 Küttesüsteemid EHR-is

**Reegel: iga soojusallikas = üks rida EHR-is.** Võta nimekiri `04_lahendus-teemade-kaupa/tehnosusteemid.md` koondtabelist. Allikad on seletuskiri (küte, ventilatsioon, jahutus) **ja** energiaarvutus.

| # | Kontrolli | Kui jah → EHR valik | Alus | Tüüpviga |
|---|---|---|---|---|
| KS-01 | Põhiküte (nt õhk-vesi soojuspump) | vastav valik | M67 § 5 | |
| KS-02 | Kas õhk-õhk soojuspumbal on küttevõimekus? (peaaegu alati jah) | „õhk-õhk soojuspump" | Kliimaministeeriumi selgitus | Kirjeldati jahutusena `[TV-07]` |
| KS-03 | Kas ventilatsiooniseadmel on elektriline järelküte (kalorifeer)? | „elektriotseküte" | e-ehitus ETA juhend p 4 | Järelküte oli energiaarvutuses, aga EHR-i ei kantud `[TV-10]` |
| KS-04 | Kas on kamin, ahi, pliit, keris? | „ahi, kamin, pliit" | M67 § 5 lg 1 ja 4 | Kamin seletuskirjas `[TV-11]` |
| KS-05 | Elektriline põrandaküte, radiaatorid, käterätikuivati | „elektriotseküte" | | |
| KS-06 | Kui seade küttevõimekust ei oma, on see seletuskirjas selgelt kirjas | – | | `[TV-07]` |
| KS-07 | Iga hooneosa juures on oma küttesüsteemid (kütmata kelder: mitte midagi) | | | |
