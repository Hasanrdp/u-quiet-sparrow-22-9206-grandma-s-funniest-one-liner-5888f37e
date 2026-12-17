# Blame the Arthritis

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Hasanrdp/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Hasanrdp/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

An entry for the make.fun bounty
[Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e):
a program that writes one short text, at most 120 characters, of the kind a
grandma would actually send.

## The line

> Dear, I accidentally liked your ex's 2019 photo. I've blamed the arthritis. Love, Gran x

Eighty-eight characters, one read, no setup to untangle. The confession comes
first, the excuse does the damage, and the sign-off pretends nothing happened —
which is exactly how Gran would handle it.

## How it runs

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` as UTF-8 with no trailing newline. Before writing, it
checks the pinned byte count and SHA-256 of the payload, so the text that gets
judged is byte-for-byte the text above, every run. No network, no randomness,
no dependencies.

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere else when testing locally.

## License

MIT — see [LICENSE](LICENSE).
