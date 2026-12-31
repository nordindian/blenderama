# राजू का हिसाब, episodes 2 to 10

Hindi stickman explainers for InfoCapsule4U. The production brief is `Raju-E02-E10-Claude.md`; the figure, the sets and the sound come from the solar film in `../solar_stickman`, which is used as it is and not changed.

## What is where

| Path | What it holds |
|---|---|
| `eNN/story.py` | the pictures of one episode: six scenes and a thumbnail |
| `eNN/short.py` | the same episode as a vertical Short |
| `eNN/voice.py`, `eNN/voice/`, `eNN/voice_short/` | how the text is spoken; the recorded voice and its timing |
| `eNN/meta.json` | title, description, chapters, pinned comment, sources, assumptions |
| `eNN/raju_eNN_short_hindi.mp4` | the finished Short, captions in the picture |
| `eNN/raju_eNN_hindi.mp4`, `.srt`, `thumbnail.jpg`, `check.txt` | the finished film and its check |
| `engine/facts.py` | every number of the series, with the sums the films rely on |
| `engine/props.py`, `engine/props2.py` | the things Raju handles, for all episodes |
| `engine/tts.py`, `build.py`, `sheet.py`, `run.py` | voice, scene building, contact sheets, the whole run |
| `engine/tall.py`, `engine/cut.py` | Shorts: placing, captions, end card; the voice of a Short |
| `STATUS.md`, `status.json` | what is finished; written by `run.py` |

## Setting up

Python 3.13, ffmpeg and the fonts already used by `../solar_stickman`.

```bash
python3.13 -m venv ~/raju && ~/raju/bin/pip install bpy numpy pillow fonttools
```

Working files (drawn pictures, scenes, sound) go to the folder named in `RAJU_WORK`. Keep that folder: what is in it is not made again.

```bash
export RAJU_WORK=~/raju_work
```

The Sarvam AI key is only needed for new or changed lines. It is read from `SARVAM_API_KEY` in the environment and never belongs in a file here.

## Making the films

Everything that is still missing, for all episodes. Run the same line again after an interruption: it goes on where it stopped.

```bash
python engine/run.py final --ep 2-10
```

One episode:

```bash
python engine/run.py final --ep 5
```

What new voice lines would cost, in characters, before anything is sent:

```bash
EP=5 python engine/tts.py --estimate
```

A contact sheet of scene 3 with 8 pictures:

```bash
EP=5 python engine/sheet.py 3 8
```

The sums:

```bash
python engine/facts.py
```

## Shorts

E02 to E04 are 16:9 films, and there is a Short of each: put `SHORT=1` in front of the commands. From E05 on an episode is only a vertical Short. Shorts are 1080x1920 and at most 3 minutes long (the YouTube limit). The Shorts of E02 to E04 have their own texts: `youtube_short.md`, `SOURCES_short.md`, `check_short.txt`. A Short opens with a hook and a call to subscribe and ends with the subscribe outro; its lines are listed in `SHORT` in `eNN/voice.py`, spoken by a livelier voice (`engine/cut.py`) with real pauses between the sentences; `SHORT_PAUSE` in `eNN/voice.py` makes single pauses longer. E05 has hardly any pauses (`SHORT_CUT` in `e05/voice.py`).

Its voice cost, before anything is sent:

```bash
EP=5 python engine/cut.py --estimate
```

## E11: how these films are made

`e11/` is a Short outside the brief: a five-step tutorial with Hinglish captions in Latin letters. What is said and what the caption shows stand side by side in `LINES` in `e11/voice.py`, and `SHORT_OUTRO` there replaces the usual outro. On Linux without a screen the renderer also needs `apt-get install libegl1 libgl1-mesa-dri`.

## Rules

- The narration is the text of the brief, word for word; a Short uses a selection of those lines plus its own hook, call and outro. The one exception is the price paragraph of E06, where the brief's own fallback is spoken because the price page could not be opened.
- Raju stays as he is: black figure, white head, black hair. A helmet only on the scooter.
- Every film ends with the spoken request to subscribe to InfoCapsule4U and the credit "आवाज़: Sarvam AI".
- A film without Raju is private. `run.py` writes it to `RAJU_WORK`, never into this folder.
- Nothing here uploads to YouTube.
