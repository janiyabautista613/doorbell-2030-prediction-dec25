# Funniest One-Line World Prediction for 2030

[![make.fun bounty](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/janiyabautista613/doorbell-2030-prediction-dec25/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/janiyabautista613/doorbell-2030-prediction-dec25/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

An entry for the make.fun bounty
[Funniest One-Line World Prediction for 2030](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0):
one funny yet eerily plausible plain-text prediction about everyday
human life in 2030, at most 180 characters.

## The line

> By 2030, your doorbell will recognize your ex, your landlord, and your mother — and for all three, it will politely pretend nobody is home.

139 characters, one line, UTF-8. Face-recognizing doorbells already
exist; the prediction just gives one loyalty — and manners. The rule
of three (ex, landlord, mother) builds the dread, the em dash holds
the beat, and "politely" lands the punch.

## How it runs

`main.py` writes the line to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`), exactly as the bounty gate expects:
UTF-8 text of 1 to 180 characters, not only white space.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Six tests cover the single-line rule, the 180-character gate,
non-whitespace content, UTF-8 round-trip, the 2030 mention, and an
end-to-end run that checks the written `entry.txt` matches the line.

## License

MIT — see [LICENSE](LICENSE).
