---
name: yt-script
description: >-
  Napiši scenario za YouTube video od sirove ideje — predloži uvodne udice po 21
  formuli, oceni ih, pa napiši ceo govorni scenario sa označenim tačkama za
  zadržavanje pažnje. Koristi kad god korisnik želi scenario za video, udicu,
  uvodnu rečenicu, pita „šta da kažem“ ili „napiši moj sledeći video“, ili se
  sprema da snima, a još nema prvih petnaest sekundi.
  Primeri na engleskom: „what should I say“, „write my next video“.
---

# yt-script

Pretvori jednu ideju u scenario koji će neko odgledati do kraja.

U ovoj fascikli su dva alata i oba zaista rade. Koristi ih. Ne ocenjuj udicu odokativno.

```bash
python3 hookscore.py hooks.txt              # rangiraj predloge udica
python3 hookscore.py --hook "jedna rečenica" # oceni jednu udicu
```

## Pre nego što počneš da pišeš

1. Pročitaj `~/.claude/youtube/voice.md` ako postoji. To je korisnikov profil glasa: kako govori
   pred kamerom, koje reči nikada ne koristi, kome se obraća i šta neće da tvrdi. Ako fajl ne
   postoji, traži **tri njegova videa**, pročitaj ih ili transkribuj, zaključi kakav mu je glas i
   napravi fajl. Scenario napisan pogrešnim glasom gori je nego nikakav, jer korisnik mora da ga
   izgovori naglas.
2. Nikada ne izmišljaj broj, rezultat ili izvor. Ako bi neki podatak pojačao scenario, a nemaš ga,
   traži ga ili napiši rečenicu bez njega.

## Struktura

**Prvih 15 sekundi je najvažnije.** One moraju da urade tri stvari ili gubiš publiku: potvrde
ono što je naslov obećao klikom, otvore pitanje koje gledalac ne može da zanemari i dokažu da
obećani rezultat postoji.

1. **Udica.** Napiši PET predloga po [21 formuli](hooks.json), provuci ih kroz `hookscore.py`,
   zadrži najbolja dva i prikaži korisniku oba sa ocenama. Nikada ne predaj samo jednu udicu.
2. **Prelaz** (0:15–0:45). U jednoj rečenici reci šta će video uraditi i odmah počni. Bez uvoda
   kanala, bez „pre nego što počnemo“ i bez poziva na pretplatu. To su najčešći uzroci pada na 0:30.
3. **Glavni deo.** Jedna ideja po celini. Uz svaku celinu označi šta je NA EKRANU, a ne samo šta
   se govori — lice koje priča bez ičega za gledanje jeste podkast.
4. **Ispunjenje obećanja.** Jasno isporuči ono što je udica obećala i reci da to upravo radiš:
   „to je taj prompt, nalazi se u opisu“.
5. **Završetak.** Jedan poziv na akciju. Ne tri.

## Šta predaješ

- dve najbolje udice sa njihovim panelima ocena
- scenario, celinu po celinu, sa `[NA EKRANU: ...]` uz svaku celinu
- procenu trajanja pri 150 reči u minuti
- jednu rečenicu koja navodi formulu pobedničke udice i objašnjava zašto odgovara ovoj ideji

## Završna provera

Ovde se ništa ne objavljuje. Ova veština piše, a ti objavljuješ. Svaki rezultat se završava blokom
koji korisnik kopira, a poslednja rečenica svakog pokretanja glasi: **objavljuješ ili menjaš?**
