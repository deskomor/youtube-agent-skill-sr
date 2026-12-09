#!/usr/bin/env python3
"""title.py — proveri spoj YouTube naslova i sličice pre objave.

    python3 title.py --title "..." --thumb "AI JE URADIO"
    python3 title.py titles.txt            # jedan naslov po redu, rangirano
    python3 title.py --title "..." --json

Naslov i sličica zajedno čine celinu. Naslov koji ponavlja tekst sa sličice troši polovinu prostora
za privlačenje klika. To je najčešća greška koju ovaj alat proverava.

Dužina: YouTube skraćuje naslov oko 60 znakova u desktop pretrazi i oko 40 znakova na početnom
prikazu mobilne aplikacije. Alat prijavljuje obe granice jer predstavljaju različite greške —
desktop skraćivanje gubi kraj, a mobilno može da izgubi temu.
"""
import json, re, sys, os

DESKTOP, MOBILE, HARD = 60, 40, 100
# Engleski izrazi ostaju podržani; srpski ekvivalenti imaju iste težine.
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why"}
VAGUE_SR = {"neverovatno","neverovatan","neverovatna","ludo","ogromno","ogroman","ogromna",
            "ultimativno","ultimativan","ultimativna","najbolje","najbolji","najbolja","moćno","moćan",
            "moćna","tajna","revolucionarno","epsko","savršeno","potpuno","sve"}
STOP_SR = {"i","ili","je","su","sa","za","na","u","od","do","tvoj","tvoja","tvoje","ti","moj",
           "moja","moje","ovaj","ova","ovo","taj","ta","to","kako","šta","zašto"}
SERBIAN_MARKERS = {"zašto","šta","nije","ovaj","ova","moj","moja","tvoj","tvoja","pretplatnika",
                   "meseci","snimak","sličica","neverovatna","neverovatno","ultimativna","ultimativno"}

def words(t): return re.findall(r"[a-zčćžšđ0-9']+", t.lower())

def is_serbian(t):
    w = set(words(t))
    return bool(re.search(r"[čćžšđ]", t.lower()) or w & (SERBIAN_MARKERS | VAGUE_SR)
                or re.search(r"\b(kako da|da li)\b", t, re.I))

def check(title, thumb=None):
    t = title.strip()
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("length", f"{n} znakova — YouTube ograničava naslov na {HARD}"))
    elif n > DESKTOP: issues.append(("length", f"{n} znakova — desktop pretraga skraćuje oko {DESKTOP}"))
    else: good.append(f"{n} znakova, unutar desktop granice od {DESKTOP}")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("mobile", f'mobilni prikaz pokazuje oko „{head}...“ — proveri da li tema ostaje vidljiva'))
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2: issues.append(("shouting", f"{len(caps)} reči velikim slovima — dve su granica posle koje naslov deluje kao spam"))
    elif caps: good.append(f"{len(caps)} reč velikim slovima za naglasak")
    vague_words = VAGUE | VAGUE_SR if is_serbian(t) else VAGUE
    v = [w for w in words(t) if w in vague_words]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} — zameni brojem, imenom ili datumom"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"sadrži konkretan broj ({', '.join(nums[:3])})")
    else: issues.append(("no-number", "nema broja, datuma ili imena — najpouzdanija pojedinačna ispravka"))
    if t.endswith("?"): good.append("otvoreno pitanje u naslovu")
    stop_words = STOP | STOP_SR if is_serbian(t) else STOP
    front = [w for w in words(t)[:3] if w not in stop_words]
    if not front: issues.append(("front-load", "prve tri reči su samo poštapalice — pomeri temu napred"))
    if thumb:
        stop_words = STOP | STOP_SR if is_serbian(t + " " + thumb) else STOP
        tw, hw = set(words(t)) - stop_words, set(words(thumb)) - stop_words
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"sličica ponavlja naslov u rečima {', '.join(sorted(shared))} — "
                                        "sličica treba da kaže ono što naslov ne kaže"))
        else:
            good.append("sličica i naslov koriste različite reči")
        if len(words(thumb)) > 4:
            issues.append(("thumb-length", f"{len(words(thumb))} reči na sličici — tri su granica pri veličini u prikazu"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}

ISSUE_LABELS = {"length": "dužina", "mobile": "mobilni prikaz", "shouting": "velika slova",
                "vague": "neodređeno", "no-number": "bez broja", "front-load": "početak",
                "duplicate": "ponavljanje", "thumb-length": "dužina sličice"}

def show(r):
    print(f'\n  „{r["title"]}“')
    print(f"  {r['chars']} znakova   ocena {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {ISSUE_LABELS.get(k, k):<16} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb) for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
