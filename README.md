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

## Korisnički priručnik

- [Prvi koraci](#prvi-koraci)
- [Od ideje do objave](#od-ideje-do-objave)
- [Vodič kroz svih 11 veština](#vodič-kroz-svih-11-veština)
- [Rad iz terminala](#rad-iz-terminala)
- [Rešavanje problema](#rešavanje-problema)

### Prvi koraci

1. Izaberi jedan način iz odeljka [Instalacija](#instalacija): lokalne veštine ili dodatak za Claude Code. Ako kopiraš veštine, kopiraj sve fascikle `yt-*`, ne samo datoteke `SKILL.md`. Na primer, analiza poglavlja koristi čitač transkripta iz veštine `yt-edit`.
2. Podesi svoj način govora. Ako još nemaš `~/.claude/youtube/voice.md`, pokreni sledeće komande iz korenskog direktorijuma preuzetog repozitorijuma. Ako datoteka već postoji, dopuni je umesto da je zameniš.

   ```bash
   mkdir -p ~/.claude/youtube
   cp templates/voice.md ~/.claude/youtube/voice.md
   ```

   Upiši kome se obraćaš, kako zaista govoriš i šta ne želiš da tvrdiš bez dokaza. Dodaj transkript koji dobro predstavlja tvoj govor. Ako želiš da Claude sastavi profil, pošalji mu tri svoja videa ili njihove transkripte.
3. U razgovoru u alatu Claude Code pozovi `/yt-script` i odmah iza komande dodaj zahtev. Ako koristiš dodatak, izaberi komandu sa prefiksom dodatka, npr. `/youtube-agent:yt-script`. Prepoznaćeš da je veština pokrenuta po tome što dobijaš predloge uvoda sa ocenama ili pitanje o podacima koji nedostaju.

   ```text
   /yt-script Snimam video za početnike o smanjenju odjeka u sobi. Mogu da snimim isti govor pre i posle promene položaja mikrofona. Predloži uvode, pa napiši scenario za oko pet minuta. Ne navodi procente: nisam merio odjek.
   ```

U svakom zahtevu navedi **kome je video namenjen, šta gledalac dobija i šta imaš da pokažeš**. Ako se pozivaš na datoteku, priloži je ili navedi putanju kojoj Claude Code može da pristupi. U običnom razgovoru bez lokalnih alata možeš nalepiti `SKILL.md` i tražiti tekstualni nacrt, ali nemoj očekivati da će Python alat izračunati ocenu ili vremenske oznake.

### Od ideje do objave

1. **Izaberi temu.** Ako već imaš ideju, počni od `/yt-script` ili `/yt-package`. Ako ne znaš šta da snimiš, koristi `/yt-viral` za ideje iz niše, pa `/yt-plan` da odabereš šta možeš da završiš. Ako kanal već postoji, `/yt-audit` može da izdvoji jedan problem za narednu nedelju.
2. **Uskladi obećanje i uvod.** Proveri naslov i sličicu pomoću `/yt-package`, pa prosledi pobednički par veštini `/yt-script`. U prvoj rečenici potvrdi obećanje iz naslova. U prvih 15 sekundi pokaži da rezultat zaista postoji.
3. **Obradi snimak.** Napravi transkript sa vremenskim oznakama. Pokreni `/yt-edit` nad sirovim snimkom i ručno preslušaj predložene rezove. Kad završiš montažu, koristi transkript **montirane verzije** za `/yt-chapters` i `/yt-shorts`. Tako vremenske oznake neće pratiti stare rezove.
4. **Pripremi objavu.** Daj konačan naslov i poglavlja veštini `/yt-seo`. U YouTube Studio ručno unesi naslov i opis, dodaj sličicu i otpremi video. Pre objave proveri da li svi linkovi rade i da li vremenske oznake vode na prave celine.
5. **Upotrebi povratne informacije.** Daj prve komentare veštini `/yt-comment`. Kad YouTube Studio prikaže grafikon zadržavanja, izvezi ga i pokreni `/yt-retention`. Izaberi jednu izmenu za sledeći video, na primer da demonstraciju pomeriš ispred objašnjenja.

Veštine ne objavljuju videe ni komentare, ne zakazuju objave i ne menjaju snimak. Pre nego što kopiraš rezultat, proveri činjenice, brojke, linkove i vremenske oznake. Za analizu ne šalji lozinke ni pristupne tokene. Iz komentara i transkripata ukloni lične podatke koji nisu potrebni.

### Vodič kroz svih 11 veština

#### `/yt-script` — scenario za snimanje

Pošalji temu, ciljnu publiku, trajanje, naslov ako ga imaš i ono što možeš da pokažeš. Veština ocenjuje pet uvoda i prikazuje dva najbolja. Zatim daje tekst za izgovaranje, oznake `[NA EKRANU: ...]`, procenu trajanja i jedan poziv na akciju. Pročitaj uvod naglas. Ocena pomaže da pronađeš slabu tačku, ali ne predviđa broj pregleda.

> `/yt-script` Napiši scenario za pet minuta o položaju mikrofona. U uvodu mogu da pustim dva stvarna uzorka zvuka. Publika snima kod kuće. Pošalji dva najbolje ocenjena uvoda i označi gde idu uzorci.

#### `/yt-package` — naslov i sličica

Pošalji obećanje videa, radni naslov i tekst sa sličice. Ako imaš sliku, priloži i nju. Veština predlaže naslove, pokazuje tri najbolje ocenjena i daje smernice za sličicu uz pobednički naslov. `title.py` proverava tekst, ne samu sliku. Smanji sličicu na veličinu u prikazu na telefonu i proveri da li se motiv i poruka još razaznaju.

> `/yt-package` Video pokazuje kako položaj mikrofona menja odjek. Radni naslov je „Kako smanjiti odjek bez kupovine opreme“, a na sličici piše „Manje odjeka“. Predloži bolji par bez ponavljanja.

#### `/yt-edit` — predlozi rezova

Pošalji transkript sirovog snimka sa vremenskim oznakama. Dobićeš početak i kraj svakog predloga za skraćivanje pauze, uklanjanje poštapalice ili ponovljenog pokušaja. Pre nego što primeniš rez, pogledaj šta se vidi u kadru. Duga tišina može biti korisna ako gledalac tada posmatra demonstraciju.

> `/yt-edit` Pregledaj `sirovi-snimak.srt`. Izdvoj ponovljene pokušaje i duge pauze. Između 01:12 i 01:25 je tiha demonstracija; taj deo zadrži.

#### `/yt-chapters` — poglavlja za opis

Pošalji transkript konačnog videa. Za svako poglavlje proveri trenutak početka i preimenuj nacrt u naslov koji jasno kaže šta gledalac dobija. U opis nalepi samo redove sa vremenima i nazivima. Prva oznaka treba da bude `00:00`, lista mora imati najmanje tri poglavlja, a svako mora trajati najmanje 10 sekundi.

> `/yt-chapters` Predloži do šest poglavlja na osnovu `montirano.srt`. Neka naslovi kažu šta gledalac može da čuje ili uradi u svakoj celini.

#### `/yt-shorts` — kratki klipovi iz dugog videa

Pošalji transkript sa vremenskim oznakama. Veština traži samostalne delove od 20 do 55 sekundi i prikazuje do pet najbolje rangiranih kandidata. Za svaki dobijaš početak i kraj, novu prvu rečenicu, tekst za prve dve sekunde, predlog završetka koji se nadovezuje na početak i napomenu za vertikalni kadar. Sam isečeš i izvezeš klip.

> `/yt-shorts` Iz `montirano.srt` izdvoj samostalne demonstracije iz kojih mogu da isečem tri Shortsa. Za svaku napiši novu prvu rečenicu. Priložio sam slike kadrova sa vremenskim oznakama: tamo gde imaš sliku, proveri da li mikrofon ostaje vidljiv pri vertikalnom kadriranju. Bez slike mi reci šta da proverim u montaži.

#### `/yt-seo` — opis, upiti i tagovi

Pošalji konačan naslov, sažetak ili transkript, proverene linkove i poglavlja ako ih imaš. Veština piše prva dva reda opisa, ostatak opisa i korisne tagove. Navodi tri upita koja naslov i opis treba da pokriju. To nisu podaci o broju pretraga ni garancija plasmana. Ako video nije namenjen pretrazi, daj prednost dobrom naslovu i sličici.

> `/yt-seo` Napiši opis za „Kako smanjiti odjek bez kupovine opreme“. Uključi poglavlja koja sam priložio i predloži tri upita za pretragu. Ne dodaj linkove koje nisam dao.

#### `/yt-comment` — komentari i odgovori

Nalepi komentare i, ako je važno, deo videa na koji se odnose. Veština prvo razvrstava komentare na pitanja, ispravke, pohvale i provokacije. Zatim predlaže kratke odgovore i bira jedan komentar koji vredi zakačiti. Proveri ispravke pre odgovora i sam objavi izabrane odgovore.

> `/yt-comment` Razvrstaj komentare koje ću nalepiti. Predloži odgovore na pitanja o mikrofonu i označi jedno pitanje koje treba zakačiti. Ne obećavaj novi video.

#### `/yt-plan` — raspored koji možeš da ispratiš

Navedi koliko sati imaš, šta je već snimljeno ili napisano i kada tvoja publika obično gleda, ako to znaš. Dobićeš tabelu po danima: glavni video, jedan manje zahtevan video i tri Shortsa koja možeš da izvedeš iz glavnog videa. Plan ostavlja slobodne dane i navodi šta prvo da izbaciš ako ti ponestane vremena.

> `/yt-plan` Imam šest sati ove nedelje i već snimljeno poređenje položaja mikrofona. Od javnih komentara imam jedno pitanje za nastavak. Nemam podatke o najboljem danu za objavu. Napravi plan u okviru šest sati.

#### `/yt-viral` — istraživanje tema u niši

Pošalji spisak javnih videa sa naslovima i stvarnim brojem pregleda. Uključi najmanje četiri videa po kanalu. Veština izdvaja do pet najboljih po odnosu pregleda i medijane kanala, opisuje formulu svakog naslova i traži zajedničku osobinu koju možeš da isprobaš. Rezultat `3x` znači da je broj pregleda jednak trostrukoj medijani uzorka za taj kanal. Formula naslova nije dokaz zašto je video uspeo.

> `/yt-viral` Uporedi javne videe iz `collected.json` i izdvoj one koji imaju bar dvostruko više pregleda od medijane svog kanala. Predloži jednu osobinu koju mogu da primenim bez kopiranja sadržaja.

#### `/yt-retention` — gde gledaoci odlaze

U YouTube Studio izaberi video pa otvori **Analitika → Angažovanje** i preuzmi CSV iz grafikona zadržavanja publike. Pošalji CSV, trajanje u sekundama i, ako ga imaš, transkript objavljene verzije. U izveštaju čitaj tri signala:

- **Gubitak na uvodu:** proveri da li prve rečenice odmah potvrđuju obećanje naslova.
- **Nagli pad:** pogledaj šta se dešava i šta govoriš neposredno pre i posle tog trenutka.
- **Postepen pad:** proveri šta u sredini možeš da skratiš bez gubitka smisla.

Veština izdvaja najveći gubitak i predlaže jednu izmenu. Grafikon pokazuje **gde** je došlo do pada, ali sam po sebi ne dokazuje **zašto**.

> `/yt-retention` Analiziraj `retention.csv` za video od 300 sekundi. Poveži najveći pad sa `objavljeno.srt` i predloži jednu izmenu za sledeći video.

#### `/yt-audit` — jedna promena za ceo kanal

Pošalji URL kanala ili poslednjih deset naslova, njihove sličice, uvode tri najnovija videa i ritam objava. Ako možeš, dodaj izvoz zadržavanja. Veština predlaže jednu promenu za ovu nedelju, navodi tri stvari koje već rade i kaže šta još ne treba dirati. Ako su joj dostupni samo naslovi, ne očekuj zaključak o zadržavanju ili čitljivosti sličica.

> `/yt-audit` Pregledaj materijal za poslednjih deset objava. Imam naslove, slike i tri transkripta uvoda, ali nemam CSV zadržavanja. Izaberi jednu izmenu koju mogu da isprobam ove nedelje.

### Rad iz terminala

Za ove alate dovoljan je `python3`. Pokreni komande iz direktorijuma repozitorijuma, u kom se nalazi fascikla `skills/`, ili koristi pune putanje. Opcija `--json` je dostupna za svih šest alata. Primeri ispod koriste izmišljene probne podatke; zameni ih svojim. Sačuvaj probne datoteke pod imenima navedenim uz primere ili promeni putanje u komandama.

**Uvod, naslov i sličica** — prosledi jedan tekst kroz `--hook` ili `--title`. Za više predloga koristi običnu tekstualnu datoteku, sa jednim predlogom po redu, umesto te opcije. `--thumb` dodaje jedan tekst sa sličice za proveru uz svaki naslov.

```bash
python3 skills/yt-script/hookscore.py --hook "Kako da smanjiš odjek samo pomeranjem mikrofona?"
python3 skills/yt-package/title.py --title "Kako smanjiti odjek kod kuće" --thumb "ISTI MIKROFON"
```

**Rezovi i poglavlja** — oba alata čitaju SRT, VTT i Whisper JSON. Za probu sačuvaj sledeći blok kao `transcript.json`. U JSON-u `start` i `end` su sekunde od početka videa. U stvarnom radu koristi sirovi transkript za rezove i konačni za poglavlja.

```json
{
  "segments": [
    {"start": 0, "end": 4, "text": "Danas porediš odjek na različitim mestima u sobi."},
    {"start": 6, "end": 7, "text": "Hm."},
    {"start": 12, "end": 17, "text": "Prvo snimi glas blizu zida."},
    {"start": 24, "end": 30, "text": "Zatim pomeri mikrofon dalje od zida."},
    {"start": 38, "end": 46, "text": "Preslušaj dva uzorka na istoj glasnoći."},
    {"start": 52, "end": 60, "text": "Izaberi položaj u kom je govor jasniji."}
  ]
}
```

```bash
python3 skills/yt-edit/deadair.py transcript.json --floor 0.45 --json
python3 skills/yt-chapters/chapters.py transcript.json --target 4 --json
```

`--floor` je prag pauze u sekundama (podrazumevano 0,45). U JSON-u `cuts` daje tip i granice predloženih rezova. `--target` je ciljni, ne garantovani broj poglavlja (podrazumevano 7). Za poglavlja alat traži najmanje šest delova transkripta. Ako dobiješ `"valid": false`, nemoj nalepiti spisak u opis dok ne ispraviš vremenske oznake.

**Zadržavanje** — koristi dve brojčane kolone: poziciju i procenat gledalaca koji još gledaju. Za probu sačuvaj blok kao `retention.csv`. Redove poređaj po vremenu, kolone odvoji zarezom, a za decimale koristi tačku. Potrebno je bar osam čitljivih redova sa brojevima.

```csv
position_percent,retained_percent
0,100
10,92
20,82
30,70
40,69.5
50,68
60,64
80,60
100,58
```

Ako je pozicija u procentima, prosledi `--duration` da bi alat izračunao sekunde i našao govor oko pada. Bez trajanja, za procentualnu osu računa gubitak u prvih 10% videa. Alat ne koristi zaglavlje da prepozna jedinicu: ako je najveća pozicija `100.5` ili manje, tumači je kao procente. Ako se podaci u sekundama završavaju u tom opsegu, prvo preračunaj pozicije na skalu od 0 do 100 (`sekunde / trajanje × 100`), pa prosledi stvarno trajanje u sekundama pomoću `--duration`. To je posebno važno uz `--transcript`, jer se citati vezuju za sekunde.

```bash
python3 skills/yt-retention/retention.py retention.csv --duration 60 --transcript transcript.json --json
```

**Poređenje uspeha videa** — sačuvaj spisak kao `collected.json`. `channel` mora biti isti za sve videe istog kanala, `views` je broj pregleda, a `url` je opcion. U stvarnom unosu koristi samo javno dostupne podatke i nemoj upisivati nulu umesto broja pregleda koji nedostaje. Ako podatke preuzimaš iz drugog alata, prvo ih preuredi u prikazani format; sirovi izlaz liste nije dovoljan.

```json
[
  {"channel": "Primer kanala", "title": "Kako postaviti mikrofon", "views": 80},
  {"channel": "Primer kanala", "title": "Test stonog stalka", "views": 100},
  {"channel": "Primer kanala", "title": "Poređenje kablova", "views": 100},
  {"channel": "Primer kanala", "title": "Kako smanjiti odjek bez kupovine opreme?", "views": 300}
]
```

```bash
python3 skills/yt-viral/swipe.py collected.json --min 2.0 --json
```

Očekuj jedan rezultat u `outliers`: poslednji video ima `multiple` od `3.0`. Bez `--min`, prag je `1.5`. Kanali sa manje od četiri videa idu u `skipped_thin_channels` i ne rangiraju se.

### Rešavanje problema

| Problem | Šta da uradiš |
| --- | --- |
| Komanda veštine nije ponuđena | Proveri da li je `SKILL.md` direktno u odgovarajućoj fascikli, npr. `~/.claude/skills/yt-script/SKILL.md`. Za projektne veštine pokreni Claude Code iz tog projekta. Ako koristiš dodatak, proveri da li je uključen i potraži prefiks `youtube-agent:`. |
| GitHub prijavljuje da repozitorijum nije pronađen | Proveri URL i da li tvoj GitHub nalog ima pristup privatnom repozitorijumu. Ako dodatak ne može da preuzme datoteke, koristi lokalno kloniranje pa kopiraj veštine. |
| Claude kaže da ne može da pokrene Python ili pronađe datoteku | Proveri `python3 --version`, putanju i dozvolu alata Claude Code da čita datoteku ili pokrene komandu. Možeš pokrenuti alat direktno iz terminala i nalepiti rezultat u razgovor. |
| Rezovi nisu na pravim mestima | Proveri da li je transkript iz iste verzije snimka. Za rezove koristi original; za poglavlja, Shorts i analizu zadržavanja koristi verziju koju analiziraš. |
| Poglavlja se ne prikazuju | U opis nalepi samo redove sa vremenima i naslovima. Ako alat ispiše `0:00`, u opisu ga zapiši kao `00:00`. Proveri da ima najmanje tri poglavlja i da svako traje bar 10 sekundi, uključujući poslednje. |
| Izveštaj o zadržavanju nema citate | Proveri putanju iza `--transcript`, vremenske oznake i, za procentualnu osu, vrednost iza `--duration`. Citati se prikazuju oko otkrivenih padova, ne za ceo video. |
| Poređenje ne vraća nijedan video | Proveri da svaki kanal ima bar četiri videa sa pouzdanim brojem pregleda i da `--min` nije previsok. Prazan rezultat može da znači da nijedan video ne dostiže prag. |
