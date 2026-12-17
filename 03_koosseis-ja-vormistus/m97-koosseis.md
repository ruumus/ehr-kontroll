# 03.1 Määrus nr 97 „Nõuded ehitusprojektile“: abimärkmed

**M97 iga säte on auditis eraldi punkt**, aga sätete teksti siin ei hoita. Tööriist laadib kehtiva redaktsiooni Riigi Teatajast (`python tools/kontroll.py maarused`) ja `uus` lisab auditilogisse rea iga sätte kohta (tunnus `M97-<§>.<lg>[.<p>]`, nt `M97-7.1.4`). Sätte tekst ja redaktsioon, mille vastu kontrolliti, on projekti failis `satted.csv`.

M97 § 13 lg 2 järgi hinnatakse ehitusloa projekti eelprojekti nõuete (§ 8) ja 3. peatüki (§ 13–24) järgi. Kui säte ei kohaldu, märgi seis `–` koos põhjendusega.

Allpool on ainult **abimärkmed**: kust projektis sätte täitmist otsida ja millele tähelepanu pöörata. Märkmeta säte kontrollitakse otse sätte teksti järgi. Kui märge ja kehtiv säte lähevad lahku, kehtib säte.

## 1. peatükk. Üldnõuded

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 2 lg 1 | Sama asi (arv, materjal, kõrgus, nimetus) on kõigis dokumentides ühtemoodi; vt 06.3 · Kõik dokumendid |
| § 2 lg 3 | Seletuskirjas nimetatud · Seletuskiri |
| § 3 lg 3 | Vt 07.2 (M57) · Seletuskiri, EHR |
| § 4 lg 4 | Normide loetelu olemas ja kehtiv (vt AL-03) · Seletuskiri |
| § 4 lg 5 | Seletuskiri |
| § 6 lg 2 | Seletuskiri, joonised |

## Vormistus (§ 7)

### Tiitelleht (§ 7 lg 1)

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 7 lg 1 p 3 | Muidu `–` |

### Iga leht, sh joonis (§ 7 lg 2)

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 7 lg 2 p 1 | Igal joonisel ja seletuskirja igal lehel |
| § 7 lg 2 p 8 | Kui projekt vajab ehitusluba, on vastutav isik vastutav pädev isik (§ 7 lg 10). Templiväljad (nt „Kontrollis“) on täidetud selle isikuga, kes seletuskirja järgi vastutab |
| § 7 lg 3 | Seletuskiri, tabelid |
| § 7 lg 6 | Loetelu tähised ja nimetused = joonise templid; lisad loetletud |
| § 7 lg 9 | Digiallkiri (failis või konteineris) |
| § 7 lg 10 | Kutsetunnistus või muu pädevus kirjas. Omanik-projekteerija korral on selgelt kirjas, kes vastutava pädeva isikuna kontrollis |
| § 7 lg 11 | Failivormingud, failinimed, lisad eraldi failidena |

## 2. peatükk. Eelprojekt (§ 8)

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 8 lg 4 | Iga PT, ÜP ja õigusakti numbrilise nõude (kõrgus, sokkel, kaugus, %, pind) täitmine on projekti põhjal kontrollitav: vastav arv on joonisel või seletuskirjas olemas. Vt 02 · Kõik |
| § 8 lg 5 | Vt 04.6 · Seletuskiri |
| § 8 lg 6 | Seletuskiri, plaanid |
| § 8 lg 7 | Seletuskiri |
| § 8 lg 8 | Vt 04.2 kasutusohutus · Plaanid, lõiked, seletuskiri |
| § 8 lg 9 | Mitte ainult seletuskirjas · Asendiplaan |
| § 8 lg 9 | Plaanid, vaated, lõiked |
| § 8 lg 9 | Vt § 22 · Joonised |
| § 8 lg 9 | Seletuskiri |
| § 8 lg 10 | Kui ei kohaldu, põhjendus · Seletuskiri |
| § 11 lg 1 | Kõrgussüsteem ja koordinaadisüsteem kirjas; planeeritud kõrgused olemas · Asendiplaan |
| § 11 lg 2 | Trassid ei ristu haljastuse, vundamendi, imbsüsteemiga · Asendiplaan, plaanid |

## 3. peatükk. Ehitusloa taotlemisel esitatav projekt (§ 13–24)

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 13 lg 3 | Vt 07.2 · Seletuskiri |
| § 13 lg 5 | EHR |
| § 14 lg 2 | Iga puuduva osa kohta põhjendus · Seletuskiri |
| § 14 lg 3 | Säilitatavate konstruktsioonide seisukord · Seletuskiri, lisad |

### § 15 Asendiplaan

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 15 lg 1 | Hoone kontuur, kaugused piiridest ja naaberhoonetest, seos PT ehitusala ja ehitusjoonega (vt 02.1) |
| § 15 lg 1 | Juurdepääs, parkimine, liikumissuunad |
| § 15 lg 1 | Katendid leppemärkidega; haljastus (säilitatav, raiutav, uus) |
| § 15 lg 1 | Planeeritud kõrgused ja kalded, vee äravool |
| § 15 lg 1 | Olemasolevad, projekteeritavad, likvideeritavad eristatud |
| § 15 lg 2 | ±0,00 absoluutkõrgus; planeeritud kõrgused |

### § 16 Arhitektuur

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 16 lg 1 p 4 | Iga tarind (vundament, sein, vahelagi, katus, katusekate), sh säilitatavad osad |
| § 16 lg 1 p 5 | Materjal ja toon |
| § 16 lg 1 p 6 | U-arvud ja R′w |
| § 16 lg 1 p 7 | Või põhjendus, miks ei kohaldu |
| § 16 lg 2 | Iga lahendus, mida PT või muu nõue piirab (kõrgus, sokkel, katusekalle, materjal), on joonisel kontrollitav |

### § 17 Konstruktsioonid

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 17 lg 1 p 1 | Eurokoodeksid |
| § 17 lg 1 p 2 | Arvuliselt |
| § 17 lg 1 p 4 | Sh pinnase andmed, millele lahendus tugineb |

### § 18 Küte, ventilatsioon, jahutus, soojusvarustus

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 18 lg 1 p 5 | **Kõik** soojust tootvad seadmed (vt M57 § 12 lg 1) |

### § 20 Veevarustus ja kanalisatsioon

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 20 lg 1 p 8 | Kuhu vesi lõpuks läheb; immutamise korral pinnase sobivus |

### § 21 Elektripaigaldis

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 21 lg 1 p 4 | Sh tootmisliitumine |

### § 22 Tuleohutus

Esitatakse **seletuskirjas ja joonistel** (§ 22 lg 3). Võib viidata teistele osadele (§ 22 lg 2).

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 22 lg 1 p 3 | Arvuliselt |
| § 22 lg 1 p 8 | Graafiliselt |
| § 22 lg 1 p 13 | Korsten, kamin, köögi väljatõmme |
| § 22 lg 1 p 14 | Suitsuandurid, vingugaasiandur |

### § 23 Energiatõhusus

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 23 lg 1 | Esitatud (lisana või seletuskirjas) |
| § 23 lg 2 | Märgis olemas (vt ka PT) |

### § 24 Ehitusteatisega koos esitatav projekt

| Säte | Kust otsida, millele tähelepanu pöörata |
|---|---|
| § 24 | Vt 01.1 |
