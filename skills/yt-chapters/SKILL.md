---
name: yt-chapters
description: >-
  Napiši YouTube poglavlja iz transkripta i proveri ih prema pravilima samog
  YouTube-a da bi se zaista prikazala. Koristi za „dodaj poglavlja“, „vremenske
  oznake“ ili „podeli ovaj video na celine“.
  Primeri na engleskom: „add chapters“, „timestamps“, „break this video into sections“.
---

# yt-chapters

```bash
python3 chapters.py transcript.srt --target 8
```

## Pravila koja nisu opciona

Ako lista poglavlja prekrši bilo koje od ovih pravila, bez upozorenja uopšte neće postati poglavlja —
blok će samo stajati u opisu i neće raditi:

- Prva stavka mora biti **00:00**.
- Moraju postojati **najmanje tri** stavke.
- Svaka mora trajati **najmanje 10 sekundi**.

Alat proverava sva tri pravila i kaže ti kada lista nije ispravna, umesto da ti dozvoli da je nalepiš.

## Preimenuj svaki red

`chapters.py` dobro pronalazi GRANICE — ocenjuje pauze koje stvarno praviš prema tome koliko
se rečnik menja oko njih. Naslovi koje ispisuje jesu ključne reči teme i predstavljaju nacrt.
Poglavlje pod nazivom „Sličice Naslovi Pakovanje“ samo je privremen naziv. Prepravi svako u obećanje
te celine, glasom korisnika, u tri do pet reči.

Poglavlja su i dijagnostika zadržavanja publike: ako celinu ne možeš da imenuješ u pet reči, onda su
to dve celine ili je u pitanju prazni hod.

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji možeš da kopiraš, a poslednji red svakog pokretanja je pitanje: **objavljuješ ili menjaš?**
