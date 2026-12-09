---
name: yt-viral
description: >-
  Pronađi šta zaista radi u korisnikovoj niši na YouTube-u i rangiraj sadržaj
  prema tome koliko je svaki video nadmašio sopstveni kanal, pa imenuj formulu.
  Koristi za „šta sada prolazi“, „pronađi viralne videe u mojoj niši“, „zašto je
  ovo eksplodiralo“, istraživanje konkurencije ili zbirku primera.
  Primeri na engleskom: „what's working right now“, „find viral videos in my niche“, „why did this blow up“.
---

# yt-viral

Sirov broj pregleda rangira veličinu kanala, ne ideje. Ovaj alat rangira prema **umnošku u odnosu
na medijanu sopstvenog kanala**, jer je to jedini način da se pitanje odnosi na video.

```bash
python3 swipe.py collected.json --min 2.0
```

## Prikupljanje ulaza

Treba ti najmanje **četiri videa po kanalu**, inače medijana ništa ne znači. Alat će preskočiti takav
kanal i reći ti da je to uradio. Prikupi podatke kako korisniku odgovara - najbrže je
`yt-dlp --flat-playlist -J` nad URL-om kanala, ali rade i javna stranica i ručni spisak.

```json
[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]
```

**Čitaj, ne prikupljaj podatke automatskim skrejpingom.** Koristi samo javne spiskove, nikad prijavljenu sesiju niti pristupne
podatke korisnikovog naloga.

## Čitanje rezultata

Umnožak je signal. Red sa formulom je procena NASLOVA, uparena sa
[21 formulom](../yt-script/hooks.json) - nije tvrdnja o tome zašto je video uspeo i to treba da kažeš
kada predstavljaš rezultat.

Šta da predaš: pet najboljih videa sa njihovim umnošcima, formulom koju je svaki koristio i JEDNOM
strukturnom osobinom koja im je zajednička. Zatim teži deo - koji od njih korisnik zaista može da
napravi ove nedelje, svojim glasom i sa onim što ima.

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji korisnik kopira, a poslednji red svakog pokretanja je pitanje: **objavljuješ ili menjaš?**
