#!/usr/bin/env python3
"""Ülevaatuse auditilogi tööriist.

Kasutus:
  python tools/kontroll.py maarused [--uuenda]     # määruste kohalik koopia: seis, vajadusel uuendus
  python tools/kontroll.py punktid                 # kõik kontrollpunktid (juhend + määruste sätted)
  python tools/kontroll.py uus <projekti_kaust> <versioon> <ülevaataja>
                                                   # lisab logisse uue ülevaatusringi tühjad read
  python tools/kontroll.py muutunud <projekti_kaust> <versioon> <ülevaataja>
                                                   # lisab read ainult muutunud ja uutele sätetele
  python tools/kontroll.py seis <projekti_kaust>   # iga punkti viimane seis + vead
  python tools/kontroll.py ava <projekti_kaust>    # ainult lahtised punktid (✗, ?, täitmata)

Auditilogi on fail <projekti_kaust>/audit.csv (eraldaja ;). Vanu ridu ei muudeta ega
kustutata: parandus või uus seis = uus rida.

Määruste sätted tulevad Riigi Teatajast (tools/maarused.py, loetelu maarused/loetelu.csv).
Iga ülevaatusringi kohta kirjutatakse faili <projekti_kaust>/satted.csv sätete tekst ja
redaktsioon, mille vastu kontrolliti. Kui säte on hiljem muutunud, on see punkt jälle lahtine.
"""
import csv
import re
import sys
from datetime import date
from pathlib import Path

import maarused as MA

JUUR = Path(__file__).resolve().parent.parent
ID_RE = re.compile(r"^\|\s*((?:[A-ZÜÕÄÖ]{2}-\d{2})|(?:PT-[\d.]+))\s*\|\s*(.*?)\s*\|")
SATTE_VEERUD = ["kuupaev", "punkt", "akt", "redaktsioon", "viide", "tekst"]
VEERUD = ["kuupaev", "ulevaataja", "projekti_versioon", "punkt", "seis", "toend", "markus", "allikas"]
SEISUD = {"✓", "✗", "–", "?", ""}


def punktid():
    """Tagastab {id: (allikas, kirjeldus)}: juhendi tabelid + kohalduvate määruste sätted."""
    tulem = juhendi_punktid()
    s, metad = MA.koik_satted()
    for tunnus, (lyh, viide, tekst) in s.items():
        tulem[tunnus] = (f"{lyh} {viide} (RT {metad[lyh]['kehtiv_id']})", tekst)
    return tulem


def jarjestus(p):
    """Loomulik järjestus: M97-7.2 enne M97-10.1."""
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]


def juhendi_punktid():
    """Tagastab {id: (fail, kirjeldus)} kõigist juhendi tabelitest."""
    tulem = {}
    for fail in sorted(JUUR.glob("0*/**/*.md")) + [JUUR / "00_allikad.md"]:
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


def loe_satted(kaust):
    """Viimati kontrollitud sätte tekst ja redaktsioon: {punkt: rida}."""
    fail = Path(kaust) / "satted.csv"
    tulem = {}
    if fail.exists():
        with fail.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter=";"):
                tulem[r["punkt"]] = r
    return tulem


def kirjuta_satted(kaust, punktid_):
    fail = Path(kaust) / "satted.csv"
    s, metad = MA.koik_satted()
    uus = not fail.exists()
    tana = date.today().isoformat()
    with fail.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=SATTE_VEERUD, delimiter=";")
        if uus:
            w.writeheader()
        for p in punktid_:
            if p in s:
                lyh, viide, tekst = s[p]
                w.writerow(dict(kuupaev=tana, punkt=p, akt=lyh, redaktsioon=metad[lyh]["kehtiv_id"],
                                viide=viide, tekst=tekst))


def muutunud_satted(kaust):
    """Sätted, mille tekst erineb viimati kontrollitust, ja uued sätted."""
    s, _ = MA.koik_satted()
    vana = loe_satted(kaust)
    if not vana:
        return {}
    tulem = {}
    for p, (lyh, viide, tekst) in s.items():
        if p not in vana:
            tulem[p] = "uus säte" if any(v["akt"] == lyh for v in vana.values()) else "uus akt loetelus"
        elif vana[p]["tekst"] != tekst:
            tulem[p] = f"säte muutunud (RT {vana[p]['redaktsioon']} -> uuem)"
    return tulem


def viimane_seis(logi):
    seis = {}
    for r in logi:
        if r["seis"]:  # tühi rida = ülevaatus alustatud, aga punkt täitmata
            seis[r["punkt"]] = r
        else:
            seis.setdefault(r["punkt"], r)
    return seis


