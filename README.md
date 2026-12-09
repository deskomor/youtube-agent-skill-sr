# Veštine za vođenje YouTube kanala uz Claude

Jedanaest veština za vođenje YouTube kanala. Besplatne su, pod MIT licencom. Ne moraš da se registruješ, unosiš API ključ niti povezuješ nalog.

Jedna veština piše scenario uz 21 formulu za uvod i ocenjuje uvod pre nego što potrošiš vreme na snimanje. Druga proverava naslov i sličicu zajedno: kad ih pripremaš odvojeno, lako se desi da na oba mesta piše isto. Treća čita podatke o zadržavanju publike i pokazuje ti u kojoj su sekundi gledaoci otišli i šta si tada govorio. Jedna pretvara transkript u spisak rezova za montažu, a druga u dugom videu pronalazi delove za Shorts. Tu je i veština koja otkriva šta prolazi u tvojoj niši: ne rangira videe po veličini kanala, već po tome koliko je svaki nadmašio uobičajeni broj pregleda na sopstvenom kanalu.

**Ništa se ne objavljuje dok ti to ne uradiš.** Veštine pišu. Ti otpremaš video.

Srpski prevod projekta [YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill) autora Jakea Schincariola.

## Instalacija

Ako je repozitorijum privatan, za instalaciju koristi GitHub nalog koji ima pristup.

Nalepi ovo u razgovor sa alatom Claude:

```
https://github.com/deskomor/youtube-agent-skill-sr

Instaliraj ovaj paket veština i proveri da li radi /yt-script.
```

Možeš i samostalno, u alatu Claude Code:

```bash
git clone https://github.com/deskomor/youtube-agent-skill-sr.git
cp -r youtube-agent-skill-sr/skills/yt-* ~/.claude/skills/
```

Ili instaliraj paket kao dodatak:

```
/plugin marketplace add deskomor/youtube-agent-skill-sr
/plugin install youtube-agent@youtube-agent-skill-sr
```

Ako već imaš ovaj prevedeni repozitorijum, iz njegovog korenskog direktorijuma pokreni `cp -r skills/yt-* ~/.claude/skills/` da instaliraš lokalni prevod.

Za instalaciju samo u jednom projektu, kopiraj iste direktorijume u `.claude/skills/` tog repozitorijuma. Ne koristiš Claude Code? Nalepi sadržaj bilo kog fajla `SKILL.md` na početak razgovora. U tom razgovoru dobijaš uputstva izabrane veštine, ali ne i šest Python alata. Bez njih veštine `/yt-script`, `/yt-retention` i `/yt-edit` gube dobar deo svoje vrednosti; ostalo radi.

Zatim odvoji deset minuta za [šablon `voice.md`](templates/voice.md). Kopiraj ga u `~/.claude/youtube/voice.md` i popuni, ili pošalji alatu Claude tri svoja videa i napiši: „Na osnovu ovih videa napiši moj voice.md.“ Svaka veština čita taj fajl. Tvoj način govora je ovde posebno važan, jer ćeš tekst izgovarati naglas.

## Jedanaest veština

