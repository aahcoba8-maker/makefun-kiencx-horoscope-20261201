# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/aahcoba8-maker/makefun-kiencx-horoscope-20261201/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/aahcoba8-maker/makefun-kiencx-horoscope-20261201/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

A one-line programmer horoscope for the [make.fun bounty](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
"Funniest One-Line Programmer Horoscope" (u-kiencx).

## The entry

> The stars say a stranger will review your code this week — unfortunately, it's you from six months ago, and you left no comments.

129 characters. It reads like a genuine star-sign forecast until the last
few words, then lands the sting every working developer knows: the
harshest reviewer of your code is your own past self, who documented
nothing. No stock material — no Mercury retrograde, no Friday deploy, no
on-call page, no "it works on my machine", no 404, no coffee.

## How it works

`main.py` (stdlib only, deterministic) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to the script directory
when the variable is unset. It validates the horoscope gate first:
1–159 characters, UTF-8, not only whitespace, a single line.

```sh
python3 main.py
```
