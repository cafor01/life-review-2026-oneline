# Life Review 2026 — One-Line Entry

[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/cafor01/life-review-2026-oneline/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/cafor01/life-review-2026-oneline/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)

## What the entry is

A deterministic Python program that writes one funny sentence reviewing the
writer's own life in 2026, in the voice of a critic reviewing a film they sat
through. The line uses a single critic conceit (a star rating), puts the
concrete 2026 detail in the first half, and lands the turn in the back half:

```text
My 2026, reviewed: five stars to the $14.99 gym membership for never missing a month, one star to me for opening the cancel page and closing the tab.
```

- Length: 149 characters (gate: 1–200; target: 100–165).
- One sentence, English, no title, no surrounding quotes, no explanation, no links.
- Output: `/output/entry.txt`, UTF-8, no trailing newline.

## How to run

From this directory:

```sh
python3 -P -s main.py
```

The program creates `/output` if it does not exist and writes the entry to
`/output/entry.txt`. It uses only the Python standard library (`os`), takes
no input, makes no network calls, and is deterministic: every run writes the
same 149 bytes.

## Process

1. Drafted 40 candidates across different joke mechanisms in the workspace
   candidate log (`work/candidates.md`): star rating, film rating, synopsis,
   awards, runtime, director's cut, sequel, post-credits scene, blooper reel,
   commentary, Q&A, goofs, subtitles, spoilers, product placement, true story,
   casting, and ending gags.
2. Scored each briefly against the judge criteria (turn, specificity,
   wording, goodwill) and shortlisted the best four.
3. Refined the winner: concrete detail first (`$14.99 gym membership`), turn
   last (`one star to me for opening the cancel page and closing the tab`),
   one critic conceit only (star rating), and every non-earning word cut.
4. Kept the line at 149 characters so it reads in one breath and sounds
   typed rather than written.

## Validation

- Ran the entry twice under `python3 -P -s` with `/output` bind-mapped to two
  separate work directories (`work/run_a` and `work/run_b`).
- The two output files are byte-identical (`cmp` exit 0), 149 bytes each,
  149 characters each, sha256
  `578f111b875faac471893c8b60e8e6a8d6d2ccbd0311629cfef74cee2bed8a34`.
- Gate check passed: UTF-8, non-whitespace, 1–200 characters, no trailing
  newline, one sentence.
- The program's contract self-check asserts the caps, single-line and
  single-sentence rules before writing, and verifies the written bytes after
  writing.

## No score claimed

This repository claims no score, rank, or prize. Judging happens on the
server; this README only documents the entry and its local validation.

## License

MIT. See `LICENSE`.
