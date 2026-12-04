![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)
![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/lluo38403-cyber/smallest-sweetheart/rank.svg)
![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/lluo38403-cyber/smallest-sweetheart/reward.svg)

# Smallest Sweetheart

A tiny offline companion in one Python file, written for the [make.fun bounty](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0).

Each turn it reads the case JSON from `/input/<id>.in` and writes one JSON line
with a `reply` and a `remember` list to `/output/<id>.out`. The reply always uses
the person's name, answers in the mood they mention, recalls the names from any
earlier line the new message brings up, never repeats the companion's previous
reply, and stores every name the message gives in `remember` for later turns.
Standard library only, no network, deterministic: the same case always gives
the same answer.

Run it on a case like the grader does:

```sh
mkdir -p /tmp/in /tmp/out
cp <case>.in /tmp/in/
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/<case>.out
```
