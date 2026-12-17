"""Määruste kohalik koopia Riigi Teatajast ja selle jagamine sätete kaupa.

Kohalduvate aktide loetelu on failis maarused/loetelu.csv (repos). Iga akti kehtiv
redaktsioon laaditakse Riigi Teataja avalikust API-st kausta maarused/ (sisu gitti ei
lähe). Kui koopia on vanem kui VANUS_PAEVI päeva, kontrollitakse, kas Riigi Teatajas on
uuem redaktsioon, ja vajadusel laaditakse see alla.

Sätte tunnus: <lühend>-<§>[.<lg>[.<p>]], nt M97-7.1.4 = M97 § 7 lg 1 p 4.
Ülaindeks märgitakse tähega: § 12¹ -> 12a, p 1² -> 1b.

Veerus "ulatus" tähendab L1 akti lisa 1 (PDF-tabel): see laaditakse samuti alla ja iga tabeli
rida on üks säte, tunnus <lühend>-L1.<rühm>.<rida>, nt EhS-L1.2.3. Lisade lugemiseks on vaja
paketti pdfplumber (pip install pdfplumber); ilma selleta lisasid vahele ei jäeta, vaid
tekib viga.
"""
import csv
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime
from pathlib import Path

JUUR = Path(__file__).resolve().parent.parent
KAUST = JUUR / "maarused"
LOETELU = KAUST / "loetelu.csv"
VANUS_PAEVI = 30
API = "https://www.riigiteataja.ee/public-api/api/v1/akt"
NS = "{Juurakt}"
YLA = "abcdefghijklmnopqrstuvwxyz"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def loetelu():
    with LOETELU.open(encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f, delimiter=";") if r["lyhend"] and not r["lyhend"].startswith("#")]


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ehr-kontroll", "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=60) as v:
        return v.read()


def kehtiv_redaktsioon(rt_id):
    d = json.loads(_get(f"{API}/{rt_id}?leiaKehtiv=true"))
    p = d["aktiParameetrid"]
    return {
        "kehtiv_id": str(d["kehtivId"]),
        "pealkiri": p["pealkiri"],
        "kehtivuse_algus": _kuupaev(p.get("kehtivuseAlgus")),
        "staatus": d.get("aktiStaatus") or p.get("staatus"),
    }


def _kuupaev(iso):
    """RT annab kuupäeva UTC-s (nt 2024-12-31T22:00:00Z); teisenda Eesti kuupäevaks."""
    if not iso:
        return ""
    from zoneinfo import ZoneInfo
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(ZoneInfo("Europe/Tallinn")).date().isoformat()


def _meta_fail(lyh):
    return KAUST / f"{lyh}.json"


def _xml_fail(lyh):
    return KAUST / f"{lyh}.xml"


def meta(lyh):
    f = _meta_fail(lyh)
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def vanus(m):
    return (date.today() - date.fromisoformat(m["kontrollitud"])).days


def lae(akt, sund=False, valja=sys.stderr):
    """Tagab, et akti koopia on olemas ja kuni VANUS_PAEVI päeva vana. Tagastab meta."""
    lyh = akt["lyhend"]
    m = meta(lyh)
    if m and not sund and vanus(m) < VANUS_PAEVI and _xml_fail(lyh).exists():
        return m
    try:
        k = kehtiv_redaktsioon(akt["rt_id"])
    except Exception as e:  # võrk puudub vms
        if m:
            print(f"HOIATUS: {lyh}: Riigi Teatajat ei saanud kontrollida ({e}); kasutan "
                  f"{m['kontrollitud']} koopiat ({vanus(m)} päeva vana).", file=valja)
            return m
        raise SystemExit(f"VIGA: {lyh}: koopia puudub ja Riigi Teatajast ei saanud laadida: {e}")
    if k["staatus"] and "KEHTETU" in str(k["staatus"]).upper():
        print(f"HOIATUS: {lyh} ({akt['rt_id']}) on Riigi Teataja järgi kehtetu. Uuenda loetelu.csv.", file=valja)
    tana = date.today().isoformat()
    if not m or m["kehtiv_id"] != k["kehtiv_id"] or not _xml_fail(lyh).exists():
        KAUST.mkdir(exist_ok=True)
        _xml_fail(lyh).write_bytes(_get(f"{API}/{k['kehtiv_id']}/blob-xml"))
        vana = m["kehtiv_id"] if m else None
        m = dict(lyhend=lyh, rt_id=akt["rt_id"], laaditud=tana, **k)
        if vana:
            print(f"{lyh}: uus redaktsioon {vana} -> {k['kehtiv_id']} (kehtib alates {k['kehtivuse_algus']})", file=valja)
        else:
            print(f"{lyh}: laaditud {k['kehtiv_id']} (kehtib alates {k['kehtivuse_algus']})", file=valja)
    m["kontrollitud"] = tana
    _meta_fail(lyh).write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    return m


