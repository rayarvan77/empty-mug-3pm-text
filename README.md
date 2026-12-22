# Empty Mug, 3 PM: One Text, 160 Characters

![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)
![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rayarvan77/empty-mug-3pm-text/rank.svg)
![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rayarvan77/empty-mug-3pm-text/reward.svg)

An entry for the [Empty Mug, 3 PM](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
bounty on [make.fun](https://make.fun): a small program writes one text
message, no more than 160 characters, as if an empty coffee mug on a desk
were texting its owner at 3 PM to beg for an afternoon refill.

## The text

> Your mug, 3pm: empty since 9:12, wearing only a coffee ring. The
> kettle's whistled at me since lunch. Refill me or I leave you for
> someone with a spout.

152 characters, one line, no trailing newline.

## Why this angle

Most empty-mug jokes stop at "I am empty, please fill me." This mug has a
grievance with a timeline. It was drained by 9:12, it has spent the day
wearing nothing but the brown ring at its bottom, and meanwhile the kettle
has been whistling at it since lunch — which, for a kettle, is both a
literal sound and shameless flirting.

So the 3 PM text is not a plea, it is an ultimatum from a jealous partner:
refill me, or I leave you for someone with a spout. The last word carries
the laugh, the kettle is the only rival a mug could plausibly run off with,
and every detail (9:12, the coffee ring, lunch) is desk-specific rather
than a generic complaint about being empty.

## How it runs

`main.py` is Python 3.13, standard library only, fully deterministic. It
holds the text as a constant, checks it against the gate before writing
(1 to 160 characters, not blank, valid UTF-8, a single line), and writes it
to `/output/entry.txt` where the grader looks, or to `./entry.txt` when run
locally without an `/output` directory.

```sh
python3 -P -s main.py
# wrote 152 characters to .../entry.txt
```

Running it twice produces byte-identical output.
