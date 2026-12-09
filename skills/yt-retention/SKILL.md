---
name: yt-retention
description: >-
  Pročitaj izvoz zadržavanja publike iz YouTube Studija i pronađi gde gledaoci
  zaista odlaze, pa reci šta treba promeniti. Koristi za „zašto ljudi prestaju
  da gledaju“, „zadržavanje mi je loše“, nalepljen grafikon ili CSV zadržavanja,
  ili „popravi mi tempo“.
  Primeri na engleskom: „why do people stop watching“, „my retention is bad“, „fix my pacing“.
---

# yt-retention

Grafikon zadržavanja je jedina iskrena povratna informacija koju ti YouTube daje. Skoro niko ga ne izvozi.

```bash
python3 retention.py retention.csv --duration 600
python3 retention.py retention.csv --transcript transcript.srt
```

Kako da preuzmeš datoteku: YouTube Studio → izaberi video → Analitika (Analytics) → Angažovanje (Engagement) → grafikon zadržavanja publike → ikonica za preuzimanje → Zadržavanje publike (Audience retention).

## Tri različita problema

- **GUBITAK NA UVODU** - ono što izgubiš u prvih 30 sekundi. Manje od 25% je zdravo. Ovo je uvek
  prvo što treba da popraviš i uvek se odnosi na prvih petnaest sekundi scenarija, nikad na montažu.
- **LITICE** - pojedinačni nagli padovi. Litica je trenutak: promena teme bez najave, čitanje
  sponzorske poruke, preduga priprema. Uz `--transcript` alat ispisuje šta je tada izgovoreno, pa
  izveštaj postaje primenljiv, a ne samo zanimljiv.
- **KLIZANJE** - postepen, stalan gubitak kroz sredinu. Ravnomerno klizanje znači problem s tempom.
  Rešenje je skraćivanje, ne prepisivanje.

## Šta da predaš

Navedi najveći pojedinačni gubitak i jednu izmenu za njega. Ne spisak od pet stavki. Zatim, samo ako
te pitaju, navedi ostalo. Ako je gubitak na uvodu zdrav, a klizanje ravnomerno, reci da je video dobar
i da je problem u pakovanju - uputi korisnika na `/yt-package`.

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji korisnik kopira, a poslednji red svakog pokretanja je pitanje: **objavljuješ ili menjaš?**
