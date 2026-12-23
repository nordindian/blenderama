# Var som Magnus (vertical sketches, Swedish)

1080x1920, 24 fps, captions burned in, sound effects but no music. They use the stick-figure rig in `../solar_stickman`; see that README for the requirements.

| Film | Length | What it is |
|---|---|---|
| `var_som_magnus.mp4` | 0:29 | "Varför vill du jobba hos oss?" |
| `var_som_magnus_svaghet.mp4` | 0:59 | "Vad är din största svaghet?": two bad answers, Magnus's answer, the three steps behind it, follow on TikTok |

First film:

    python build.py var_som_magnus.blend
    python ../solar_stickman/render.py var_som_magnus.blend frames 1-686
    python audio.py var_som_magnus.json mix.wav

Second film, timed from the recorded words in `voice_svaghet/words.json`:

    python svaghet.py svaghet.blend
    python ../solar_stickman/render.py svaghet.blend frames 1-1407
    python audio.py svaghet.json mix.wav

"Det har hon hört hundra gånger" is shown but not spoken.

Voices: ElevenLabs (elevenlabs.io), free plan: non-commercial use with attribution. Bertil (narrator), Elin (interviewer),
voice id xLSuMqE8lY6L2H1GZA74 (Magnus), Filip and Sam (the two other candidates).

The advice in the second film (a real weakness that is not central to the job, what you do about it, no "perfektionist", no "inga svagheter")
follows search summaries of these pages; the pages themselves could not be opened from the build machine:
[Arbetsförmedlingen](https://arbetsformedlingen.se/for-arbetssokande/tips-inspiration-och-nyheter/artiklar/2026-03-04-sa-klarar-du-de-tuffa-fragorna-pa-anstallningsintervjun),
[Dagens PS](https://www.dagensps.se/karriar/sa-svarar-du-pa-intervjufragan-som-alla-hatar/),
[Ledigajobb](https://ledigajobb.se/articles/intervjufraga-styrkor-och-svagheter). What Magnus tells about himself is made up.
