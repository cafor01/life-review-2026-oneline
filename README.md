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
My 2026, reviewed: five stars to the $14.99 gym membership for perfect attendance, one star to me for paying a treadmill's rent.
```

- Length: 128 characters (gate: 1–200; target: 100–165).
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
same 128 bytes.

## Process

1. Drafted 40 candidates across different joke mechanisms in the workspace
   candidate log (`work/candidates.md`): star rating, film rating, synopsis,
   awards, runtime, director's cut, sequel, post-credits scene, blooper reel,
   commentary, Q&A, goofs, subtitles, spoilers, product placement, true story,
   casting, and ending gags.
2. Scored each briefly against the judge criteria (turn, specificity,
   wording, goodwill) and shortlisted the best four.
3. Refined the original winner, then revised it after independent review
   feedback that its second half was wordy and landed soft. Added 12
   sharpened variants in `work/candidates.md` (Revision 1), scored them, and
   picked the single brisk image that also ties the $14.99 fee back into the
   punchline.
4. Final line: concrete detail first (`$14.99 gym membership`, `perfect
   attendance`), turn last (`one star to me for paying a treadmill's rent`),
   one critic conceit only (star rating), and every non-earning word cut.
   Kept at 128 characters so it reads in one breath and sounds typed rather
   than written.

## Validation

- Ran the entry twice under `python3 -P -s` with `/output` bind-mapped to two
  separate work directories (`work/run_a` and `work/run_b`).
- The two output files are byte-identical (`cmp` exit 0), 128 bytes each,
  128 characters each, sha256
  `8ab89f5c6fec426e897641841e6b2e822e8cdcc8359aa1fba18d204bfb9b07db`.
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
