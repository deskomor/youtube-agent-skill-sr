#!/usr/bin/env python3
"""chapters.py — YouTube poglavlja iz transkripta sa vremenskim oznakama.

    python3 chapters.py transcript.srt            # ili .vtt / whisper .json
    python3 chapters.py transcript.srt --target 8 --json

Ispisuje blok opisa koji možeš direktno da nalepiš ispod videa. Ovde se proveravaju pravila samog
YouTube-a, umesto da se pretpostave: lista mora da počne sa 00:00, mora da ima najmanje tri stavke,
a svako poglavlje mora da traje najmanje 10 sekundi. Blok koji prekrši bilo koje od tih pravila bez
upozorenja neće postati poglavlja, zato ovaj alat proverava umesto da veruje.

Granice nastaju iz praznina — pauza koje stvarno praviš između celina — ocenjenih prema
trajanju pauze i promeni rečnika oko nje. Ovo je prvi nacrt koji preimenuješ, a ne sažetak.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-edit"))
from deadair import load, parse_ts  # noqa: E402  (isti parser, jedna implementacija)

STOP = set("the a an of for to in on and or is are was were be been with this that it as at by from "
           "you your i my we our they them he she but so if then than there here what which who how "
           "when where why not no yes do does did just really very like about into over out up down "
           "can could will would should have has had get got make made go going went one two".split())
SERBIAN_STOP = set("jedan jedna jedno dva dve sam si smo ste su biti bio bila bili je jeste nije nisu "
                   "ovaj ova ovo ovi koje koji koja kada gde kako zašto zato onda sada ćemo ćete "
                   "imam ima imaju može mogu treba samo veoma preko između posle pre nego".split())
SERBIAN_MARKERS = set("sam smo ste jeste nije nisu koji koja koje kada gde kako zašto zato onda sada "
                      "ćemo ćete imam imaju može mogu treba veoma između posle nego".split())

def keywords(text):
    words = re.findall(r"[a-zčćžšđ']{4,}", text.lower())
    # Srpske stop-reči se primenjuju samo kada tekst ima jasan srpski signal. Tako ocene postojećih
    # engleskih transkripata ostaju iste, a srpski naslovi i granice ne zavise od čestih veznih reči.
    is_serbian = bool(re.search(r"[čćžšđ]", text.lower())) or len(set(words) & SERBIAN_MARKERS) >= 2
    stop = STOP | SERBIAN_STOP if is_serbian else STOP
    return {w for w in words if w not in stop}

def mmss(t):
    t = int(t); h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    target = int(a[a.index("--target") + 1]) if "--target" in a else 7
    a = [x for x in a if not x.startswith("--") and not x.isdigit()]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if len(cues) < 6: print("premalo delova za poglavlja"); sys.exit(1)
    dur = cues[-1][1]
    cand = []
    for i in range(1, len(cues)):
        gap = cues[i][0] - cues[i - 1][1]
        before = " ".join(c[2] for c in cues[max(0, i - 12):i])
        after = " ".join(c[2] for c in cues[i:i + 12])
        kb, ka = keywords(before), keywords(after)
        shift = 1 - (len(kb & ka) / len(kb | ka)) if (kb | ka) else 0
        cand.append((gap * 1.6 + shift * 3.2, cues[i][0], i))
    cand.sort(reverse=True)
    picked, MIN = [0.0], 10.0
    for _, t, i in cand:
        if len(picked) >= target: break
        if all(abs(t - p) >= MIN for p in picked) and dur - t >= MIN:
            picked.append(t)
    picked.sort()
    chapters = []
    for n, t in enumerate(picked):
        end = picked[n + 1] if n + 1 < len(picked) else dur
        text = " ".join(c[2] for c in cues if c[0] >= t and c[1] <= end)
        kw = [w for w in keywords(text)]
        kw.sort(key=lambda w: -text.lower().count(w))
        title = " ".join(w.capitalize() for w in kw[:3]) or "Odeljak"
        chapters.append({"start": round(t, 2), "label": mmss(t), "draft_title": title,
                         "seconds": round(end - t, 2)})
    ok = len(chapters) >= 3 and chapters[0]["start"] == 0 and all(c["seconds"] >= MIN for c in chapters)
    if as_json:
        print(json.dumps({"valid": ok, "chapters": chapters}, indent=1)); return
    print()
    for c in chapters: print(f"  {c['label']} {c['draft_title']}")
    print(f"\n  {len(chapters)} poglavlja"
          f"{'' if ok else '  -- NEISPRAVNO: YouTube zahteva 3+, prvu stavku 00:00 i najmanje 10s po stavci'}")
    print("  Preimenuj svaki red pre lepljenja. Ovo su ključne reči teme, a ne tvoje reči.\n")

if __name__ == "__main__":
    main()
