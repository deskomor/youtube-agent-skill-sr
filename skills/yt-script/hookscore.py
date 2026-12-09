#!/usr/bin/env python3
"""hookscore.py — oceni YouTube udicu pre nego što potrošiš snimanje na nju.

Pet osobina dobija po 0–100 poena, a konačna ocena je 60% proseka i 40% najslabije osobine.
Najslabija karika namerno ima veliku težinu: udica sa četiri jake osobine i jednom mrtvom gubi
publiku baš na toj mrtvoj osobini, a prosek to sakrije.

    python3 hookscore.py hooks.txt            # jedna udica po redu, rangirano
    python3 hookscore.py --hook "jedna rečenica" # oceni jednu udicu
    python3 hookscore.py --json hooks.txt     # mašinski čitljiv izlaz

ŠTA OVAJ ALAT MOŽE I NE MOŽE DA TI KAŽE. Meren na 74 stvarne kratke udice (prvih 15 sekundi
automatskih titlova, osam najgledanijih i osam najmanje gledanih videa na pet kanala): dobro
razdvaja namerno loše udice od stvarnih, ali jedva razdvaja uspešne od neuspešnih udica istog
autora. Niska ocena je razlog da pogledaš ponovo; visoka ocena nikada nije obećanje.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json")))["hooks"]

# Engleski izrazi ostaju podržani; srpski ekvivalenti imaju iste težine.
FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel"}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable"}
FILLER_SR = {"zapravo","bukvalno","samo","stvarno","veoma","baš","kao","ljudi","hej",
             "dobrodošli","danas","snimak","pretplati","kanal"}
VAGUE_SR = {"neverovatno","neverovatan","neverovatna","ludo","ogromno","ogroman","ogromna",
            "moćno","moćan","moćna","ultimativno","najbolje","najbolji","najbolja",
            "revolucionarno","tajna","čudesno"}
CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|m|h)?|\$\d|\d+\s?(second|minute|hour|day|week|month|year)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself)\b", re.I)
YOU_SR = re.compile(r"\b(tebe|tebi|tvoj|tvoja|tvoje|tvoji|tvojih|tvojim|svoj|svoja|svoje)\b", re.I)
YOU_SR_PHRASE = re.compile(r"\b(pokazaću ti|ako imaš|treba ti|reći ću ti|da ti pokažem)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead)\b", re.I)
STAKE_SR = re.compile(r"\b(gubiš|izgubiš|izgubio|trošiš|traćiš|odustaneš|propadneš|košta|rizik|prestani|nikada|umre|mrtav)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually)\b", re.I)
CURIOSITY_SR = re.compile(r"\b(zašto|kako|šta|koji|koja|koje|dok|niko|osim|razlog|zapravo)\b", re.I)
SERBIAN_MARKERS = {"tvoj","tvoja","tvoje","tebi","tebe","zapravo","pokazaću","imaš","treba",
                   "zašto","šta","koji","koja","prestani","nikada","kanal","snimak",
                   "neverovatno","neverovatna","najbolji","najbolja","tajna"}

# Zadržava potpuno isto razdvajanje reči za postojeće engleske ulaze i dodaje srpska slova.
def words(t): return re.findall(r"[a-zčćžšđ0-9'%$.]+", t.lower())

def is_serbian(t):
    w = set(words(t))
    return bool(re.search(r"[čćžšđ]", t.lower()) or w & SERBIAN_MARKERS
                or re.search(r"\b(da li|kako da|pre nego što)\b", t, re.I))

def specificity(t):
    w = words(t)
    if not w: return 0
    nums = len(CONCRETE.findall(t))
    vague_words = VAGUE | VAGUE_SR if is_serbian(t) else VAGUE
    filler_words = FILLER | FILLER_SR if is_serbian(t) else FILLER
    vague = sum(1 for x in w if x in vague_words)
    filler = sum(1 for x in w if x in filler_words)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # Vlastita imena koja nisu na početku rečenice deluju kao konkretno imenovane stvari.
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))

def address(t):
    sr = is_serbian(t)
    n = len(YOU.findall(t)) + (len(YOU_SR.findall(t)) + len(YOU_SR_PHRASE.findall(t)) if sr else 0)
    first_six = " ".join(t.split()[:6])
    first = 30 if YOU.search(first_six) or (sr and (YOU_SR.search(first_six) or YOU_SR_PHRASE.search(first_six))) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    n = len(STAKE.findall(t)) + (len(STAKE_SR.findall(t)) if is_serbian(t) else 0)
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(t) else 0)))

def curiosity(t):
    sr = is_serbian(t)
    n = len(CURIOSITY.findall(t)) + (len(CURIOSITY_SR.findall(t)) if sr else 0)
    q = 18 if t.strip().endswith("?") else 0
    # Udica koja sama sebe razreši više nema otvoreno pitanje.
    closed_en = re.search(r"\b(because|so that|which means)\b", t, re.I)
    closed_sr = sr and re.search(r"\b(zato što|tako da|što znači)\b", t, re.I)
    closed = -18 if closed_en or closed_sr else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    n = len(words(t))
    if n == 0: return 0
    # 9–24 reči je opseg izgovorene udice pri oko 150 reči/min unutar 10 sekundi.
    if 9 <= n <= 24: return 100
    if n < 9:  return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)

PROPS = [("SPECIFICITY", specificity), ("ADDRESS", address), ("STAKES", stakes),
         ("CURIOSITY", curiosity), ("BREVITY", brevity)]

FORMULA_LABELS = {f["name"]: f.get("name_sr", f["name"]) for f in FORMULAS}
FORMULA_LABELS["Unclassified"] = "Neklasifikovano"
PROP_LABELS = {"SPECIFICITY": "KONKRETNOST", "ADDRESS": "OBRAĆANJE", "STAKES": "ULOZI",
               "CURIOSITY": "RADOZNALOST", "BREVITY": "SAŽETOST"}
BAND_LABELS = {"STRONG": "JAKA", "WORKABLE": "UPOTREBLJIVA", "WEAK": "SLABA"}

def classify(t):
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] + f.get("match_sr", []) if re.search(p, t, re.I))
        if n > hits: best, hits = f, n
    return (best["name"] if best else "Unclassified"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, verdict, name, hits

def band(v): return "STRONG" if v >= 72 else "WORKABLE" if v >= 55 else "WEAK"

def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {PROP_LABELS[k]:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'OCENA':<12} {verdict:3d}  {BAND_LABELS[band(verdict)]}")
    matched = f"  ({hits} poklapanja sa obrascem)" if hits else "  (nijedna formula se ne poklapa — to je obično sažetak, ne udica)"
    print(f"    formula      {FORMULA_LABELS.get(name, name)}" + matched)
    low = min(parts, key=parts.get)
    print(f"    najslabije   {PROP_LABELS[low]} — {FIX[low]}")

FIX = {
 "SPECIFICITY": "zameni jedan pridev brojem, imenom ili datumom",
 "ADDRESS": "reci „ti“ ili „tvoj“ u prvih šest reči",
 "STAKES": "reci šta gledaoca košta ako nastavi po starom",
 "CURIOSITY": "izbaci polovinu rečenice koja sama daje odgovor",
 "BREVITY": "koristi 9 do 24 reči; pročitaj naglas i stani kada ostaneš bez daha",
}

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  pobednik: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {BAND_LABELS[out[0]['band']]})\n")

if __name__ == "__main__":
    main()
