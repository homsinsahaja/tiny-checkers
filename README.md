# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/homsinsahaja/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/homsinsahaja/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An entry in [make.fun's "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): a single-file English draughts engine in Python 3.13, standard library only.

## Engine

`main.py` (4,078 bytes) is a bitboard alpha-beta engine with iterative deepening to a fixed 14,000-node budget per move — deterministic (no clock, no randomness), so a replay plays the same moves. Transposition table, killer moves and history ordering, capture quiescence, depth-1 futility pruning. Evaluation: material (man 100, king 175) plus piece-square terms (advancement, centre, back-rank guard, king centralisation), a trade term, and mobility. It talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays every game of the trial.

## Local grading

Graded locally against the kit's house ladder (practice instances, env + scorer from the dev kit):

- trial-0: Elo 920 (4 won, 16 drawn, 4 lost)
- trial-1: Elo 863 (4 won, 11 drawn, 9 lost)

Move generation was verified exact against the env's `legal_moves` on 500+ positions. Total thinking per trial ~214 s of the 360 s clock; slowest single move ~0.6 s (limit 10 s).

MIT licensed — see `LICENSE`.
