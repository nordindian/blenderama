# Var som Magnus (vertical sketches, Swedish)

1080x1920, 24 fps, captions burned in, sound effects but no music. They use the stick-figure rig in `../solar_stickman`; see that README for the requirements.

| Film | Length | What it is |
|---|---|---|
| `var_som_magnus.mp4` | 0:29 | "Varför vill du jobba hos oss?" |
| `var_som_magnus_svaghet.mp4` | 0:59 | "Vad är din största svaghet?": two bad answers, Magnus's answer, the three steps behind it, follow on TikTok |
| `magnus_1_beratta_om_dig.mp4` | 0:49 | Interview question 1 of 7: "Berätta om dig själv" |
| `magnus_2_varfor_just_dig.mp4` | 0:47 | Interview question 2 of 7: "Varför ska vi anställa just dig?" |
| `magnus_3_varfor_slutade_du.mp4` | 0:44 | Interview question 3 of 7: "Varför slutade du på ditt förra jobb?" |
| `magnus_4_loneansprak.mp4` | 0:46 | Interview question 4 of 7: "Vad har du för löneanspråk?" |
| `magnus_5_om_fem_ar.mp4` | 0:43 | Interview question 5 of 7: "Var ser du dig själv om fem år?" |
| `magnus_6_konflikt.mp4` | 0:47 | Interview question 6 of 7: "Berätta om en konflikt på jobbet" |
| `magnus_7_fragor_till_oss.mp4` | 0:45 | Interview question 7 of 7: "Har du några frågor till oss?" |

First film:

    python build.py var_som_magnus.blend
    python ../solar_stickman/render.py var_som_magnus.blend frames 1-686
    python audio.py var_som_magnus.json mix.wav

Second film, timed from the recorded words in `voice_svaghet/words.json`:

    python svaghet.py svaghet.blend
    python ../solar_stickman/render.py svaghet.blend frames 1-1407
    python audio.py svaghet.json mix.wav

"Det har hon hört hundra gånger" is shown but not spoken.

A week of films, one interview question a day (`vecka.py`; texts in `vecka_manus.py`, TikTok captions in `tiktok_vecka.md`).
Each voice is recorded once for the whole week; `vecka_rost.py DIR` cuts the recordings into lines and finds the word times:

    python vecka.py 1 dag1.blend
    python ../solar_stickman/render.py dag1.blend frames 1-1178
    python audio.py dag1.json mix.wav

The advice follows search summaries of these pages (they could not be opened from the build machine). What Magnus tells about himself, and the salary of 45 000 kr, are made up.
Tell about yourself: [Arbetsförmedlingen](https://arbetsformedlingen.se/for-arbetssokande/tips-inspiration-och-nyheter/artiklar/2026-11-11-beratta-om-dig-sjalv---sa-kan-du-svara-pa-jobbintervjun).
Why you: [Arbetsförmedlingen](https://arbetsformedlingen.se/for-arbetssokande/cv-ansokan-och-intervju/jobbintervjun/vanliga-intervjufragor).
Why you left: [Chef](https://chef.se/artiklar/5-arliga-svar-som-garanterat-gor-succe-pa-jobbintervjun/), [Ledigajobb](https://ledigajobb.se/articles/vanliga-intervjufragor).
Salary: [Arbetsförmedlingen](https://arbetsformedlingen.se/for-arbetssokande/arbeta-i-sverige/lon-och-formaner), [Fysioterapeuterna](https://www.fysioterapeuterna.se/globalassets/dokument-fortroendevalda/information-studenter/viktigt-infor-anstallning-2024.pdf), [Ledigajobb](https://ledigajobb.se/articles/loneansprak).
Five years and conflict: [Arbetsförmedlingen](https://arbetsformedlingen.se/for-arbetssokande/tips-inspiration-och-nyheter/artiklar/2026-03-04-sa-klarar-du-de-tuffa-fragorna-pa-anstallningsintervjun), [Vision](https://vision.se/lon-utveckling/soka-jobb/arbetsintervju-fragor).
No source was found for the three questions in day 7; they are our own suggestions.

Voices: ElevenLabs (elevenlabs.io), free plan: non-commercial use with attribution. Bertil (narrator), Elin (interviewer),
voice id xLSuMqE8lY6L2H1GZA74 (Magnus), Filip and Sam (the two other candidates).

The advice in the second film (a real weakness that is not central to the job, what you do about it, no "perfektionist", no "inga svagheter")
follows search summaries of these pages; the pages themselves could not be opened from the build machine:
[Arbetsförmedlingen](https://arbetsformedlingen.se/for-arbetssokande/tips-inspiration-och-nyheter/artiklar/2026-03-04-sa-klarar-du-de-tuffa-fragorna-pa-anstallningsintervjun),
[Dagens PS](https://www.dagensps.se/karriar/sa-svarar-du-pa-intervjufragan-som-alla-hatar/),
[Ledigajobb](https://ledigajobb.se/articles/intervjufraga-styrkor-och-svagheter). What Magnus tells about himself is made up.
