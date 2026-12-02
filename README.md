[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/oxizbinance-aox/tiny-checkers-01-run-v4-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/oxizbinance-aox/tiny-checkers-01-run-v4-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

# Tiny Checkers v4

A checkers engine in a single `main.py` (standard library only, under
4,096 bytes) for the [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
bounty on make.fun. It plays 8x8 English draughts in the OpenSpiel
dialect — Black first, compulsory captures, multi-jumps, crowning ends
the move, 40-ply no-capture and 400-ply draws — against the house
engines through the trial env.

v4 vs v3: the same engine plus two measured improvements, each
replicated in self-play at the real node budget before it was kept —
a mobility term (weight 3, bitboard pseudo-mobility: free forward
steps for men, free diagonals for kings) and a quiescence search
that also follows quiet moves which crown a man when no capture
exists. Pooled self-play vs the v3 design: 80 games, W18 D57 L5
(+56.8 Elo). Budget stays 4500 nodes per depth; king 175, flat man
piece-square terms, back-rank guard, endgame divisor 6.

## How it plays

- Negamax alpha-beta search with a transposition table (the key
  includes plies-since-capture), iterative deepening to depth 11,
  quiescence through captures and crowning moves, killer moves and
  a history heuristic.
- The search runs to a fixed node budget per depth, never a clock
  and never unseeded randomness, so every move is a pure function
  of the position and a scored trial replays exactly.
- Evaluation: material (man 100, king 175), flat man piece-square
  terms, king centralisation, a back-rank guard, mobility, and an
  endgame term that grows the material lead as pieces come off.
- Move generation was checked against the kit referee: perft
  7/49/302/1469 from the start and zero mismatches over 802
  referee-checked positions.
