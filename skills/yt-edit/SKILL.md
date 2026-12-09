---
name: yt-edit
description: >-
  Pretvori transkript sirovog snimka u listu odluka za montažu — praznine,
  poštapalice i ponovljena snimanja, sa vremenskim kodovima. Koristi za „montiraj
  ovo“, „iseci praznine“, „zategni ovaj video“, „previše sam pričao“ ili
  bilo koji zahtev da skratiš snimak na osnovu transkripta.
  Primeri na engleskom: „edit this“, „cut the dead space“, „tighten this video“, „I rambled“.
---

# yt-edit

Lista odluka za montažu iz transkripta sa vremenskim oznakama. Alat ispisuje rezove. Ti ih primenjuješ.

```bash
python3 deadair.py transcript.srt              # srt, vtt ili whisper json
python3 deadair.py transcript.srt --floor 0.35 --json
```

Još nemaš transkript? Traži ga ili ga prvo napravi — rade `whisper`, `faster-whisper` ili titlovi
koje YouTube napravi za otpremanje koje nije javno. Ne nagađaj vremenske oznake.

## Šta pronalazi

- **PAUZA** (`DEAD` u JSON-u) — praznine duže od praga, skraćene po SREDINI tako da sa obe strane ostane predah.
  Ako isečeš tik uz govor, zategnut snimak zvuči zadihano.
- **POŠTAPALICA** (`FILLER`) — delove koji sadrže samo poštapalice poput „hm“, „pa da“, „uglavnom“.
- **PONAVLJANJE** (`REPEAT`) — rečenicu započetu ispočetka. Poredi je sa poslednjim delom koji je zaista govor,
  a ne doslovno prethodnim delom, jer se između dva pokušaja često nalazi „hm“.

## Šta neće uraditi

Ne menja medijsku datoteku. Nema stav o tvom B-rollu. Rez od 40% u izveštaju znači rez od 40%
GOVORA. Ako video sadrži dugu tihu demonstraciju, taj broj je pogrešan — proveri izveštaj uz
snimak pre nego što poveruješ trajanju na dnu.

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji možeš da kopiraš, a poslednji red svakog pokretanja je pitanje: **objavljuješ ili menjaš?**
