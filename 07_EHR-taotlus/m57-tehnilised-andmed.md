# 07.2 Määrus nr 57 „Ehitise tehniliste andmete loetelu ja arvestamise alused“ sätete kaupa

**Alus:** MKM 05.06.2015 määrus nr 57, terviktekst RT I, 21.07.2026, 7 (kehtib alates 24.07.2026). Enne kasutamist kontrolli Riigi Teatajast, kas redaktsioon on muutunud (AL-01).

**Eesmärk:** iga tehniline andmeväli on seletuskirjas ja EHR taotlusel määratud M57 mõistete ja arvestusreeglite järgi ning kõik andmed on omavahel kooskõlas (M97 § 2 lg 1, § 13 lg 3).

**Eeldus:** kontrollijal on EHR taotluse eelvaade (PDF või ekraanipildid vaadetest „Ehitis“, „Hooneosad“, „Tehnilised andmed“). Ilma selleta on selle faili EHR-veerg kontrollimata ja seis on `✗` (mitte `?`).

**Tunnus:** `M57-<paragrahv>.<lõige>[.<punkt>]`.

## Andmete olemasolu (§ 2)

| # | Säte | Kontrolli | Seletuskiri | EHR |
|---|---|---|---|---|
| M57-2.2 | Kõik asjakohased tehnilised andmed on määratud (ehitisealune pind … mitteeluruumi andmed) | Iga § 2 lg 2 punkt on seletuskirja tabelis ja EHR-is, või on põhjendus, miks ei ole otstarbekas | ✓/✗ | ✓/✗ |
| M57-3 | Eluruumi andmed: tubade arv, eluruumi pind, köetav pind, pesemisvõimalus, soojusallikas, energiakandja, tualett, köökide ja avatud köökide arv, rõdude pind | | | |

## Konstruktsioonid ja materjalid (§ 5–6)

**Reegel:** märgi iga konstruktsiooniliigi juurde **kõik** materjalid, mis selles hoones esinevad, sh säilitatavad olemasolevad osad ja väiksemad osamahud (lamekatus, varikatus, juurdeehitis).

| # | Säte | Kontrolli |
|---|---|---|
| M57-5 | Vundamendi liik: madal-, vai- või muu vundament | |
| M57-6.1 | Kande- ja jäigastavate konstruktsioonide materjalid | Kõik esinevad |
| M57-6.2 | Katuste ja katuslagede kandva osa materjalid | Kõik katuseosad |
| M57-6.3 | Vahelagede kandva osa materjalid | Sh pööningulagi, keldrilagi, säilitatav olemasolev vahelagi |
| M57-6.4 | Välisseina liik | |
| M57-6.5 | Katusekatte materjalid | Iga katuseosa oma kattega (nt katusekivi + rullmaterjal lamekatusel + PVC varikatusel) |
| M57-6.6 | Välisviimistluse materjalid | Kõik fassaadimaterjalid |

Abitabel:

| Konstruktsioon | Seletuskirja peatükk | Lõige/vaade | M57 liik(id) | EHR-is märgitud |
|---|---|---|---|---|
| Vundament | | | | |
| Kandeseinad | | | | |
| Vahelaed | | | | |
| Katuse kandev osa | | | | |
| Katusekate | | | | |
| Välisviimistlus | | | | |

## Tehnosüsteemid (§ 7–16)

**Reegel:** tehnilised andmed iseloomustavad ehitist ja paigaldatud seadmeid, mitte kasutaja kavatsust. Kui seade suudab soojust toota, on see soojusallikas, isegi kui seletuskiri nimetab seda jahutusseadmeks.

| # | Säte | Kontrolli |
|---|---|---|
| M57-7 | Veevarustuse liik | |
| M57-9 | Elektrisüsteemi liik | Sh päikeseenergia, kui on PV |
| M57-10 | Kanalisatsiooni liik | |
| M57-12.1 | **Iga soojusallikas** on märgitud: katel, kaugküte, soojuspump, soojaveeboiler, päikesekollektor, **ahi, kamin või pliit**, koostootmine, **elektriotseküte**, heitvee soojustagasti, muu | Käi läbi seletuskirja küte, ventilatsioon, jahutus, tuleohutus (kamin, korsten) ja energiaarvutus. Ventilatsiooniseadme elektriline järelküte = elektriotseküte; elektriline põrandaküte = elektriotseküte |
| M57-12.2 | Soojusallikas on märgitud **eraldi küttesüsteemi ja tarbevee** soojendamise kohta | |
| M57-12a | Soojuspumba liik: maasoojus, õhk-õhk, õhk-vesi, väljatõmbeõhk, muu | Õhk-õhk soojuspump on soojusallikas, kui sellel on küttevõimekus (tootja andmed). Kui ei ole, peab seletuskiri seda ütlema |
| M57-13a | Energiakandja liik | |
| M57-14 | Ventilatsiooni liik | |
| M57-15a | Jahutusallika liik | |
| M57-16 | Tualeti liik | |