def _nr(el, silt):
    n = el.find(NS + silt)
    if n is None or n.text is None:
        return None
    s = n.text.strip()
    y = n.get("ylaIndeks")
    return s + (YLA[int(y) - 1] if y else "")


def _kuva(nr):
    m = re.match(r"(\d+)([a-z]?)$", nr)
    if not m or not m.group(2):
        return nr
    return m.group(1) + str(YLA.index(m.group(2)) + 1).translate(SUP)


def _tekst(el):
    """Elemendi enda sisuTekst ilma alamüksuste ja muutmismärgeteta."""
    s = el.find(NS + "sisuTekst")
    if s is None:
        return ""
    osad = []

    def kaigu(e):
        if e.tag in (NS + "muutmismarge",):
            return
        if e.text:
            osad.append(e.text)
        for c in e:
            kaigu(c)
            if c.tail:
                osad.append(c.tail)
    kaigu(s)
    return re.sub(r"\s+", " ", "".join(osad)).strip()


def _lisa_nrid(ulatus):
    return [t.strip()[1:] for t in ulatus.split(",") if t.strip().upper().startswith("L")]


def _ulatuses(nr, ulatus):
    if not ulatus.strip():
        return True
    n = int(re.match(r"\d+", nr).group())
    for osa in ulatus.split(","):
        osa = osa.strip()
        if not osa or osa.upper().startswith("L"):
            continue
        a, _, b = osa.partition("-")
        if int(a) <= n <= int(b or a):
            return True
    return False


TOIMINGUD5 = ["Püstitamine, rajamine või paigaldamine", "Ümberehitamine", "Laiendamine",
              "Üksiku osa asendamine samaväärsega", "Lammutamine"]
TOIMINGUD6 = ["Püstitamine või rajamine", "Ümberehitamine ainult tehnosüsteemi osas",
              "Ümberehitamine või laiendamine kuni 33%", "Laiendamine üle 33%",
              "Üksiku osa asendamine samaväärsega", "Lammutamine"]
VAARTUS = re.compile(r"^(Ehitusluba|Ehitusteatis(?: ja\s+ehitusprojekt)?|Puudub)$")


def lisa_pdf(lyh, nr):
    """Tagab akti lisa PDF-i kohaliku koopia kehtiva redaktsiooni jaoks. Tagastab tee."""
    m = meta(lyh)
    kid = m["kehtiv_id"]
    f = KAUST / f"{lyh}_lisa{nr}_{kid}.pdf"
    if f.exists():
        return f
    juur = ET.parse(_xml_fail(lyh)).getroot()
    viited = juur.findall(f".//{NS}lisaViide")
    try:
        fail = viited[int(nr) - 1].find(f".//{NS}fail").get("failNimi")
    except (IndexError, AttributeError):
        raise SystemExit(f"VIGA: {lyh} lisa {nr} PDF-i ei leitud akti XML-ist")
    url = f"https://www.riigiteataja.ee/aktilisa/{kid[0:4]}/{kid[4:8]}/{kid[8:12]}/{fail}"
    for vana in KAUST.glob(f"{lyh}_lisa{nr}_*.pdf"):
        vana.unlink()
    f.write_bytes(_get(url))
    return f


