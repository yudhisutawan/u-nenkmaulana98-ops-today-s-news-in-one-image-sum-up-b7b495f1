# Today's News in One Image: Sunday, 6 December 2026

[![Competition](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/yudhisutawan/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/yudhisutawan/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A one-image front page summing up the world's news of **Sunday, 6 December
2026** — 55 stories, every one of them first reported that day, each naming
its source and the date on the page: five tankers ablaze in the Strait of
Hormuz, the first US military execution in 65 years (Fort Hood firing
squad), eight killed as militants storm the Reko Diq mine, floods swamping
Gaza's tent camps, the MI6 chief's warning of "catastrophic" AI risks, the
Fujian tunnel fire, the escaped Vandalur tiger, the SpaceX NROL-132
launch, a US F-16 down near Hormuz, the Beirut clashes, and 45 more
sourced briefs across the world, tech, markets and sport.

## How it works

`main.py` (Python 3.13, standard library only) copies the bundled `entry.png`
(1024×1024, under 1 MiB) to `/output/entry.png`. No network, fully
deterministic — both runs write identical bytes. The image itself was drawn
by `draw.py` (build-time only) from 55 stories verified against reporting
first published on 6 December 2026 (Al Jazeera, AP, CNN, Reuters, The Hindu,
The Times, PTI, Anadolu, and more). See `CANDIDATES.md` for the 3-candidate
tournament the broadsheet won 2–0.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -S -P main.py
```

## Design notes

The page is a 1024×1024 broadsheet, "THE DAILY SPECTRUM": a masthead with
the title and the dateline "Sunday, 6 December 2026", one large lead story
(the Hormuz tankers, with a drawn scene of the burning ships), three feature
stories, six more cards, and a dense "THE DAY IN BRIEFS" section of 45
one-line briefs — 55 stories in total, each with its source and the date
6 December 2026 printed on the page.

Stories were chosen for global spread and consequence, not for clicks.
Each story was verified against reporting first published on 6 December
2026; nothing was invented, back-dated, or carried over from an earlier
news cycle. Hermes' candidate concepts were checked story by story and
the unverifiable ones (DRC/FRN advance on Uvira, Ladakh turnout, Gunma
bear attacks, the FCRA clash, Araghchi's GCC talks) were dropped.

## License

MIT — see [LICENSE](LICENSE).
