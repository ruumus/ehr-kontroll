# 05.1 Asendiplaan (AS-4-01)

Asendiplaani vaatavad läbi kolm teenistust: arhitektuur, geodeesia ja linnainsener. Suur osa menetluse märkustest puudutab asendiplaani.

## Kohustuslik sisu

| # | Element | Alus | Tüüpviga |
|---|---|---|---|
| AS-01 | **Ehitusala** PT lisast | PT p 3.1 | `[TV-01]` |
| AS-02 | **Ehitusjoon** (tänavapoolne) | PT / ÜP | `[TV-01]` |
| AS-03 | **±0,00 = xx,xx** (EH2000) | | Ainult 1. korruse plaanil `[TV-01]` |
| AS-04 | **Kaugus tänavapoolsest piirist**, mõõtjoon üheselt piirist hooneni, kirjas „kaugus tänavapiirist" | | Mõõdud olid, aga polnud seotud tänavapiiriga `[TV-01]` |
| AS-05 | Kaugused teistest piiridest ja naaberhoonetest | | |
| AS-06 | Tabel: ehitisealused pinnad, **täisehitus %**, **haljastus %**, **kõrghaljastus %** | PT p 3.2, 3.14 | Haljastus % puudus `[TV-01]` |
| AS-07 | Planeeritud kõrgusmärgid (nurgad, sissepääsud, sillutised) ja kalded | PT p 3.12, M97 § 11 | `[TV-15]` |
| AS-08 | Katendid leppemärkidega | PT p 3.12 | |
| AS-09 | Tehnovõrgud: **olemasolevad / projekteeritavad / lammutatavad**, igal oma leppemärk | M97 § 2 lg 1 | Ainult madalpingekaabel `[TV-14]` |
| AS-10 | Imbväljak ja sademeveetorud | PT p 3.12 | `[TV-16]` |
| AS-11 | Piirded ja väravad | PT p 3.13 | |
| AS-12 | Parkimiskohad, juurdepääs, liikumissuunad | PT p 3.15 | |
| AS-13 | Säilitatav / raiutav haljastus | PT p 3.14 | |
| AS-14 | Jäätmekonteinerid | PT p 3.16 | |
| AS-15 | Soojuspumpade välisosad | | |
| AS-16 | Tuletõrje veevõtukoht (või eraldi situatsiooniskeem) | M97 § 22 lg 1 p 8 | `[TV-21]` |
| AS-17 | Geoaluse viide: ettevõtja, töö nr, kuupäev, koordinaat- ja kõrgussüsteem | PT p 5.3 | |
| AS-18 | Põhjasuund, mõõtkava, naaberkinnistute aadressid ja tunnused | | |
| AS-19 | Leppemärkide tabel kõigi kasutatud tähistega | | |
| AS-20 | Servituudid ja kitsendused | TLV-kord 5.2.18 | |

## Geoaluse leppemärgid

| # | Kontrolli | Alus | Tüüpviga |
|---|---|---|---|
| AS-21 | Asendiplaan on tehtud **originaal-geoalusel** (mitte „exploded" DWG) | M34 lisa 2 | `[TV-13]` |
| AS-22 | Joonetüübid on eristatavad: madalpinge maakaabel, õhuliin, side valguskaabel, vesi, kanal, võrkaed, hekk jm | M34 lisa 2 | Kõik jooned ühetaolised `[TV-13]` |
| AS-23 | Tehnovõrkude ja situatsiooni sümbolid (kaevud, postid, hüdrandid, puud) on alles | M34 lisa 2 | `[TV-13]` |
| AS-24 | Ressursifailid (joonetüübid, plokid) laaditud: egu.ee/mkm-maarus | | |
| AS-25 | **Kontrollsamm:** pane prinditud asendiplaan ja geoaluse PDF kõrvuti ning võrdle 5 juhuslikku leppemärki | | |
| AS-26 | Geodeetilised märgid ja nende kaitsevöönd näidatud (kui krundil või lähedal) | TLV-kord 5.5.3 | |

## Töövoog Revitiga

Revit ei toeta AutoCADi kohandatud joonetüüpe. Vali üks järgmistest:

1. **Soovitatav:** asendiplaan koostatakse AutoCADis originaalgeoalusele; Revitist eksporditakse ainult hoone kontuur ja projekteeritud elemendid.
2. Revitis lingi DWG ilma lõhkumata (Link CAD) ja kontrolli tulemust AS-25 järgi.
