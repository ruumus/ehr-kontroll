# 07.2 Hooneosad

**Eesmärk:** EHR hooneosad vastavad M57 pinnaliikidele. Üldkasutatav pind ja tehnopind on eraldi hooneosad ning neid ei arvestata eluruumi pinda.

| # | Kontrolli | Alus | Tüüpviga |
|---|---|---|---|
| HO-01 | Eluruumi hooneosa pinnas on ainult eluruumid + abiruumid | M57 § 26, § 27 lg 3–4 | Kelder ja tehnoruum olid eluruumi pinnas `[TV-06]` |
| HO-02 | Üldkasutatav pind (nt kelder, panipaik) on eraldi hooneosa | M57 § 27 | `[TV-06]` |
| HO-03 | Tehnopind (tehnoruum) on eraldi hooneosa | M57 § 27 | `[TV-06]` |
| HO-04 | Hooneosade pindade summa = suletud netopind | M57 § 36 lg 2 | |
| HO-05 | Igal hooneosal on küttesüsteemid täidetud (vt `kuttesusteemid.md`) | M67 § 5 | |
| HO-06 | Tubade arv, köögid, avatud köögid, rõdud | e-ehitus juhend | |
| HO-07 | Köetav pind ja madala temperatuuriga pind | M57 | |

Hea tava: asendiplaani tehniliste näitajate tabelis on read „Üldkasutatav pind" ja „Tehnopind" eraldi.
