# EHR-kontroll: ehitusprojekti ülevaatuse juhend

Kontrollnimekirjad, mille järgi üle vaadata üksikelamu (ja sarnase väikeehitise) ehitusprojekt enne selle esitamist ehitisregistrisse (EHR) ehitusloa või -teatise menetlusse.

Juhend liigub **üldisemast täpsemaks**: menetlus → lähtetingimused → koosseis → sisulised lahendused → joonised → numbrid → EHR vorm → lõppkontroll. Kõrgema taseme viga (vale menetlus, täitmata PT punkt) muudab madalama taseme kontrolli mõttetuks, seega mine järjekorras.

Alusta failist [00_kuidas-kasutada.md](00_kuidas-kasutada.md).

```
.
├── 00_kuidas-kasutada.md            põhimõtted, auditilogi, töövoog
├── 00_allikad.md                    mille vastu kontrollitakse (riik, linn, objekt)
├── 01_menetlus/                     kas õiged dokumendid ja menetlus
│   ├── ehitised-ja-dokumendid.md       EhS lisa 1: luba/teatis iga ehitise kohta
│   ├── lahtedokumendid.md              PT, geoalus, EHR koodid, tehn. tingimused
│   └── kohalikud-nouded/
│       ├── tartu.md                    Tartu ÜP 2040+, LV määrused, korduvad märkused
│       └── tartu-labivaatamise-kord.md linna enda kontrollnimekiri ↔ juhendi punktid
├── 02_vastavus-lahtetingimustele/
│   ├── PT-punkthaaval.md               iga PT punkt: kus täidetud (joonis/lk)
│   └── uldplaneering.md
├── 03_koosseis-ja-vormistus/
│   ├── m97-koosseis.md
│   └── vormistus.md                    tiitel, nurgatemplid, kuupäevad, allkirjad
├── 04_lahendus-teemade-kaupa/
│   ├── krunt-ja-valisrajatised.md
│   ├── arhitektuur-ja-kasutusohutus.md
│   ├── konstruktsioonid.md
│   ├── tehnosusteemid.md
│   ├── tuleohutus.md
│   ├── energiatohusus.md
│   └── ehitusaegne-korraldus.md
├── 05_joonised-lehekaupa/
│   ├── asendiplaan.md
│   ├── plaanid.md
│   └── vaated-ja-loiked.md
├── 06_numbrid-ja-ristkontroll/
│   ├── pinnad-ja-eksplikatsioon.md
│   ├── tehnilised-naitajad.md
│   └── seletuskiri-vs-joonised.md
├── 07_EHR-taotlus/
│   ├── ehitis-ja-koodid.md
│   ├── hooneosad.md
│   ├── materjalid.md
│   └── kuttesusteemid.md
├── 08_enne-esitamist/
│   ├── lahtised-punktid.md
│   └── lopukontroll.md
├── 99_tuupvead/
│   └── tuupvead.md                     levinud vead: põhjus, õiguslik alus, juhendi punkt
├── naidis/audit.csv                 auditilogi näidis
└── tools/kontroll.py                auditilogi loomine ja kontroll
```

## Viited tüüpvigadele

Ridade lõpus olev viide nagu `[TV-08]` tähendab, et punkt on juhendis seetõttu, et see viga esineb praktikas ja menetleja on selle kohta märkuse teinud. Iga tüüpvea põhjus, õiguslik alus ja seotud kontrollpunktid on failis [99_tuupvead/tuupvead.md](99_tuupvead/tuupvead.md).

## Litsents ja vastutus

Juhend on abivahend. See ei asenda õigusakte ega kohaliku omavalitsuse nõudeid. Kontrolli alati õigusaktide kehtivat redaktsiooni Riigi Teatajast ja konkreetse objekti lähtedokumente.