Abitabel:

| Seade | Kus kirjas | Toodab soojust? | M57 § 12 liik | Küte / tarbevesi | EHR-is märgitud |
|---|---|---|---|---|---|
| | | | | | |

## Ruumid, korrused, pinnad (§ 17–29)

| # | Säte | Kontrolli |
|---|---|---|
| M57-17.5 | Tubade arv vastab mõistele „tuba“ | |
| M57-17.6 | Köök ja avatud köök eristatud | |
| M57-18 | Maapealsete ja maa-aluste korruste arv (§ 18 lg 7 maa-aluse korruse tingimus) | |
| M57-19.5 | Ehitisealuse pinna sisse on loetud rõdud ja varikatused | |
| M57-19.6 | Välja on jäetud terrass, trepp, kuni 1 m räästas, vihmaveesüsteem, tehnoseadmed jm | |
| M57-22 | Suletud netopind = brutopind miinus tarindite alune pind; alla 1,6 m kõrgused osad välja | |
| M57-23 | Ruumi pind mõõdetud tarindite sisepindadest | |
| M57-24.1 | Eluruumi pind = eluruumi kõigi ruumide pind (toad, köök, vannituba, esik jne) | |
| M57-24.3 | Eluruumi pinda **ei loeta keldrit, garaaži ega tehnopinda** | |
| M57-26 | Tehnopind = hoone tehniliseks teenindamiseks ette nähtud ruumid (katla-, vent-, kilbi-, veemõõdusõlme ruum jms) | Ruum on tehnopind ainult siis, kui see on ette nähtud hoone teenindamiseks. Kui ruum on otstarbelt midagi muud (nt garaaž), on see üldkasutatav pind |
| M57-27.3 | Ühepereelamus on üldkasutatav pind ka **kelder, garaaž, parkimiskoht** väljaspool eluruumi | |
| M57-27.4 | Tehnopind ei ole üldkasutatav pind | |
| M57-28 | Köetav pind = sisekliima tagamisega ruumide pind | Kütmata kelder ei ole köetav pind |
| M57-29 | Rõdu ja lodža pind | |

Kontrollvõrrand: **eluruumi pind + üldkasutatav pind + tehnopind (+ mitteeluruumi pind) = suletud netopind**.

## Mõõtmed (§ 30–36)

| # | Säte | Kontrolli |
|---|---|---|
| M57-30.1 | Kõrgus = ümbritsevast maapinnast kõrgeima tarindi kõrgeima punktini | |
| M57-30.2 | Absoluutne kõrgus riiklikus kõrgussüsteemis | ±0,00 + kõrgus kõrgeima tarindini |
| M57-30.3 | Kaldega maapinnal mõõdetakse min ja max maapinna aritmeetilisest keskmisest | |
| M57-30.4 | Korstent, antenni ja tehnoseadmeid kõrguse hulka ei arvestata | |
| M57-31 | Sügavus = maapinnast kõige alumise maa-aluse korruse viimistletud põrandani | |
| M57-32 | Pikkus ja laius ümbritseva täisnurkse nelinurga järgi | |
| M57-34 | Maht = maapealne + maa-alune; arvutuse eeldused kirjas | |
| M57-35 | Pinna mõõtmise erireeglid (avad, trepid, korstnad, püsimööbel) | |
| M57-36.1 | Maht kuupmeetrites täisarvuna | |
| M57-36.2 | Pinnad ruutmeetrites ühe komakohaga | Kuna iga ruumi pind esitatakse ühe komakohaga, peab summa võrduma **esitatud** väärtuste summaga (M97 § 2 lg 1). Kontrolli igas tabelis käsitsi |
| M57-36.3 | Pikkused ja kõrgused meetrites ühe komakohaga | |
