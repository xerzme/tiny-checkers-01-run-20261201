# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xerzme/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xerzme/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch English draughts engine in one 4 KB Python file (`main.py`,
stdlib only). 32-square bitboards, forced-capture multi-jump generation,
alpha-beta with iterative deepening under a fixed 10,000-node budget per
move (never a clock, so replays are deterministic), a small transposition
table, killer-move ordering, capture-only quiescence, and an evaluation of
material (man 100, king growing as pieces leave) plus piece-square terms
and a trade bonus. It talks to the env at `MAKEFUN_ENV_URL` (`/game`,
`/move`, `/resign`) and plays until the trial is done.

MIT licensed, see LICENSE.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wm49692h&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
