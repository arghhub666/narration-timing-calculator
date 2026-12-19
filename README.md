# Narration Timing Calculator

[![CI](https://github.com/arghhub666/narration-timing-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/arghhub666/narration-timing-calculator/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Agensi](https://img.shields.io/badge/Agensi-free_skill-7c3aed)](https://agensi.io/skills/narration-timing-calculator)

A free AI-agent skill that times a narration script before you record
it. It counts the words, applies a reading pace, adds pauses, and
tells you how many words to cut or add to hit 15, 30, 40, or 60
seconds. It also splits the script into timed scenes with short
on-screen text, and flags sentences that are too long for one breath.

Four paces are built in: children (2.2 words per second), calm (2.5),
standard (2.7), and fast (3.0). A 40 second script holds about 100
words at standard pace, about 80 for children.

## Try it

The skill is free on Agensi:
https://agensi.io/skills/narration-timing-calculator

## Example

An 81-word sample script timed at 33.9 seconds at standard pace with
a 1.5 second tail, 6.1 seconds under a 40 second target, so about 16
words to add. The same script at the children pace came to 40.7
seconds and fit.

## Honest limits

The result is an estimate based on the pace you pick. Real narrators
speed up and slow down, so aim a second or two under your target.
This times a script; it does not record or edit your video.

## What's inside

This repository contains the complete free skill package:

- `SKILL.md`
- `scripts/timing.py`
- `LICENSE` - MIT License
- `.github/workflows/ci.yml` - automated checks that run on every push

The same skill is also listed for free on Agensi: https://agensi.io/skills/narration-timing-calculator

## License

[MIT](LICENSE). Copyright (c) 2026 ARGH.
