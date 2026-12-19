---
name: narration-timing-calculator
description: Work out how long a narration script takes to read aloud, fit it to a target length such as 15, 30, 40, or 60 seconds, and split it into timed scenes with short on-screen text. Use when a creator has a voiceover script for a short video, explainer, or lesson and needs the timing checked before recording.
---

# Narration Timing Calculator

Most narration scripts are the wrong length. They get recorded, the
video runs long, and the fix is a re-record. This skill checks the
length first, with arithmetic instead of a guess, and tells you exactly
how many words to cut or add.

## What you need from the user

- The script, or the topic if they want one written to length.
- The target duration, if there is one: 15, 30, 40, and 60 seconds
  cover most short video.
- Who is listening. Children need a slower pace than adults.

If they do not know their pace, use the presets below and say which
one you picked.

## Reading paces

| Pace | Words/second | Words/minute | Suits |
| --- | --- | --- | --- |
| children | 2.2 | 132 | Young listeners, lessons, anything that must land slowly |
| calm | 2.5 | 150 | Audiobook style, documentaries, relaxed explainers |
| standard | 2.7 | 162 | Most short video narration |
| fast | 3.0 | 180 | Energetic delivery, ads, quick recaps |

A pace is an average. A real narrator speeds up and slows down, and a
synthetic voice follows its own settings. Treat the result as a close
estimate, then leave a small margin: aim a second or two under the
target, and keep a quiet tail of 1.5 to 2 seconds at the end of a
short video where nothing new is said.

## Step 1: Count and time the script

Use the included script so the count is exact:

```bash
python3 scripts/timing.py --file script.txt --pace standard --target 40 --tail 1.5 --scenes
```

It reports the word count, speech time, pause time (0.3 seconds
between sentences, 0.6 between paragraphs by default), the total, and
how many words to cut or add to hit the target. Use `--wps` when the
user knows their own pace, for example from a past recording: divide
that script's word count by its spoken seconds.

If you cannot run the script, do the same arithmetic by hand and show
it: words divided by words per second, plus pauses, plus the tail.
Never present a duration you have not counted.

## Step 2: Fit the script to the target

- **Over target:** cut words, do not just read faster. Remove the
  weakest detail first, then filler phrases, then merge short
  sentences. The calculator says how many words have to go; after
  editing, count again.
- **Under target:** add one concrete detail, an example, or a short
  closing line. Do not pad with repetition.
- **Writing from scratch:** budget the words first. For a target of
  T seconds, with pauses and tail taking P seconds, the script gets
  about (T - P) x pace words. At standard pace with a 1.5 second
  tail, a 40 second video holds roughly 100 words. A 15 second video
  holds roughly 35. Write to the budget, then check with the script.

Common budgets at standard pace, pauses and a 1.5 second tail
included, rounded:

| Target | Words, roughly |
| --- | --- |
| 15 seconds | 35 |
| 30 seconds | 75 |
| 40 seconds | 100 |
| 60 seconds | 155 |

For children at 2.2 words per second, a 40 second script is roughly
80 words.

## Step 3: Split into scenes

Run the calculator with `--scenes`, or group sentences yourself so
each scene runs about 4 to 6 seconds, one idea per scene. For each
scene give:

- Start and end second.
- The narration lines for that scene.
- On-screen text of 3 to 7 words that says the point, not the whole
  sentence. The viewer reads the card while hearing the line, so the
  card should be shorter than the line.
- One visual suggestion, kept simple: the subject, a place, a diagram.

Keep on-screen text away from the bottom of a vertical frame, where
platform captions and buttons sit, and away from the right edge where
the action buttons are.

## Step 4: Check breath and clarity

- Flag any sentence over 25 words or about 10 seconds. It is long for
  one breath and hard to follow. Split it.
- Read the script aloud in your head at the chosen pace. Mark places
  where a listener would need a beat, and put the pause there instead
  of relying on punctuation alone.
- Numbers, names, and abbreviations take longer to say than they look.
  Write them the way they should be spoken when the narrator is a
  synthetic voice.

## What to hand back

1. The verdict: word count, pace used, total seconds, and whether it
   fits the target.
2. The edited script if you cut or added words, with the new count.
3. The scene table with timings and on-screen text.
4. Any long-sentence warnings and what you changed.

## Limits, stated plainly

- This times a script. It does not record, edit, or upload anything.
- The estimate is only as good as the pace. If the user's narrator or
  voice tool runs faster or slower, measure one recording and pass
  that pace with `--wps`.
- Word counting treats hyphenated words and numbers as single words.
  A script full of figures will run a little longer than the count
  suggests.
