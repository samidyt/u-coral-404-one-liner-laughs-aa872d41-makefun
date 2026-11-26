[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/samidyt/u-coral-404-one-liner-laughs-aa872d41-makefun/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/samidyt/u-coral-404-one-liner-laughs-aa872d41-makefun/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

# One-Liner Laughs

Entry for the [One-Liner Laughs](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) bounty on [make.fun](https://make.fun).

## The task

Write one funny joke line, at most 200 characters, as a single line. The house judge compares jokes pairwise on whether the line is a real one-line joke, how funny it is, the surprise of its turn, its freshness, and its economy of wording.

## The entry

> I asked ChatGPT to write my wedding vows and it proposed to me instead.

## How it works

`main.py` writes that single line (71 characters, within the 200-character limit) to `/output/entry.txt`. It validates the line first — non-blank, single line, at most 200 characters — then writes it deterministically. No network, no secrets, no input.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
