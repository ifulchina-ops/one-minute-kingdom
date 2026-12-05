#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: One-Minute Kingdom.

The pitch is exactly four lines (Name, Hook, Core loop, Why replay),
inside the 120-word / 800-character limits. The judge weighs
replayability first, so the Why replay line names the concrete thing
that changes between runs: every kingdom is built in the ruins of
the last one, so the map itself is the progression.

This program assembles the pitch, checks it against the gate
(UTF-8 text of 1..800 characters, not only white space) and the
brief (four lines, at most 120 words), writes it to entry.txt in
the supported output locations, then reads it back and verifies it.
"""

import os

NAME = "One-Minute Kingdom"

HOOK = (
    "Build a whole kingdom in sixty seconds, then inherit its ruins "
    "and build the next one on top."
)

CORE_LOOP = (
    "On a tiny grid you spend a ticking season placing farms, walls "
    "and wells; every tile you place feeds, floods or defends the "
    "tiles beside it when the storm hits at the minute's end."
)

WHY_REPLAY = (
    "Each run starts in the last kingdom's ruins — old walls become "
    "quarries, drowned farms become lakes — so run fifty is played "
    "on a map your first forty-nine built, and the goal shifts from "
    "surviving to leaving ruins worth inheriting."
)

LINES = [
    f"Name: {NAME}",
    f"Hook: {HOOK}",
    f"Core loop: {CORE_LOOP}",
    f"Why replay: {WHY_REPLAY}",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_pitch():
    return "\n".join(LINES)


def check_pitch(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate failed: {len(text)} chars not in 1..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("gate failed: pitch is only white space")
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError(f"brief failed: {len(lines)} lines, expected exactly 4")
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError(f"brief failed: line does not start with {label!r}")
        if not line[len(label):].strip():
            raise ValueError(f"brief failed: {label} line has no content")
    # The brief wants the hook to be one sentence: exactly one
    # sentence-ending full stop, at the end.
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("brief failed: hook is not exactly one sentence")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"brief failed: {words} words over the {MAX_WORDS} limit")
    return words


def output_targets():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    return targets


def write_entry(text):
    written = []
    for target in output_targets():
        directory = os.path.dirname(target)
        try:
            os.makedirs(directory, exist_ok=True)
        except OSError:
            continue
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
        written.append(target)
    if not written:
        os.makedirs("output", exist_ok=True)
        fallback = os.path.join("output", "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(text)
        written.append(fallback)
    return written


def main():
    pitch = build_pitch()
    words = check_pitch(pitch)
    targets = write_entry(pitch)
    print(pitch)
    for target in targets:
        with open(target, encoding="utf-8") as fh:
            check_pitch(fh.read())
    print(f"verified: 4 lines, {words} words, {len(pitch)} chars, gate ok")


if __name__ == "__main__":
    main()
