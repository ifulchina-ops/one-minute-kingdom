#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: Lost & Found.

Round 2 pitch, rebuilt after round 1 (One-Minute Kingdom) scored
636308 at rank 159 of 1939. The entries ranked around it share a
method: a concrete mundane setting with a system twist — a
cloakroom deduction game, bottled weather, a last laundromat.
This pitch follows that method with a train station's
lost-and-found desk: the hook is a specific job, the loop is a
clue-matching deduction with consequences, and the replay engine
is the shelf itself — unreturned objects persist, gather stories
and claimants, and turn early mistakes into late mysteries. The
pitch stays exactly four lines (Name, Hook, Core loop, Why
replay) inside the 120-word / 800-character limits.

This program assembles the pitch, checks it against the gate
(UTF-8 text of 1..800 characters, not only white space) and the
brief (four lines, at most 120 words), writes it to entry.txt in
the supported output locations, then reads it back and verifies it.
"""

import os

NAME = "Lost & Found"

HOOK = (
    "You run the night desk of a train station's lost-and-found, "
    "returning one strange object each shift to the passenger who "
    "needs it most."
)

CORE_LOOP = (
    "Three objects arrive and three passengers describe what they "
    "lost; you match them by clues, and every wrong match changes "
    "who walks in tomorrow night."
)

WHY_REPLAY = (
    "The shelf remembers: unreturned objects gather dust, stories, "
    "and new claimants, so by run fifty you are solving mysteries "
    "your first shifts created — and the station slowly fills with "
    "a hundred small endings you chose."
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
    # sentence-ending full stop, at the end, and no other sentence
    # terminator hiding inside it.
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("brief failed: hook is not exactly one sentence")
    if "!" in hook or "?" in hook:
        raise ValueError("brief failed: hook carries a second terminator")
    # The jam is a hundred-play pitch: the replay line must name
    # the run count it is arguing for, not just promise replay.
    why = lines[3][len("Why replay:"):].strip().lower()
    if "run" not in why and "hundred" not in why:
        raise ValueError("brief failed: replay line names no run count")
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
