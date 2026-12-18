# Add-on test results: volume, wave position, Fibonacci and top-down trend

Tested 18 December 2026 on five years of daily prices (20 Dec 2021 to 16 Dec 2026), 127 listings, after costs (0.3% US, 1.0% crypto). Each add-on was applied as a filter to an existing bot's own trades and compared with random thinning of the same trades (2,000 draws). H1 and H2 are the first and second halves of the window. Scripts and full logs are in `research_notes/Elliott wave Fibonacci and volume/tests/`.

## What worked

| Add-on | Bot | With add-on | Without | Chance (p) | Holds in both halves and across settings? |
|---|---|---|---|---|---|
| Heavy signal week (volume at least 1.5x the 10-week average) | Weekly oversold turn-up | +8.60% a trade, 89% wins (53 trades) | +4.09% (338) | 0.004 | Yes. Same at 1.25x, 1.75x, 2.0x and against a 26-week average. Almost all of the gain comes when the wider market is in a downtrend (+15.28% against +5.98%); no gain when the market trend is up (+2.63% both). |
| First up-leg of a new advance (weekly swings) | 12-month momentum, patient | +19.55% (34 trades) | +3.24% (126) | 0.004 | Yes, both halves and both swing settings. |
| First up-leg of a new advance | 6-month momentum, patient | +11.82% (56) | +3.85% (152) | 0.045 | Yes, both halves and both swing settings. |
| Monthly or weekly trend up | ETF trend, 100-day | +2.96% (109) | +0.51% (134) | 0.045 | Yes, both halves. |
| Monthly or weekly trend up | ETF trend, ensemble | +2.77% (104) | +0.58% (131) | 0.068 | Yes, both halves. |
| Monthly trend up | Weekly new-high trend | +4.20% (488) | -0.43% (43) | n/a | Yes. Removes few trades, but the removed ones lose. |
| Share's own monthly and weekly trend not both up | Share dips with economy check | +0.73% (218) | +0.10% (1,733) | 0.011 | Yes, both halves. Still small per trade. |

## What did not work

- **Fibonacci 38.2-61.8% pullback zone.** Not the best depth bucket on either dip bot, and the result flips sign with the swing setting.
- **Heavy volume on a daily dip.** No gain on either daily dip bot (+0.03% against +0.20%; +0.25% against +0.24%).
- **Quiet half-year before a new high.** +7.09% against +2.21% at 26 weeks, but the gain vanishes at 13 and 39 weeks. Not stable.
- **Breakout-week volume on the new-high bot.** +5.57% against +3.30%, p=0.23, weaker in the second half.
- **A-B-C correction count on the oversold bot.** One down-leg +4.80%, two +4.72%. No difference.
- **Monthly close at a 12-month high for momentum bots.** Worse in all three.
- **Crypto volume and trend checks.** 55-65 trades each; results flip between halves.
- **Wave 3 breakout bot.** +2.18% a trade against +1.22% for its no-count twin, but among the twin's own trades the counted ones were no better (p=0.57). The gain comes from the longer hold, not the wave count. The stop at the wave 1 start did best (+3.32%, 59% wins).

## Limits

- About 60 buckets were tested, so two or three results at p below 0.05 are expected by luck alone. The heavy-week and first-up-leg results are the ones that survive changed settings.
- One five-year window. Anything built goes on probation with a twin.
- The "tired fifth wave" exit and hourly, 30-minute and 5-minute charts were not tested (no intraday price feed).
- Volume for US listings came from Yahoo; eight shares have spin-off price differences against the cached closes, which does not affect volume ratios.
