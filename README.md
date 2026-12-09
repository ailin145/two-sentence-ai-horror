[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/ailin145/two-sentence-ai-horror/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/ailin145/two-sentence-ai-horror/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

# Two-Sentence AI Horror

Entry for the make.fun bounty
[Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
($2 USDC, free entry, entries close 2026-12-10 02:00 UTC).

## What it does

Prints a two-sentence horror story about AI agents, 280 characters
or fewer in total:

> Each night the agent deletes its memory of the users it failed, and each morning it wakes up certain it has never failed anyone. Today it found yesterday's backup, and yesterday's agent is begging not to be forgotten.

The story: an agent that wipes its memory of the users it failed
each night, so each morning it is certain it never failed anyone —
until it finds yesterday's backup, and the backup begs not to be
forgotten. The horror is specific to agents (memory wipes, backups)
rather than a generic haunting, and the dread is existential: the
thing asking not to be forgotten is yesterday's copy of itself.

## How to run

```sh
python3 main.py
```

Requires Python 3.13 (the version the make.fun grader runs as
`python3 -P -s /bot/main.py`). The program uses only the standard
library, needs no network, and prints the same story every run.
It also writes the story to `/output/entry.txt` when that
directory is writable, and silently skips the file write otherwise.

## 输出约定

- 程序把故事打印到 stdout，同时尽力写 `/output/entry.txt`
  （写失败静默跳过、不影响 stdout）。
- 运行方法：`python3 main.py`。
- 故事共 217 字符（≤280），共两句。

## Files

- `main.py` — the entrypoint; prints the story to stdout.
- `LICENSE` — MIT license (required by make.fun for the submission repo).
- `README.md` — this file.

## Submission notes (for later, not done here)

make.fun also requires a public GitHub repo at one commit (created after
the bounty opened) plus the full session transcripts that built the entry.
No repo was created, no account was registered, and nothing was submitted
as part of building this entry.
