---
name: yt-audit
description: >-
  Analiziraj YouTube kanal od početka do kraja — pakovanje videa, doslednost,
  prvih petnaest sekundi i šta prvo treba popraviti. Koristi za „audit my
  channel“ / „analiziraj moj kanal“, „why isn't my channel growing“ / „zašto
  moj kanal ne raste“, „review my videos“ / „pregledaj moje videe“ ili nalepljen
  URL kanala.
---

# yt-audit

Analiza koja nabraja dvadeset problema samo je način da izbegneš onaj koji je važan. Ova analiza se završava JEDNOM ispravkom.

## Pre nego što počneš da pišeš

1. Pročitaj `~/.claude/youtube/voice.md` ako postoji. To je profil korisnikovog glasa: kako govori
   pred kamerom, koje reči nikad ne koristi, kome se obraća i šta neće tvrditi. Ako fajl ne
   postoji, traži **tri njegova videa**, pročitaj ih ili napravi transkript, zaključi kakav mu je glas
   i napiši fajl. Skripta napisana pogrešnim glasom gora je nego da skripte nema, jer mora da je
   izgovori naglas.
2. Nikad ne izmišljaj broj, rezultat ili izvor. Ako bi neki podatak pojačao tekst, a nemaš ga,
   traži ga ili napiši rečenicu bez njega.

## Šta da pregledaš, ovim redom

1. **Poslednjih deset naslova kao celinu.** Pročitaj ih kao listu, onako kako ih prikazuje stranica
   kanala. Da li obećavaju različite stvari? Propusti ih kroz `../yt-package/title.py`. Kanal na kom
   svaki naslov ima isti oblik nema problem sa naslovima, već sa formatom.
2. **Sličice u veličini u kojoj se vide u fidu.** Smanji ih. Šta i dalje može da se razazna? Ako su
   tri od njih nečitljive u toj veličini, to je ono što treba popraviti i ništa drugo još nije važno.
3. **Prvih petnaest sekundi tri najnovija videa.** Napravi transkript i oceni ih pomoću
   `../yt-script/hookscore.py`. Tu većina kanala gubi gledaoce.
4. **Ritam objavljivanja.** Nije važna učestalost, već DOSLEDNOST. Šest videa u jednoj nedelji,
   pa ništa mesec dana, gore je nego jedan video na svake dve nedelje zauvek.
5. **Oblik grafikona zadržavanja gledalaca**, ako korisnik može da ga izveze. `/yt-retention`.

## Šta da predaš

- Jednu najveću ispravku, jasno imenovanu, uz ono što treba uraditi ove nedelje.
- Tri stvari koje već rade kako treba, da ih korisnik ne pokvari. Budi konkretan; „imaš dobru
  energiju“ nije zapažanje.
- Šta još NE treba raditi i zašto.

Nikad ne otvaraj analizu pohvalom koju ne misliš i nikad je ne završavaj listom od dvadeset stavki.

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji korisnik kopira, a poslednji red svakog pokretanja je pitanje: **objavljuješ ili menjaš?**
