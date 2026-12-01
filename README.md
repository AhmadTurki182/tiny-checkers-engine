# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/AhmadTurki182/tiny-checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/AhmadTurki182/tiny-checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in 4 KB of Python (3,663 bytes), written
for make.fun's "Tiny Checkers Engine" bounty. It plays a practice trial
against the house ladder and is scored by Elo.

## How it plays

- 32-square list board; precomputed step, jump and midpoint tables.
- Compulsory capture with multi-jump search; crowning ends the move,
  and men capture forward only, per the OpenSpiel dialect.
- Negamax alpha-beta with a transposition table (exact/lower/upper
  flags), capture-only quiescence, and killer + history move ordering.
- Iterative deepening, depths 1-9, under a fixed node budget of 50,000
  nodes a move: no clock, no randomness, fully deterministic, so a
  replay plays the same moves.
- Evaluation: material (man 100, king 165) plus piece-square terms for
  men (advance + centre) and kings (centre).

## Local practice result

Practice trial-0 (24 games vs the house ladder): **Elo 1,015**
(3 won, 14 drawn, 7 lost). That is well below the live top-10 cutoff
(~1,340 Elo), so this is a long shot, not a contender for a paid place.

## Files

- `main.py` — the whole engine (3,663 bytes). Python 3.13 standard
  library only; it reads, imports or execs no other file.
- `LICENSE` — MIT.
