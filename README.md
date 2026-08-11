# Meme Sound Effects Compilation

37 sons d'effets meme extraits de la compilation YouTube [Modern Meme Sound Effects Compilation](https://youtu.be/nQstIbfauyo).

## Contenu

```
tracks/
├── 01_ah_fade.mp3                          (2.0s)
├── 02_alarm.mp3                            (7.0s)
├── 03_bad_to_the_bone.mp3                  (5.0s)
├── 04_bass_drop.mp3                        (4.0s)
├── 05_Ben_Salisbury_and_Geoff_Barrow_-_The_Alien.mp3 (6.0s)
├── 06_boo-womp.mp3                         (1.0s)
├── 07_boy_what_the_hell_boy.mp3            (3.0s)
├── 08_brain_fart.mp3                       (2.0s)
├── 09_creepy_piano.mp3                     (4.0s)
├── 10_edp_bell.mp3                         (8.0s)
├── 11_eh_eh_ehh.mp3                        (8.0s)
├── 12_fart_with_reverb.mp3                 (4.0s)
├── 13_flightreacts_dolphin_laugh.mp3       (3.0s)
├── 14_flightreacts_screaming.mp3           (3.0s)
├── 15_gah_dayum.mp3                        (2.0s)
├── 16_goku_ultra_instinct.mp3             (11.0s)
├── 17_heheheha.mp3                         (1.0s)
├── 18_keemstar_screaming.mp3               (6.0s)
├── 19_legalize_nuclear_bombs.mp3           (8.0s)
├── 20_metal_pipe_falling.mp3               (3.0s)
├── 21_nah_nah_nahnah_now.mp3               (6.0s)
├── 22_nerd_emoji.mp3                       (2.0s)
├── 23_omg_bruh_oh_hell_nah_man_wtf_man.mp3(11.0s)
├── 24_piano_riff.mp3                       (2.0s)
├── 25_prowler.mp3                          (4.0s)
├── 26_quandale_dingle_wassup.mp3           (3.0s)
├── 27_random_beeping_noises.mp3            (4.0s)
├── 28_RHAARW.mp3                           (3.0s)
├── 29_spongebob_disappointed.mp3           (3.0s)
├── 30_spongebob_disgusting.mp3             (3.0s)
├── 31_suspend.mp3                          (4.0s)
├── 32_vine_boom.mp3                        (4.0s)
├── 33_wet_fart.mp3                         (1.0s)
├── 34_what_the_hell_oh_ma_gawd.mp3         (9.0s)
├── 35_WOOOOO_YEAH_BABY.mp3                 (7.0s)
├── 36_yeet.mp3                             (1.0s)
└── 37_zelda_majoras_mask_bell_sound.mp3    (6.0s)
```

**Total** : 37 pistes · ~6.4 MB · 2 min 44 s

## Métadonnées

Le fichier `tracks_metadata.json` contient pour chaque piste :

- `num` : numéro de piste (ordre chronologique)
- `title` : nom du son
- `start` : timestamp de début (secondes)
- `end` : timestamp de fin (secondes)
- `duration` : durée (secondes)

## Recréer depuis zéro

```bash
# 1. Télécharger la source
yt-dlp -f bestaudio --extract-audio --audio-format mp3 --audio-quality 320K \
  -o "full_compilation.%(ext)s" "https://youtu.be/nQstIbfauyo"

# 2. Découper les pistes
python3 split_tracks.py
```

## Source

- **Vidéo YouTube** : <https://youtu.be/nQstIbfauyo>
- **Titre** : Modern Meme Sound Effects Compilation
- **Format source** : MP3 320 kbps, 48000 Hz, stéréo

## Méthode de découpage

Le découpage utilise les **chapitres YouTube** (34 pistes avec start/end précis) complétés par les **timestamps de la description** (4 pistes additionnelles : boo-womp, heheheha, wet fart, yeet) pour un total de **37 fichiers individuels**.

Le script `split_tracks.py` utilise `ffmpeg` en mode stream copy (`-acodec copy`) pour un découpage sans perte de qualité, avec fallback en ré-encodage si nécessaire.
