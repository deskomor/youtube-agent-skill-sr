#!/usr/bin/env python3
"""deadair.py — lista odluka za montažu iz transkripta sa vremenskim oznakama.

    python3 deadair.py transcript.srt            # ili .vtt, ili whisper .json
    python3 deadair.py transcript.srt --floor 0.35 --json

Pronalazi tri vrste problema i ispisuje rezove kao listu koju možeš da primeniš, najnoviji problem prvi:
  DEAD    praznine između izgovorenih delova koje su duže od praga
  FILLER  delovi koji sadrže samo poštapalice ("hm", "pa da", "uglavnom")
  REPEAT  rečenica započeta ispočetka — drugi pokušaj istog početka

ŠTA NE RADI. Ne seče datoteku. Ispisuje EDL, ukupno trajanje rezova i krajnje trajanje,
a ti rezove primenjuješ u programu za montažu koji koristiš. Ovde ništa ne menja medijsku datoteku.
"""
import json, os, re, sys

FILLER_ONLY = re.compile(r"^[\s,.-]*((um+|uh+|er+|ah+|so|okay|ok|right|yeah|like|anyway|basically|"
                         r"actually|you know|i mean|let me see|hold on)[\s,.-]*)+$", re.I)
SERBIAN_FILLER_ONLY = re.compile(
    r"^[\s,.-]*(?:(?:hm+|ovaj|dobro|u redu|pa da|kao|uglavnom|zapravo|znaš|znas|mislim|"
    r"da vidim|čekaj|cekaj)(?:[\s,.-]+|$))+$", re.I)

def is_filler(text):
    return bool(FILLER_ONLY.match(text) or SERBIAN_FILLER_ONLY.match(text))

def parse_ts(s):
    s = s.strip().replace(",", ".")
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2]) if len(p) == 3 else int(p[0]) * 60 + float(p[1])

def load(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    if path.endswith(".json"):
        d = json.loads(raw)
        segs = d.get("segments", d if isinstance(d, list) else [])
        return [(float(s["start"]), float(s["end"]), (s.get("text") or "").strip()) for s in segs]
    cues, cur = [], None
    for line in raw.splitlines():
        m = re.match(r"\s*(\d[\d:.,]+)\s*-->\s*(\d[\d:.,]+)", line)
        if m:
            cur = [parse_ts(m.group(1)), parse_ts(m.group(2)), []]
            cues.append(cur)
        elif cur is not None and line.strip() and not line.strip().isdigit():
            cur[2].append(line.strip())
    return [(a, b, " ".join(t)) for a, b, t in cues if t]

def norm(t): return re.sub(r"[^a-zčćžšđ ]", "", t.lower()).split()

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    floor = float(a[a.index("--floor") + 1]) if "--floor" in a else 0.45
    a = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if not cues: print("nema pronađenih delova — da li je ovo srt, vtt ili whisper json?"); sys.exit(1)
    dur = cues[-1][1]
    cuts = []
    for i, (s, e, t) in enumerate(cues):
        if is_filler(t):
            cuts.append({"kind": "FILLER", "start": s, "end": e, "why": t.strip()[:48]})
        if i:
            gap = s - cues[i - 1][1]
            if gap > floor:
                keep = floor / 2
                cuts.append({"kind": "DEAD", "start": round(cues[i - 1][1] + keep, 3),
                             "end": round(s - keep, 3), "why": f"pauza od {gap:.2f}s"})
        # Ponovni početak se poredi sa poslednjim delom koji je zaista GOVOR. Poređenje sa doslovno
        # prethodnim delom propušta ponovljena snimanja u kojima se između pokušaja nalazi "hm",
        # a takvih je najviše.
        if t.strip() and not is_filler(t):
            j = i - 1
            while j >= 0 and (is_filler(cues[j][2]) or not cues[j][2].strip()): j -= 1
            if j >= 0:
                a1, b1 = norm(cues[j][2])[:5], norm(t)[:5]
                if len(a1) >= 3 and a1 == b1:
                    cuts.append({"kind": "REPEAT", "start": cues[j][0], "end": cues[j][1],
                                 "why": f'ponovni početak „{" ".join(a1)}“'})
    cuts = [c for c in cuts if c["end"] > c["start"]]
    cuts.sort(key=lambda c: c["start"])
    removed = sum(c["end"] - c["start"] for c in cuts)
    if as_json:
        print(json.dumps({"source": a[0], "duration": dur, "cuts": cuts,
                          "removed": round(removed, 3), "out": round(dur - removed, 3)}, indent=1)); return
    print(f"\n  {a[0]}   ulaz {dur:.2f}s, {len(cues)} delova, prag praznine {floor}s\n")
    oznake = {"DEAD": "PAUZA", "FILLER": "POŠTAPALICA", "REPEAT": "PONAVLJANJE"}
    for c in cuts:
        print(f"    {oznake[c['kind']]:<11} {c['start']:8.2f} -> {c['end']:8.2f}   {c['end']-c['start']:5.2f}s   {c['why']}")
    print(f"\n  {len(cuts)} rezova, uklonjeno {removed:.2f}s, izlaz {dur - removed:.2f}s "
          f"({removed / dur * 100:.1f}% kraće)\n")

if __name__ == "__main__":
    main()
