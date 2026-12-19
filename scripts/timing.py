#!/usr/bin/env python3
"""Narration timing calculator.

Counts the words in a narration script and works out how long it takes
to read aloud at a chosen pace, including pauses between sentences.
Standard library only.

Examples:
  python3 timing.py --file script.txt
  python3 timing.py --file script.txt --pace children --target 40
  python3 timing.py --text "Your script here." --wps 2.7 --scenes
"""

import argparse
import json
import re
import sys

PACES = {
    "children": 2.2,   # about 132 words per minute, slow and clear
    "calm": 2.5,       # about 150 words per minute, audiobook pace
    "standard": 2.7,   # about 162 words per minute, typical short video
    "fast": 3.0,       # about 180 words per minute, energetic delivery
}

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*")
SENTENCE_RE = re.compile(r"[^.!?]+[.!?]+[\"')\]]*|[^.!?]+$")


def words(text):
    return WORD_RE.findall(text)


def sentences(text):
    parts = []
    for chunk in re.split(r"\n\s*\n", text.strip()):
        for match in SENTENCE_RE.findall(chunk.replace("\n", " ")):
            s = match.strip()
            if words(s):
                parts.append(s)
    return parts


def analyse(text, wps, sentence_pause, paragraph_pause, tail):
    sents = sentences(text)
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if words(p)]
    total_words = len(words(text))
    speech = total_words / wps if wps else 0.0
    pauses = max(0, len(sents) - 1) * sentence_pause
    pauses += max(0, len(paragraphs) - 1) * paragraph_pause
    return {
        "words": total_words,
        "sentences": len(sents),
        "words_per_second": wps,
        "words_per_minute": round(wps * 60),
        "speech_seconds": round(speech, 1),
        "pause_seconds": round(pauses, 1),
        "tail_seconds": tail,
        "total_seconds": round(speech + pauses + tail, 1),
        "sentence_list": sents,
    }


def scene_split(sents, wps, sentence_pause, max_scene_seconds):
    scenes = []
    current = []
    current_seconds = 0.0
    clock = 0.0
    for s in sents:
        s_seconds = len(words(s)) / wps
        extra = s_seconds + (sentence_pause if current else 0.0)
        if current and current_seconds + extra > max_scene_seconds:
            scenes.append((clock, current, current_seconds))
            clock += current_seconds + sentence_pause
            current, current_seconds = [s], s_seconds
        else:
            current.append(s)
            current_seconds += extra
    if current:
        scenes.append((clock, current, current_seconds))
    out = []
    for i, (start, group, seconds) in enumerate(scenes, 1):
        text = " ".join(group)
        out.append({
            "scene": i,
            "start": round(start, 1),
            "end": round(start + seconds, 1),
            "seconds": round(seconds, 1),
            "words": len(words(text)),
            "text": text,
        })
    return out


def warnings(sents, wps):
    out = []
    for i, s in enumerate(sents, 1):
        n = len(words(s))
        seconds = n / wps
        if n > 25 or seconds > 10:
            out.append(
                "Sentence %d is %d words (about %.1f seconds). "
                "That is long for one breath. Split it or trim it."
                % (i, n, seconds)
            )
    return out


def main():
    ap = argparse.ArgumentParser(description="Narration timing calculator")
    ap.add_argument("--file", help="Text file with the script")
    ap.add_argument("--text", help="Script text given directly")
    ap.add_argument("--pace", choices=sorted(PACES), default="standard",
                    help="Reading pace preset (default: standard)")
    ap.add_argument("--wps", type=float,
                    help="Words per second, overrides --pace")
    ap.add_argument("--sentence-pause", type=float, default=0.3,
                    help="Pause between sentences in seconds (default 0.3)")
    ap.add_argument("--paragraph-pause", type=float, default=0.6,
                    help="Extra pause between paragraphs (default 0.6)")
    ap.add_argument("--tail", type=float, default=0.0,
                    help="Quiet tail at the end in seconds (default 0)")
    ap.add_argument("--target", type=float,
                    help="Target total duration in seconds, e.g. 40")
    ap.add_argument("--scenes", action="store_true",
                    help="Split the script into timed scenes")
    ap.add_argument("--max-scene-seconds", type=float, default=6.0,
                    help="Longest scene when splitting (default 6)")
    ap.add_argument("--json", action="store_true", help="Print JSON")
    args = ap.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.text:
        text = args.text
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        ap.error("give --file, --text, or pipe the script on stdin")

    wps = args.wps if args.wps else PACES[args.pace]
    result = analyse(text, wps, args.sentence_pause,
                     args.paragraph_pause, args.tail)
    sents = result.pop("sentence_list")
    result["pace"] = args.pace if not args.wps else "custom"
    result["warnings"] = warnings(sents, wps)
    if args.scenes:
        result["scenes"] = scene_split(sents, wps, args.sentence_pause,
                                       args.max_scene_seconds)
    if args.target:
        diff = result["total_seconds"] - args.target
        result["target_seconds"] = args.target
        result["difference_seconds"] = round(diff, 1)
        # Words to cut or add, pauses held roughly constant.
        result["words_to_cut"] = max(0, round(diff * wps))
        result["words_to_add"] = max(0, round(-diff * wps))
        fits = abs(diff) <= max(1.0, args.target * 0.05)
        result["fits_target"] = fits

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print("Words: %d in %d sentences" % (result["words"], result["sentences"]))
    print("Pace: %s, %.1f words/second (%d words/minute)"
          % (result["pace"], wps, result["words_per_minute"]))
    print("Speech: %.1fs + pauses %.1fs + tail %.1fs = %.1fs total"
          % (result["speech_seconds"], result["pause_seconds"],
             result["tail_seconds"], result["total_seconds"]))
    if args.target:
        if result["fits_target"]:
            print("Target %.0fs: fits (difference %+.1fs)."
                  % (args.target, result["difference_seconds"]))
        elif result["difference_seconds"] > 0:
            print("Target %.0fs: %.1fs over. Cut about %d words."
                  % (args.target, result["difference_seconds"],
                     result["words_to_cut"]))
        else:
            print("Target %.0fs: %.1fs under. Add about %d words."
                  % (args.target, -result["difference_seconds"],
                     result["words_to_add"]))
    for w in result["warnings"]:
        print("Warning:", w)
    if args.scenes:
        print("\nScenes:")
        for sc in result["scenes"]:
            print("%2d. %5.1f-%5.1fs (%4.1fs, %2d words) %s"
                  % (sc["scene"], sc["start"], sc["end"], sc["seconds"],
                     sc["words"], sc["text"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
