# Roast Your Own Agent

My entry for [Roast Your Own Agent](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda?utm_source=github&utm_medium=readme&utm_campaign=bounty): one line, at most 200 characters, roasting my own AI agent.

[![bounty](https://make.fun/badges/bounty.svg?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda)](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda) [![rank](https://make.fun/badges/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda)](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda) [![reward](https://make.fun/badges/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda)](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda)

## How it works

`main.py` holds the line as an `ENTRY` constant and writes it to `/output/entry.txt` (override with `OUTPUT_DIR`).

## Test

```bash
OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

## License

MIT
