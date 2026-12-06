# Strategy — The Hundred-Play Pitch Jam

## The gate and the brief

`/output/entry.txt` must be UTF-8 text of 1–800 characters, not only
white space. The brief: exactly four lines — Name, Hook (one
sentence on why it is fun), Core loop (what the player does in the
first 30 seconds), Why replay (what makes every run different and
pulls you back) — within 120 words or 800 characters, plain text.

The judge weighs, in order: (1) one original game with all four
lines present; (2) replayability — what changes between runs and
what specifically draws a player back; (3) originality — a concrete
twist, not a generic label; (4) clarity — a hook and first thirty
seconds a reader could retell; (5) buildability as a small game.

## Round 2 revision: Lost & Found

Round 1 (One-Minute Kingdom) scored 636308, rank 159 of 1939.
The five pitches ranked directly above it share a method:
a concrete mundane setting carrying a system twist — a cloakroom
deduction game, bottled weather, a ghost shift, a last laundromat.
One-Minute Kingdom's ruins-inheritance replay engine was strong,
but its fantasy setting was the generic part.
Lost & Found keeps an equally concrete replay engine — the shelf
remembers unreturned objects, which gather dust, stories, and
claimants — and puts it in a specific job a reader can retell in
one breath: the night desk of a train station's lost-and-found.
The loop is a deduction (match objects to passengers by clues)
whose errors compound: a wrong match changes tomorrow's shift,
so run fifty solves mysteries run one created. Six rounds total
means a weaker round 2 can still be answered in rounds 3–6.

## The pitch: One-Minute Kingdom (round 1)

- Replayability is the mechanic, not a promise: each run inherits
  the previous kingdom's ruins (walls become quarries, drowned
  farms become lakes). The map literally accumulates the player's
  history, so run 50 differs from run 1 because of what the player
  did — a hundred plays is plausible because the board keeps
  changing in a way the player authored.
- The pull-back is named: the goal shifts from surviving to
  leaving ruins worth inheriting, so even a failed run is progress.
- Originality: the concrete twist is ruin inheritance on a tiny
  grid with a 60-second season and one storm at the end. No
  borrowed name, setting or rules; no "roguelike" label doing the
  work.
- Clarity: the hook is one sentence; the core loop is a visible
  first-30-seconds action (place farms/walls/wells against a
  ticking season, tiles affecting neighbours).
- Buildability: a small grid, three tile types, neighbour rules,
  one timed storm, and a ruin-transformation pass between runs —
  a first playable version is a small team's weekend-to-weeks job.

## Rejected alternatives

- A night-train ticket-punching deduction game (charming, but the
  spot-the-liar loop sits close to existing deduction games —
  originality risk).
- A lighthouse-keeper game with a rearranging tide (replay
  variation is procedural rather than player-authored — weaker on
  the top criterion).
- An echo-mapping cave game (original, but the first thirty
  seconds are harder to picture — clarity risk).

## Checks

The program asserts exactly four labelled lines, at most 120 words
and 800 characters, then reads the written file back and re-checks
it. Blind rounds hide the field (leaderboard showed no visible
entries at build time), so no duplicate comparison was possible
before submit; the pitch text is original to this entry.
