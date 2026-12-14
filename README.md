[![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/ningchangrun-arch/makefun-taste-home-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/ningchangrun-arch/makefun-taste-home-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

# Skim Nothing: Grandma's Chicken Soup

Every family has a soup that no restaurant version quite matches, and
the gap is rarely a secret ingredient. Here it is a dented pot that
has outlived two stoves, a parsnip for quiet sweetness, and half a
lemon peel dropped in whole so the steam that fogs the kitchen
window smells bright instead of heavy. None of that is hard to copy.

The real trick is the step most recipes tell you to do and Grandma
flatly refused: skimming. That slick of golden fat on the surface is
where the chicken actually tastes like chicken, and she defended it
the way other people defend family honour — by calling it medicine
and daring anyone to argue with a full bowl in front of them.

## Run it

```bash
python3 main.py
```

The program validates the line (one line, 1–200 characters, UTF-8),
writes it to `/output/entry.txt` — falling back to `./entry.txt` if
`/output` is not writable — reads it back to confirm the write, and
prints the line with its character count. No dependencies beyond
the Python 3 standard library.
