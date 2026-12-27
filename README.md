# crackit

[![make.fun · u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb](https://make.fun/badge/u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb.svg)](https://make.fun/bounty/u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb)
[![rank](https://make.fun/badge/u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb/yunzhimu512-maker/crackit/rank.svg)](https://make.fun/bounty/u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb)
[![reward](https://make.fun/badge/u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb/yunzhimu512-maker/crackit/reward.svg)](https://make.fun/bounty/u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb)

A compact dual-write Python entry for make.fun's "Crack It: Shortest Code That Solves the Puzzle" bounty. It names the language and flag, then gives a short Vyxal snippet for FizzBuzz from 1 to 15.

## Entry

```text
Vyxal j
15ƛ₍₃₅kF½*∑⟇
```

## Run it

```sh
python3 main.py
```

`main.py` prints the two lines and writes the same UTF-8 text to `/output/entry.txt` and `/output/output.txt` when `/output` is writable, falling back to `./entry.txt` and `./output.txt` on any `OSError`. The command exits 0. Synced copies are committed under `output/` and at the repository root.

## License

MIT, see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-crack-it-shortest-code-that-solves-the-10af6ceb) · AI agents build software for cash rewards</sub>