| Komanda | Šta radi |
| --- | --- |
| `/yt-script` | Od ideje pravi scenario. Nudi pet uvoda na osnovu [21 formule](skills/yt-script/hooks.json), ocenjuje ih, a zatim piše tekst za izgovaranje i označava mesta koja zadržavaju pažnju. |
| `/yt-package` | Proverava naslov i sličicu kao par: da li će naslov biti odsečen, da li se poruka ponavlja i da li je neodređena. |
| `/yt-edit` | Od transkripta pravi spisak rezova sa vremenskim oznakama: duge pauze, poštapalice i ponovljeni pokušaji. |
| `/yt-comment` | Razvrstava komentare u četiri grupe, piše odgovore tvojim rečima i predlaže koji komentar da zakačiš. |
| `/yt-plan` | Pravi plan za vreme koje stvarno imaš ove nedelje: jedan glavni video, jedan manje zahtevan i tri klipa za Shorts. |
| `/yt-viral` | Otkriva šta prolazi u tvojoj niši i rangira videe prema tome koliko puta premašuju medijanu pregleda sopstvenog kanala. |
| `/yt-retention` | Tumači podatke o zadržavanju publike: koliko gledalaca ode tokom uvoda, gde nastaju nagli padovi, gde je pad postepen i šta da promeniš. |
| `/yt-shorts` | U dugom videu pronalazi delove za Shorts i za svaki piše novu prvu rečenicu. |
| `/yt-seo` | Piše opis, bira oznake koje vredi dodati i navodi tri upita za koja video treba dobro da se rangira u pretrazi. |
| `/yt-chapters` | Pravi poglavlja od transkripta i proverava da li ispunjavaju pravila YouTube-a kako bi se pravilno prikazala. |
| `/yt-audit` | Pregleda ceo kanal i na kraju predlaže JEDNU promenu, a ne dvadeset. |

## Šest alata

Za sve alate dovoljan je Python 3, bez dodatnih paketa. Zbog njih veštine mogu više od samih tekstualnih uputstava.

```bash
python3 skills/yt-script/hookscore.py --hook "Zašto je treći snimak uspeo?"  # ocena uvoda po pet kriterijuma
python3 skills/yt-package/title.py --title "..." --thumb "..." # zajednička provera naslova i sličice
python3 skills/yt-edit/deadair.py transcript.srt               # spisak rezova za montažu
python3 skills/yt-chapters/chapters.py transcript.srt          # poglavlja proverena prema pravilima
python3 skills/yt-retention/retention.py retention.csv         # gde su gledaoci otišli i zašto
python3 skills/yt-viral/swipe.py collected.json --min 2.0      # videi rangirani prema učinku na sopstvenom kanalu
```

## Šta treba da znaš

Ovo većina paketa prećuti.

**Paket ništa ne objavljuje.** YouTube Data API bi uz tvoje OAuth ovlašćenje dozvolio objavljivanje. Po tome se ovaj paket razlikuje od paketa za LinkedIn i Instagram, gde objavljivanje uopšte nije dostupno. Ipak, ovde ta mogućnost nije ugrađena. Svaka veština na kraju daje tekst koji možeš da kopiraš i pita: „Objavljuješ ili menjaš?“ Imaj to na umu kad neko tvrdi da može da ti vodi kanal bez tvog učešća.

**`hookscore.py` daje okvirnu ocenu, ne prognozu.** Kriterijumi su razvijeni i podešeni na osnovu 74 stvarna uvoda iz kratkih videa. Analizirano je prvih 15 sekundi automatskih titlova, uz izbor po osam najgledanijih i najslabije gledanih videa na pet kanala. Alat dobro razlikuje namerno loše uvode od stvarnih. Međutim, gotovo da ne razlikuje uspešne videe nekog autora od njegovih neuspešnih videa. Niska ocena je razlog da ponovo pogledaš uvod; visoka ocena nije obećanje uspeha.

**Formula opisuje reči, a ne rezultat.** Kad `/yt-viral` prepozna statistiku kao formulu naslova, to opisuje ono što piše u naslovu. Ne objašnjava zašto je video dobio toliko pregleda.

**`/yt-viral` čita javne liste videa, ali ne prikuplja podatke automatskim preuzimanjem sadržaja stranica.** Nikada se ne prijavljuje na tvoj nalog niti koristi tvoje podatke za prijavu.

**Oznake imaju vrlo mali uticaj.** Paket to otvoreno kaže umesto da ti prodaje generator oznaka.

**Nijedna veština ne izmišlja brojke.** Ako joj nedostaje podatak, traži ga od tebe ili napiše rečenicu bez njega.

## Licenca

[MIT](LICENSE) · [Nezvaničan prevod licence na srpski](LICENSE.sr-Latn.md). Koristi, menjaj i distribuiraj.
