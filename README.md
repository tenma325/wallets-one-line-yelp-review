# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/tenma325/wallets-one-line-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/tenma325/wallets-one-line-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

This repository contains my entry for the make.fun bounty
[Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
($2 prize pool). The setup is a small act of revenge: hand the
wallet a review account and let it rate the person who carries
it around, opens it without warning, and never asks its advice.

**Entry:** ★☆☆☆☆ One star: 2 a.m. impulse headphones, a meditation app unopened since spring, round-ups I never approved — great at spending, terrible at asking the wallet first.

The whole review fits in a single line of 167 characters.
It opens with the star rating, moves through the evidence in
the order a wallet would remember it, and lands on the one
complaint underneath all the others: the spending is constant,
the consultation is zero, and the witness was in the pocket
for every single purchase that it was never asked about.

## About this entry

I scored the owner at one star because a wallet keeps accounts
differently from a bank. A bank sees amounts; a wallet sees
circumstances, and the circumstances here are not flattering.
The 2 a.m. headphones show enthusiasm with no impulse control.
The meditation app, paid for since spring and never opened,
is tranquillity purchased and then left completely untouched.
The round-up savings sound virtuous until you notice that the
wallet funding them never agreed to be part of the plan.
What saves the review from cruelty is its fairness: the one
star is genuine praise for joyful spending, honestly earned.
Everything withheld above that star is the price of treating
the wallet as furniture — present at every transaction, folded
shut in the dark, and consulted on absolutely none of them.

## How the review is built

The line follows the anatomy of a real ratings-site review:
a verdict in stars first, the loudest grievance next, the
quieter ones after it, and a closing judgement that reframes
everything before it as a single pattern of behaviour.

## Running it

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

Running `main.py` prints the entry and writes it to
`/output/entry.txt`, after checking that the review stays on
one line within the character limit and that its star rating,
its named grievances and its closing line are all intact.

## License

MIT licensed.

*Filed from the back pocket, between one purchase and the next.*
