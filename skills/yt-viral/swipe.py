#!/usr/bin/env python3
"""swipe.py - rangiraj prikupljene videe prema tome koliko je svaki nadmašio SVOJ kanal, pa imenuj formulu.

    python3 swipe.py collected.json
    python3 swipe.py collected.json --min 2.0 --json

Ulaz je spisak koji si prikupio - jedan objekat po videu:

    [{"channel":"Neki kanal","title":"...","views":412000,"url":"...","duration":613}, ...]

Sirov broj pregleda rangira veličinu kanala, ne ideje. Video sa 400 hiljada pregleda na kanalu sa
dva miliona pratilaca je običan utorak; video sa 400 hiljada pregleda na kanalu čija je medijana
30 hiljada vredi proučiti. Zato se svaki video ocenjuje kao UMNOŽAK MEDIJANE SOPSTVENOG KANALA.
Za smislen rezultat potrebna su najmanje četiri videa po kanalu - alat to kaže umesto da neprimetno
rangira na osnovu šuma.

Formula dolazi iz skills/yt-script/hooks.json i uparuje se sa NASLOVOM. To je procena reči na
ekranu, a ne tvrdnja o tome zašto je video uspeo.
"""
import json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "..", "yt-script", "hooks.json")))["hooks"]
FORMULA_BY_NAME = {f["name"]: f for f in FORMULAS}

def display_formula(name):
    if name == "Unclassified":
        return "Neklasifikovano"
    return FORMULA_BY_NAME.get(name, {}).get("name_sr", name)

def classify(title):
    scored = []
    for f in FORMULAS:
        # Zajednički obrasci obuhvataju i univerzalne signale poput brojeva i upitnika.
        n = sum(1 for p in f["match"] if re.search(p, title, re.I))
        n += sum(1 for p in f.get("match_sr", []) if re.search(p, title, re.I))
        if n: scored.append((n, f["name"]))
    scored.sort(reverse=True)
    return scored[0][1] if scored else "Unclassified"

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    lo = float(a[a.index("--min") + 1]) if "--min" in a else 1.5
    files = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not files or not os.path.exists(files[0]): print(__doc__); sys.exit(1)
    rows = json.load(open(files[0]))
    if isinstance(rows, dict): rows = rows.get("videos", [])
    by = {}
    for r in rows: by.setdefault(r.get("channel", "?"), []).append(r)
    out, thin = [], []
    for ch, vids in by.items():
        views = [float(v.get("views", 0) or 0) for v in vids]
        med = statistics.median(views) if views else 0
        if len(vids) < 4:
            thin.append((ch, len(vids)))
            continue
        for v in vids:
            m = (float(v.get("views", 0) or 0) / med) if med else 0
            out.append({"channel": ch, "title": v.get("title", ""), "views": int(v.get("views", 0) or 0),
                        "median": int(med), "multiple": round(m, 2),
                        "formula": classify(v.get("title", "")), "url": v.get("url", "")})
    out = [r for r in out if r["multiple"] >= lo]
    out.sort(key=lambda r: -r["multiple"])
    if as_json: print(json.dumps({"outliers": out, "skipped_thin_channels": thin}, indent=1)); return
    print(f"\n  broj videa: {len(rows)} | broj kanala: {len(by)} | izdvojeni rezultati od {lo}x ili više\n")
    for r in out[:25]:
        print(f"    {r['multiple']:5.2f}x  {r['views']:>9,}  prema medijani {r['median']:>9,}   {r['channel'][:22]:<22} {r['title'][:52]}")
        print(f"            {display_formula(r['formula'])}")
    if not out: print("    ništa nije prešlo prag - prikupi više videa po kanalu ili smanji --min")
    if thin:
        print(f"\n  kanali preskočeni zbog manje od 4 prikupljena videa: {len(thin)} - medijana od jednog ili")
        print( "  dva videa nije medijana: " + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    counts = {}
    for r in out: counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    if counts:
        print("\n  formule među izdvojenim rezultatima")
        for f, n in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"    {n:2d}x  {display_formula(f)}")
    print()

if __name__ == "__main__":
    main()
