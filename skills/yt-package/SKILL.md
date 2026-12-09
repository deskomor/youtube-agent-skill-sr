---
name: yt-package
description: >-
  Napiši i proveri naslov i sličicu za YouTube video kao jednu celinu. Pre
  objave proveri skraćivanje, ponavljanje i neodređenost. Koristi za „predloge
  naslova“, „kako da nazovem ovo“, „tekst na sličici“, „CTR mi je loš“,
  pakovanje videa ili svaki zahtev za preimenovanje ili prepakivanje postojećeg videa.
  Primeri na engleskom: „title ideas“, „what should I call this“, „thumbnail text“, „my CTR is bad“.
---

# yt-package

Naslov i sličica su JEDNA celina. Kada ih pišeš odvojeno, pakovanje često ne uspe: sličica ponovi
naslov, pa polovina prostora koji treba da privuče klik govori istu stvar dva puta.

```bash
python3 title.py --title "..." --thumb "AI JE URADIO"
python3 title.py titles.txt            # jedan naslov po redu, rangirano
```

## Pre nego što počneš da pišeš

1. Pročitaj `~/.claude/youtube/voice.md` ako postoji. To je korisnikov profil glasa: kako govori
   pred kamerom, koje reči nikada ne koristi, kome se obraća i šta neće da tvrdi. Ako fajl ne
   postoji, traži **tri njegova videa**, pročitaj ih ili transkribuj, zaključi kakav mu je glas i
   napravi fajl. Scenario napisan pogrešnim glasom gori je nego nikakav, jer korisnik mora da ga
   izgovori naglas.
2. Nikada ne izmišljaj broj, rezultat ili izvor. Ako bi neki podatak pojačao tekst, a nemaš ga,
   traži ga ili napiši rečenicu bez njega.

## Pravila koja alat primenjuje i zašto

- **60 znakova** je granica oko koje desktop pretraga skraćuje naslov, a **40** je granica na
  početnom prikazu mobilne aplikacije. Alat prijavljuje obe jer greške nisu iste: desktop rez gubi
  kraj, a mobilni rez može da izgubi temu.
- **Sličica ne sme da ponavlja naslov.** Druge reči, isto obećanje.
- **Najviše tri reči na sličici.** Pri veličini u prikazu četvrta reč postaje siva mrlja.
- **Broj, ime ili datum** vrede više od svakog prideva koji možeš da smisliš.
- **Dve reči velikim slovima su granica** posle koje naslov deluje kao spam.

## Napiši deset, zadrži dva

Napravi deset naslova, provuci ih kroz `title.py` i prikaži korisniku najbolja tri sa ocenama i
konkretnim problemom svakog od njih. Za pobednika napiši brif za sličicu: izraz lica, kadar, tri
reči i šta pozadina mora da uradi kako bi zadržala kontrast pri veličini u prikazu.

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji korisnik kopira, a poslednja rečenica svakog pokretanja glasi: **objavljuješ ili menjaš?**
