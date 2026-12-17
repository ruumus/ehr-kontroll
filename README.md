# EHR-kontroll: ehitusprojekti ülevaatuse juhend

Kontrollnimekirjad, mille järgi üle vaadata üksikelamu (ja sarnase väikeehitise) ehitusprojekt enne selle esitamist ehitisregistrisse (EHR) ehitusloa või -teatise menetlusse.

Juhend liigub **üldisemast täpsemaks**: menetlus → lähtetingimused → koosseis → sisulised lahendused → joonised → numbrid → EHR vorm → lõppkontroll. Kõrgema taseme viga (vale menetlus, täitmata PT punkt) muudab madalama taseme kontrolli mõttetuks, seega mine järjekorras.

Alusta failist [00_kuidas-kasutada.md](00_kuidas-kasutada.md).

```
.
├── 00_kuidas-kasutada.md            põhimõtted, auditilogi, töövoog
├── 00_allikad.md                    viidete nimekiri: määrused (RT lingid), standardid, linn, objekt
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
│   ├── m97-koosseis.md                M97 abimärkmed (sätted tulevad RT-st)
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
│   └── m57-tehnilised-andmed.md        M57 abimärkmed (sätted tulevad RT-st)
├── 08_enne-esitamist/
│   ├── lahtised-punktid.md
│   └── lopukontroll.md
├── maarused/                        kohalduvate määruste loetelu; RT koopiad (sisu gitti ei lähe)
├── evs/                             kontrollija enda standardid (sisu gitti ei lähe)
├── projektid/                       projektide privaatsed ülevaatused (sisu gitti ei lähe)
├── naidis/audit.csv                 auditilogi näidis
└── tools/                           kontroll.py (auditilogi), maarused.py (RT koopiad)
```

## Põhimõte: iga punkt tugineb nõudele

Iga kontrollpunkt viitab veerus **Alus** õigusakti sättele, standardile, kohalikule dokumendile või PT-le (viidete nimekiri: [00_allikad.md](00_allikad.md)). Punkte, mis tulevad ühe projekti vigadest ilma õigusliku aluseta, juhendis ei ole. Kui projektis leitakse viga, mida juhend ei püüdnud, ei lisata selle vea kohta eraldi punkti, vaid kontrollitakse läbi määrus, millest nõue tuleb, ja lisatakse puuduvad sätted punkthaaval.

**Määruste iga säte on kontrollpunkt.** Tööriist laadib kohalduvate määruste kehtiva teksti Riigi Teatajast ja lisab auditisse rea iga sätte kohta, nii et ükski säte ei jää kontrollimata. Kohalik koopia uuendatakse, kui see on üle 30 päeva vana. Kui säte muutub, avatakse see punkt auditis uuesti.

Standardeid repos ei ole. Kontrollija peab ise omama standardeid, mille vastu ta kontrollib (kaust [`evs/`](evs/README.md)).

Repos ei hoita konkreetsete projektide andmeid. Ülevaatuse logi hoitakse projekti kaustas (nt [`projektid/`](projektid/README.md), mille sisu gitti ei lähe).

## Litsents ja vastutus

Juhend on abivahend. See ei asenda õigusakte ega kohaliku omavalitsuse nõudeid. Kontrolli alati õigusaktide kehtivat redaktsiooni Riigi Teatajast ja konkreetse objekti lähtedokumente.
