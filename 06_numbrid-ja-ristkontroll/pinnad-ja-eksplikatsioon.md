# 06.1 Pinnad ja eksplikatsioon

## Ümardamise reegel

**Iga ruumi pind ümardatakse enne summeerimist. Summa peab tulema kuvatud ridade liitmisel.** Revit liidab vaikimisi ümardamata väärtused ja ümardab alles summa, nii et summa võib erineda kuvatud ridade summast 0,1 m² võrra. Menetleja liidab kuvatud read. `[TV-08]`

Näide: ruumid 25,04 + 30,33 + 27,72 + 14,14 + 5,34 = 102,57 → Reviti summa **102,6**; kuvatud ridade 25,0 + 30,3 + 27,7 + 14,1 + 5,3 summa on **102,4**.

Lahendus Revitis: loo arvutuslik parameeter `ROUND(Area × 10) / 10` ja summeeri seda, või kontrolli summa Excelis.

## Kontroll

| # | Kontrolli | Kust | Alus | Tüüpviga |
|---|---|---|---|---|
| PI-01 | Eksplikatsiooni summa = kuvatud ridade käsitsi summa (igal lehel, kus eksplikatsioon esineb) | Plaanid | M97 § 2 lg 1, M57 § 36 lg 2 | `[TV-08]` |
| PI-02 | Seletuskirja ruumitabel = joonise eksplikatsioon | Seletuskiri, plaanid | | |
| PI-03 | Igal ruumil pinnaliik M57 järgi: eluruum, abiruum, üldkasutatav pind, tehnopind | Eksplikatsioon | M57 § 26–27 | Kelder ja tehnoruum arvestati eluruumi pinda `[TV-06]` |
| PI-04 | Pinnaliikide summa = suletud netopind | Tehnilised näitajad | M57 | Pinnaliikide tabelist puudus kelder, summa ei võrdunud suletud netopinnaga `[TV-06]` |
| PI-05 | Köetav pind = köetavate ruumide summa (kuvatud väärtustest) | Tehnilised näitajad, energiaarvutus | | Erinevus 0,1 m² ümardamise tõttu `[TV-08]` |
| PI-06 | Kasutamise otstarbe pind (ühe otstarbe korral = suletud netopind) | Tehnilised näitajad | M57 | |

## Pinnaliikide abitabel

| Ruum | Pind (ümardatud) | Pinnaliik (M57) | Köetav? | Hooneosa EHR-is |
|---|---|---|---|---|
| | | eluruum / abiruum / üldkasutatav / tehnopind | jah / ei / madal temp | |
| **Kokku** | | | | |
