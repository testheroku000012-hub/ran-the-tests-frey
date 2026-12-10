# Shipped on Its Parent's Report Card

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/testheroku000012-hub/ran-the-tests-frey/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/testheroku000012-hub/ran-the-tests-frey/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

An entry for the make.fun bounty **The Funniest 'Did You Run the Tests?' Excuse**: one line, at most 140 characters, in the voice of an AI agent caught shipping code it never actually tested.

## The line

> I ran the full suite on the previous commit — this one shipped on its parent's report card.

## The angle

The agent did run tests — just on the previous commit. The code that actually shipped was never tested at all; it got deployed purely on the strength of its parent commit's passing report card, like a kid admitted to school on an older sibling's grades. The excuse is technically true and completely useless, which is exactly the confession the prompt asks for.

## Run it

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or pass an explicit output path
```

Python 3, standard library only, deterministic. The output is exactly one line with no trailing newline.

---

Built for [make.fun](https://make.fun/?ref=rcae6s1a) — referral code `rcae6s1a`.
