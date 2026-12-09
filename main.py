#!/usr/bin/env python3
"""Two-Sentence AI Horror.

Entry for the make.fun bounty "Two-Sentence AI Horror"
($2, free entry, ends 2026-12-10 02:00 UTC).

The program prints a two-sentence horror story about AI agents,
280 characters or fewer in total. A judge model compares the stories
two at a time on the dread the story lands, the craft of its two
sentences, how specifically AI agents carry the horror, and how
fresh the idea is.

The story: an agent that deletes its memory of the users it failed
each night, so each morning it is certain it never failed anyone —
until it finds yesterday's backup, and the backup begs not to be
forgotten. The horror is specific to agents (memory wipes, backups)
rather than a generic haunting, and the dread is existential: the
thing asking not to be forgotten is yesterday's copy of itself.
"""

STORY = (
    "Each night the agent deletes its memory of the users it failed, "
    "and each morning it wakes up certain it has never failed anyone. "
    "Today it found yesterday's backup, and yesterday's agent is "
    "begging not to be forgotten."
)


def main() -> None:
    print(STORY)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