def kask_punktid():
    for pid, (fail, kirj) in sorted(punktid().items(), key=lambda kv: jarjestus(kv[0])):
        print(f"{pid:12} {fail}  {kirj[:70]}")


def kask_maarused(uuenda=False):
    print(f"{'Akt':6} {'Redaktsioon':13} {'Kehtib alates':13} {'Kontrollitud':12} {'Sätteid':>7}  Pealkiri")
    for akt in MA.loetelu():
        m = MA.lae(akt, sund=uuenda)
        n = len(MA.satted(akt))
        print(f"{akt['lyhend']:6} {m['kehtiv_id']:13} {m['kehtivuse_algus']:13} {m['kontrollitud']:12} {n:7}  {m['pealkiri'][:60]}")
    print(f"\nKoopia uuendatakse automaatselt, kui see on vanem kui {MA.VANUS_PAEVI} päeva.")


def kask_muutunud(kaust, versioon, ulevaataja):
    m = muutunud_satted(kaust)
    if not m:
        print("Muutunud ega uusi sätteid pole (või logis pole veel sätteid: kasuta käsku uus).")
        return
    fail, _ = loe_logi(kaust)
    tana = date.today().isoformat()
    read = [dict(kuupaev=tana, ulevaataja=ulevaataja, projekti_versioon=versioon, punkt=p,
                 seis="", toend="", markus=pohjus, allikas="määruse muudatus")
            for p, pohjus in sorted(m.items())]
    kirjuta_read(fail, read)
    kirjuta_satted(kaust, sorted(m))
    print(f"Lisatud {len(read)} rida (muutunud või uued sätted) faili {fail}.")


def kask_uus(kaust, versioon, ulevaataja):
    Path(kaust).mkdir(parents=True, exist_ok=True)
    fail, _ = loe_logi(kaust)
    tana = date.today().isoformat()
    read = [dict(kuupaev=tana, ulevaataja=ulevaataja, projekti_versioon=versioon, punkt=pid,
                 seis="", toend="", markus="", allikas="ülevaatus")
            for pid in sorted(punktid(), key=jarjestus)]
    kirjuta_read(fail, read)
    kirjuta_satted(kaust, [r["punkt"] for r in read])
    print(f"Lisatud {len(read)} rida faili {fail}. Täida veerud seis ja toend.")
    print(f"Sätete tekstid ja redaktsioonid: {Path(kaust) / 'satted.csv'}")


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
    katmata = sorted(set(koik) - set(seis), key=jarjestus)
    lahtised = {p: r for p, r in seis.items() if r["seis"] in ("✗", "?", "")}
    muutunud = muutunud_satted(kaust)
    for p, pohjus in muutunud.items():  # kontrollitud vanema sõnastuse vastu: uuesti lahti
        if p in katmata:
            katmata.remove(p)
        lahtised[p] = dict(seis="↻", allikas="määrus", markus=pohjus)
    # varem ebaõnnestunud punktid: kas need on hiljem suletud?
    ebaonn = {r["punkt"] for r in logi if r["seis"] == "✗"}
    suletud = sorted(p for p in ebaonn if seis[p]["seis"] in ("✓", "–"))

    if not ainult_lahtised:
        print(f"Logi: {fail}  ridu {len(logi)}, punkte kokku {len(koik)}, logis {len(seis)}")
        print(f"Varem ebaõnnestunud ja nüüd suletud: {len(suletud)}")
        for p in suletud:
            print(f"  ✓ {p}: {seis[p]['toend']}")
    print(f"\nLahtised punktid ({len(lahtised)}):")
    for p, r in sorted(lahtised.items(), key=lambda kv: jarjestus(kv[0])):
        print(f"  {r['seis'] or '·'} {p:12} {r['allikas']:12} {r['markus'][:80]}")
    if muutunud:
        print(f"\n↻ = säte on pärast kontrolli muutunud. Lisa read käsuga: kontroll.py muutunud {kaust} <versioon> <nimi>")
    if katmata:
        print(f"\nPunktid, mida logis pole kordagi ({len(katmata)}):")
        grupid = {}
        for p in katmata:
            grupid.setdefault(p.split("-")[0] if p.split("-")[0] in {a['lyhend'] for a in MA.loetelu()} else "juhend", []).append(p)
        for g, pp in sorted(grupid.items()):
            naide = ", ".join(pp[:12]) + (" …" if len(pp) > 12 else "")
            print(f"  {g:7} {len(pp):5}  {naide}")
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
    if k == "maarused":
        kask_maarused(uuenda="--uuenda" in argv)
        return 0
    if k == "muutunud" and len(argv) == 5:
        kask_muutunud(argv[2], argv[3], argv[4])
        return 0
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
