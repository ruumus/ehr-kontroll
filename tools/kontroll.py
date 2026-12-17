#!/usr/bin/env python3
"""Ülevaatuse auditilogi tööriist.

Kasutus:
  python tools/kontroll.py punktid                 # kõik juhendi kontrollpunktid
  python tools/kontroll.py uus <projekti_kaust> <versioon> <ülevaataja>
                                                   # lisab logisse uue ülevaatusringi tühjad read
  python tools/kontroll.py seis <projekti_kaust>   # iga punkti viimane seis + vead
  python tools/kontroll.py ava <projekti_kaust>    # ainult lahtised punktid (✗, ?, täitmata)

Auditilogi on fail <projekti_kaust>/audit.csv (eraldaja ;). Vanu ridu ei muudeta ega
kustutata: parandus või uus seis = uus rida. Git ajalugu näitab, kes ja millal rea lisas.
"""
import csv
import re
import sys
from datetime import date
from pathlib import Path

JUUR = Path(__file__).resolve().parent.parent
ID_RE = re.compile(r"^\|\s*((?:[A-ZÜÕÄÖ]{2}-\d{2})|(?:PT-[\d.]+)|(?:M\d{2}-\d+(?:\.\d+)*[a-z]?))\s*\|\s*(.*?)\s*\|")
VEERUD = ["kuupaev", "ulevaataja", "projekti_versioon", "punkt", "seis", "toend", "markus", "allikas"]
SEISUD = {"✓", "✗", "–", "?", ""}


def punktid():
    """Tagastab {id: (fail, kirjeldus)} kõigist juhendi tabelitest."""
    tulem = {}
    for fail in sorted(JUUR.glob("0*/**/*.md")) + [JUUR / "00_allikad.md"]:
        if "99_" in str(fail):
            continue
        for rida in fail.read_text(encoding="utf-8").splitlines():
            m = ID_RE.match(rida)
            if m:
                pid, kirjeldus = m.group(1), m.group(2)
                if pid in tulem and tulem[pid][0] != fail:
                    print(f"HOIATUS: punkt {pid} on topelt: {tulem[pid][0]} ja {fail}", file=sys.stderr)
                tulem.setdefault(pid, (fail.relative_to(JUUR), kirjeldus))
    return tulem


def loe_logi(kaust):
    fail = Path(kaust) / "audit.csv"
    if not fail.exists():
        return fail, []
    with fail.open(encoding="utf-8", newline="") as f:
        return fail, list(csv.DictReader(f, delimiter=";"))


def kirjuta_read(fail, read):
    uus = not fail.exists()
    with fail.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=VEERUD, delimiter=";")
        if uus:
            w.writeheader()
        w.writerows(read)


def viimane_seis(logi):
    seis = {}
    for r in logi:
        if r["seis"]:  # tühi rida = ülevaatus alustatud, aga punkt täitmata
            seis[r["punkt"]] = r
        else:
            seis.setdefault(r["punkt"], r)
    return seis


def kask_punktid():
    for pid, (fail, kirj) in sorted(punktid().items()):
        print(f"{pid:8} {fail}  {kirj[:70]}")


def kask_uus(kaust, versioon, ulevaataja):
    Path(kaust).mkdir(parents=True, exist_ok=True)
    fail, _ = loe_logi(kaust)
    tana = date.today().isoformat()
    read = [dict(kuupaev=tana, ulevaataja=ulevaataja, projekti_versioon=versioon, punkt=pid,
                 seis="", toend="", markus="", allikas="ülevaatus")
            for pid in sorted(punktid())]
    kirjuta_read(fail, read)
    print(f"Lisatud {len(read)} rida faili {fail}. Täida veerud seis ja toend.")


def kontrolli(kaust, ainult_lahtised=False):
    fail, logi = loe_logi(kaust)
    if not logi:
        print(f"Logi puudub: {fail}")
        return 1
    koik = punktid()
    seis = viimane_seis(logi)
    vead = []
    for r in logi:
        if r["seis"] not in SEISUD:
            vead.append(f"Tundmatu seis '{r['seis']}' punktil {r['punkt']}")
        if r["seis"] == "✓" and not r["toend"].strip():
            vead.append(f"{r['punkt']} ({r['kuupaev']}): seis ✓ ilma tõendita")
        if r["seis"] == "–" and not r["markus"].strip():
            vead.append(f"{r['punkt']} ({r['kuupaev']}): seis – ilma põhjenduseta")
    katmata = sorted(set(koik) - set(seis))
    lahtised = {p: r for p, r in seis.items() if r["seis"] in ("✗", "?", "")}
    # varem ebaõnnestunud punktid: kas need on hiljem suletud?
    ebaonn = {r["punkt"] for r in logi if r["seis"] == "✗"}
    suletud = sorted(p for p in ebaonn if seis[p]["seis"] in ("✓", "–"))

    if not ainult_lahtised:
        print(f"Logi: {fail}  ridu {len(logi)}, punkte juhendis {len(koik)}, logis {len(seis)}")
        print(f"Varem ebaõnnestunud ja nüüd suletud: {len(suletud)}")
        for p in suletud:
            print(f"  ✓ {p}: {seis[p]['toend']}")
    print(f"\nLahtised punktid ({len(lahtised)}):")
    for p, r in sorted(lahtised.items()):
        print(f"  {r['seis'] or '·'} {p:8} {r['allikas']:12} {r['markus'][:80]}")
    if katmata:
        print(f"\nJuhendi punktid, mida logis pole kordagi ({len(katmata)}): {', '.join(katmata)}")
    if vead:
        print("\nVEAD LOGIS:")
        for v in vead:
            print(f"  {v}")
    return 1 if (lahtised or katmata or vead) else 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    k = argv[1]
    if k == "punktid":
        kask_punktid()
        return 0
    if k == "uus" and len(argv) == 5:
        kask_uus(argv[2], argv[3], argv[4])
        return 0
    if k == "seis" and len(argv) == 3:
        return kontrolli(argv[2])
    if k == "ava" and len(argv) == 3:
        return kontrolli(argv[2], ainult_lahtised=True)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
