[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b112-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b112-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

# The World in Numbers — 25 November 2026

One-page front page summing up world news on **Wednesday 25 November 2026**:
**50 stories across 10 regions** — 3 heroes, 10 cards, 37 ALSO items.

## The numbers angle

A strip of the day's six biggest numbers leads the page — Kospi **−6.16%**,
China tariff **20%**, **76** freed in Cartagena, **31** killed in Cairo,
**9,500** lbs blasted in Iowa, **$740m** for the Solomons — and every hero
and card carries its own big-number badge, drawn fully inside its scene.

## Heroes

1. **Trump hits 14 partners with new tariffs** — China 20%, EU 15%, Vietnam 20%.
2. **Kospi crashes 6.16% in AI chip selloff** — Samsung −9.87%, SK Hynix −11.05%.
3. **Shenzhou-24 docks with first foreign crew** — Pakistani pilot Zeeshan Ali
   boards Tiangong, a first for China.

Each hero has a one-line WHY IT MATTERS. Every hero, card and ALSO item
carries a HOW SURE letter: **C** = confirmed (official sources),
**R** = reported, **CL** = claimed (single source).

## Also on the page

- DATE CHECK (two lines) and a numbered world map with 13 pins
  (Washington, Seoul, Jiuquan, Gaza, Cairo, Cartagena, Honiara, Iowa,
  Madrid, New York, Bogor, Damazin, Beijing).
- Region bar totalling 50 stories; UTC timeline with six milestones.
- Cards include the Bogor gold-mine flood (9 dead, 17 trapped), the Cairo
  fuel-tanker fire (31 dead), the Cartagena rescue (76 freed), the
  Australia–Solomons $740m pact, the Iowa lead-azide blast (9,500 lbs),
  Abrego Garcia landing in Spain, the delayed 100th Macy's parade, US Q3
  GDP +4.3%, and the reported Sudan drone strikes (19 dead).

All figures were verified for 25 November 2026 from Reuters, AP, BBC, CNN,
Xinhua, the Korea Exchange and pm.gov.au. Nothing dated 24 November is
presented as a 25 November event.

## Build

```sh
python3 gen.py      # renders entry.png (1024x1024, Pillow, build time only)
python3 main.py     # stdlib-only: copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`main.py` uses only `os` and `shutil` — no Pillow, no numpy — so it runs in
the grader's stdlib-only environment. Verified with a stdlib venv (no
Pillow installed, different working directory, empty output directory,
read-only repo copy): exit 0 and the output hash matches `entry.png`
(`0a3536fd0a75fd41e9052123997a37a2ef94260e6253e846fa5c12cc32aeb03b`).
