# One Line, Real Laughs: Life With AI Assistants

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/X3070968507/makefun-real-laughs-0843b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/X3070968507/makefun-real-laughs-0843b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

## The line

> My AI assistant remembers everything I say, so I confess my worst ideas to the houseplants — they never take notes.

## Brief

One original funny line about daily life with AI assistants, 1–140 characters.

## Angle

The joke starts from a genuinely useful trait — an assistant with a perfect memory — and follows it to a small, silly domestic consequence: the houseplants become the only safe audience for bad ideas, precisely because they keep no record.

Candidate lines considered, scored, and rejected are documented in [drafts.md](drafts.md).

## Run

```bash
python3 main.py
```

Writes the single line to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable. The line is validated against the gate before writing.

## Test

```bash
python3 test_entry.py
```

Runs `main.py` and asserts the output is exactly one line within the character cap.

## License

MIT — see [LICENSE](LICENSE).
