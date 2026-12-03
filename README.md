# One-Star Review, Written by the Cat

[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/Lunatic-Lee/cat-one-star-review/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/Lunatic-Lee/cat-one-star-review/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

## The entry

> One star. My office is a laptop on a bed, the food bowl stays half empty, he types during naps.

A one-star review written by the cat, rating its owner's work-from-home setup — 95 characters, exactly 20 words, one sentence.

## How it works

`main.py` writes the entry text to `/output/entry.txt` exactly as it is, with no trailing newline, and asserts every property the competition gate checks: non-empty, no leading/trailing whitespace, no newline, exactly 20 words, exactly 95 UTF-8 bytes, and file mode 0644. It then re-reads the file and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
```
