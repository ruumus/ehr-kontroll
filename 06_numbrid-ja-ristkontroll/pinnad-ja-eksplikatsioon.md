# 06.1 Pinnad ja eksplikatsioon

## Ümardamise reegel

**Iga ruumi pind ümardatakse enne summeerimist. Summa peab tulema kuvatud ridade liitmisel.** Revit liidab vaikimisi ümardamata väärtused ja ümardab alles summa, nii et summa võib erineda kuvatud ridade summast 0,1 m² võrra. Menetleja liidab kuvatud read.

M57 § 36 lg 2 järgi esitatakse pinnad ühe kümnendkoha täpsusega. Kontrollija liidab eksplikatsiooni kuvatud read ise kokku ja võrdleb summaga.

Lahendus Revitis: loo arvutuslik parameeter `ROUND(Area × 10) / 10` ja summeeri seda, või kontrolli summa Excelis.

## Kontroll

| # | Kontrolli | Kust | Alus |
|---|---|---|---|
| PI-01 | Eksplikatsiooni summa = kuvatud ridade käsitsi summa (igal lehel, kus eksplikatsioon esineb) | Plaanid | M97 § 2 lg 1, M57 § 36 lg 2 |
| PI-02 | Seletuskirja ruumitabel = joonise eksplikatsioon | Seletuskiri, plaanid | M97 § 2 lg 1 |
| PI-03 | Igal ruumil pinnaliik M57 järgi: eluruum, üldkasutatav pind, tehnopind (kelder ja garaaž ei ole eluruumi pind) | Eksplikatsioon | M57 § 24 lg 3, § 26, § 27 lg 3 |
| PI-04 | Pinnaliikide summa = suletud netopind | Tehnilised näitajad | M57 § 22–27 |
| PI-05 | Köetav pind = köetavate ruumide summa (kuvatud väärtustest) | Tehnilised näitajad, energiaarvutus | M57 § 28 |
| PI-06 | Kasutamise otstarbe pind (ühe otstarbe korral = suletud netopind) | Tehnilised näitajad | M57 § 23 |

## Pinnaliikide abitabel

| Ruum | Pind (ümardatud) | Pinnaliik (M57) | Köetav? | Hooneosa EHR-is |
|---|---|---|---|---|
| | | eluruum / abiruum / üldkasutatav / tehnopind | jah / ei / madal temp | |
| **Kokku** | | | | |
