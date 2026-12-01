# tiny-checkers-01-run-20261201

A from-scratch English draughts engine in one 4 KB Python file (`main.py`,
stdlib only). 32-square bitboards, forced-capture multi-jump generation,
alpha-beta with iterative deepening under a fixed 10,000-node budget per
move (never a clock, so replays are deterministic), a small transposition
table, killer-move ordering, capture-only quiescence, and an evaluation of
material (man 100, king growing as pieces leave) plus piece-square terms
and a trade bonus. It talks to the env at `MAKEFUN_ENV_URL` (`/game`,
`/move`, `/resign`) and plays until the trial is done.

MIT licensed, see LICENSE.
