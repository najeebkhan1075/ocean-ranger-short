# Ocean Ranger - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `lean_mix.py` + ffmpeg limiter.
Voice = `voice/voice.wav` (avocado_v2:vdc_3756, speed 135), gain only.
Standard mix: music +3 dB / SFX -6 dB (section targets in mix.py, event levels in sfx.py).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 59.987 s (exact voice length) |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at premaster gain (gitignored) |

## Master loudness (ffmpeg ebur128, peak=true)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBFS**, LRA 2.4 LU
- Premaster -20.2 LUFS / TP -3.2, then +6.55 dB into alimiter (limit 0.86).
- Music section gains (dB): hook -12.2, setting -9.05, action -6.41, dropout -6.41, return -8.64, bowl -10.17, consequence -9.23, callback -10.61. Music dropout: porthole smash 20.807 -> Luckily 38.277 (score dead-stop + storm SFX bed carries the listing/capsize).

## SFX events (22 cues, times from words.json anchors)
| time s | cue | what |
|---|---|---|
| 0.000 | amb_farm (bed) | North Atlantic air: wind, sea (hook-setting) |
| 5.013 | family_murmur | crew murmur on rig deck |
| 20.191 | warning_clank | rig steel clank |
| 20.807 | amb_blast (bed) | storm wind and sea rumble (smash-capsize) |
| 20.807 | release_clank + impact_boom | porthole smash crash/boom |
| 32.646 | exploded_hit + fall_whistle | lifeboats: wave/hull groan, rescue whoosh |
| 34.146 | house_wreck | heavy sea against the rig |
| 37.273 | doors_smash | capsize: hushed sea, quiet |
| 38.277 | amb_farm2 (bed) | quiet sea returns (luckily-analogy-memorial) |
| 40.482 | hands_strain | ballast strain whoosh (Unluckily) |
| 43.670 | cat_bell + squeeze_creak + empty_swell | bathtub toy clink/creak, bath water |
| 46.156 | empty_pop | toy settling soft pop (fill one float) |
| 49.232 | chickens_gone + survived_clank | hushed commission murmur, quiet clanks |
| 54.329 | crater_steps + theatre_step x2 | footsteps by the memorial |
| 59.087 | final_chime | soft triangle chime on the final chord |