def lisa_satted(akt, nr):
    """Lisa tabeli read sätetena: [(tunnus, viide, tekst)]."""
    try:
        import pdfplumber
    except ImportError:
        raise SystemExit("VIGA: lisade lugemiseks on vaja paketti pdfplumber (pip install pdfplumber)")
    lyh = akt["lyhend"]
    tulem, rühm, rühma_nr, rea_nr, viimane = [], "", 0, 0, None

    def lopeta():
        nonlocal viimane
        if viimane:
            silt, vaartused = viimane
            tek = "; ".join(f"{t}: {v}" for t, v in zip(vaartused[2], vaartused[1]))
            tunnus = f"{lyh}-L{nr}.{rühma_nr}.{rea_nr}"
            tulem.append((tunnus, f"lisa {nr}, {rühm}", f"{rühm} / {silt}: {tek}"))
        viimane = None

    with pdfplumber.open(lisa_pdf(lyh, nr)) as pdf:
        for leht in pdf.pages:
            for tabel in leht.extract_tables():
                if not tabel or len(tabel[0]) < 5:
                    continue
                for rida in tabel:
                    lahtrid = [re.sub(r"\s+", " ", (c or "")).strip() for c in rida]
                    vaartused = [c for c in lahtrid if VAARTUS.match(c)]
                    silt = next((c for c in lahtrid[:2] if c), "")
                    if silt in ("Tegevus", "Hoone", "Rajatis") or not silt:
                        continue
                    if VAARTUS.match(silt):
                        continue
                    if vaartused:
                        lopeta()
                        rea_nr += 1
                        toimingud = TOIMINGUD6 if len(vaartused) == 6 else TOIMINGUD5
                        viimane = (silt, (None, vaartused, toimingud))
                    elif any(lahtrid[2:]):  # tabeli päiserida (lehe alguses kordub)
                        continue
                    elif silt[0].islower() or silt[0] in "(0123456789":
                        if viimane:  # mitmerealise sildi jätk
                            viimane = (viimane[0] + " " + silt, viimane[1])
                    else:  # rühma pealkiri
                        lopeta()
                        rühm, rühma_nr, rea_nr = silt, rühma_nr + 1, 0
        lopeta()
    return tulem


def _kehtetu(t):
    return bool(re.match(r"^\[?\s*Kehtetu", t))


def satted(akt):
    """Tagastab [(tunnus, viide, tekst)] akti kehtivast koopiast dokumendi järjekorras."""
    lyh = akt["lyhend"]
    juur = ET.parse(_xml_fail(lyh)).getroot()
    tulem = []
    for par in juur.iter(NS + "paragrahv"):
        pnr = _nr(par, "paragrahvNr")
        if pnr is None or not _ulatuses(pnr, akt.get("ulatus", "")):
            continue
        ppk = (par.findtext(NS + "paragrahvPealkiri") or "").strip()
        loiked = par.findall(NS + "loige")
        if not loiked:
            t = _tekst(par)
            if t and not _kehtetu(t):
                tulem.append((f"{lyh}-{pnr}", f"§ {_kuva(pnr)}", f"{ppk}: {t}" if ppk else t))
            continue
        for lg in loiked:
            lnr = _nr(lg, "loigeNr") or "1"
            lt = _tekst(lg)
            punktid = lg.findall(NS + "alampunkt")
            if not punktid:
                if lt and not _kehtetu(lt):
                    tulem.append((f"{lyh}-{pnr}.{lnr}", f"§ {_kuva(pnr)} lg {_kuva(lnr)}", lt))
                continue
            for ap in punktid:
                anr = _nr(ap, "alampunktNr")
                at = _tekst(ap)
                if not at or _kehtetu(at):
                    continue
                tulem.append((f"{lyh}-{pnr}.{lnr}.{anr}", f"§ {_kuva(pnr)} lg {_kuva(lnr)} p {_kuva(anr)}",
                              f"{lt} … {at}" if lt else at))
    # sama tunnusega osad (nt tabel lõike sees) liidetakse üheks sätteks
    yhend = {}
    for tunnus, viide, tekst in tulem:
        if tunnus in yhend:
            yhend[tunnus] = (viide, yhend[tunnus][1] + " " + tekst)
        else:
            yhend[tunnus] = (viide, tekst)
    tulem2 = [(t, v, x) for t, (v, x) in yhend.items()]
    for nr in _lisa_nrid(akt.get("ulatus", "")):
        tulem2 += lisa_satted(akt, nr)
    return tulem2


def koik_satted(sund=False, valja=sys.stderr):
    """Laeb (vajadusel uuendab) kõik loetelu aktid. Tagastab ({tunnus: (akt, viide, tekst)}, {lyh: meta})."""
    s, metad = {}, {}
    for akt in loetelu():
        m = lae(akt, sund=sund, valja=valja)
        metad[akt["lyhend"]] = m
        for tunnus, viide, tekst in satted(akt):
            s[tunnus] = (akt["lyhend"], viide, tekst)
    return s, metad
