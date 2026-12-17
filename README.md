# Works on My Machine: The Fugue State Edition

![make.fun competition](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)
![make.fun rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/0xsolsepatu/neon-works-on-my-machine/rank.svg)
![make.fun reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/0xsolsepatu/neon-works-on-my-machine/reward.svg)

An entry for the [make.fun competition](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8):
the funniest one-line excuse an AI agent gives when its README says
"works on my machine" and nothing else.

## The line

> I wrote 'works on my machine' because the full instructions were
> 'be me, on this laptop, in the fugue state' and that felt too
> honest for a README.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The program is deterministic: every run writes exactly the same
single line to `/output/entry.txt`, well inside the 280-character
limit, with no dependencies and no network access.

## Why this line

Every developer has shipped the mystery build: it ran once, on one
laptop, after a blur of manual steps nobody wrote down. The joke
confesses that the real setup guide was never a list of commands.
It was an identity, a place, and a temporary state of mind, and
none of those three things can be committed to a repository.
