# Rule set test results

Test of the 12 rule sets from "Master trader methods for bots" on five years of prices (20 Dec 2021 to 16 Dec 2026). Paper research only.

## Verdict

- **The long-hold oversold rule (L1) works and is the engine.** Run alone with ten 10% slots it made about 11.7% a year on the 10,000, against 8.9% for holding SPY and 8.6% for random twins. Its worst fall was about 19%, against 25% for SPY.
- **The quick trades do not produce a steady income at 0.3% costs.** As designed, the short-term book lost 2.7% a year. Two quick rules are worth keeping (index RSI(2) and deep oversold stocks); together they made about 3% a year using a quarter of the account.
- **Best split tested:** long-hold 70%, quick trades 30%. It made about 9.4% a year (about 0.8% a month on average) with a worst fall of about 16%, and 62% of months were positive. Its random twin made 5.5%; one twin account in twenty did as well.
- **All long-hold rules with no quick trades made more (about 12.1% a year) but fell further (about 19%).**

## How it was tested

- 127 listings: 100 large US stocks, 24 funds, 3 coins. Daily prices from 2017, so every indicator is warmed up before the test starts.
- A signal on a bar's close buys at the next bar's open. Costs are 0.3% a round trip for US listings and 1.0% for coins.
- Each rule has random twins: random listings bought on the same days (or random days for the fund-only rules) and sold by the same exit rule. A rule only counts if it beats its twins.
- Accounts start at 10,000. Idle cash earns nothing. Where more signals arrive than there are slots, the order is shuffled and the result is the median of 20 to 40 runs.

## Per-trade results

| Rule | Trades | Wins | Avg per trade (net) | Random twin, same days | Days held | Beats twin? |
|---|---|---|---|---|---|---|
| L1 oversold turn-up, no stop | 391 | 77% | +4.70% | +2.99% | 71 | Yes, in both halves |
| L1 with a 3-ATR stop | 426 | 74% | +3.91% | +2.06% | 63 | Yes, but worse than no stop |
| L1 selling only when overbought | 370 | 69% | +6.32% | +3.83% | 128 | Yes, but ties money up longer |
| L2 pullback in uptrend | 684 | 30% | +1.54% | +0.83% | 49 | Barely |
| L3 index panic (VIX 30) | 10 | 70% | +12.54% | +3.83% (random days) | 127 | Yes, on five episodes only |
| L4 weekly new-high trend | 531 | 38% | +3.82% | +2.06% | 135 | Probably (1 twin in 10 matches) |
| L5 crypto trend, 20/30/60-day | 129 / 80 / 44 | 33–43% | +2.1% / +6.2% / +7.1% | about 0% to +1.9% (random days) | 14–41 | Yes in 2022–24, flat since mid-2024 |
| L6 crypto 200-week probe | 7 | 71% | +26.8% | +3.9% (random days) | 109 | Too few trades to say |
| S1 index RSI(2) below 5 | 63 | 65% | +0.49% | −0.20% (random days) | 4 | Yes |
| S2 Double 7s / cumulative RSI | 182 / 121 | 64% | +0.13% / +0.14% | −0.08% | 5 | Marginal |
| S3 sector RSI(5) | 305 | 57% | −0.19% | −0.29% | 7 | No |
| S4 loser basket, worst 10 | 2,359 | 56% | −0.11% | −0.10% | 3 | No |
| S5 deep oversold stocks | 953 | 61% | +0.24% | +0.05% | 7 | Yes |
| S6 failed breakdown | 1,269 | 49% | +0.10% | −0.04% | 5 | Marginal, faded in the second half |

Before costs the quick rules earn +0.1% to +0.8% a trade, so the 0.3% cost takes most or all of it.

## Account results on 10,000

| Account | Return a year | Worst fall | Months up | Invested on average |
|---|---|---|---|---|
| Hold SPY | +8.9% | −25.4% | 59% | 100% |
| Hold 60% SPY, 40% cash | +5.7% | −15.5% | 59% | 60% |
| L1 alone, ten 10% slots | +11.7% (9.3 to 14.2) | −19% | 59% | 61% |
| L1 random twins, same weeks | +8.6% (3.2 to 13.0) | −18% | | |
| L1 with the report's 40% cap | +5.2% | −9.5% | 62% | 32% |
| All long-hold rules, no quick trades | +12.1% (10.2 to 15.1) | −19% | | |
| Long-hold 80% / quick 20% | +11.1% (8.3 to 13.8) | −16% | | |
| **Long-hold 70% / quick 30%** | **+9.4% (6.5 to 12.0)** | **−16%** | **62%** | **75%** |
| Its random twins | +5.5% (1.2 to 9.4) | −19% | | |
| Short-term book as designed (all six) | −2.7% | −14% | 48% | 27% |
| Index RSI(2) at 30% + deep oversold, alone | +3.2% | −9% | 59% | 26% |

Ranges in brackets are the 5th to 95th percentile across shuffled runs.

The 70/30 split by year (median run): 2022 −10%, 2023 +23%, 2024 +20%, 2025 +17%, 2026 0%. SPY: −19%, +24%, +23%, +16%, +2%.

Profit by rule in that run: L1 +3,984; index RSI(2) +538; new-high trend +433; index panic +412; deep oversold +263; crypto trend +89; crypto probe +64.

## What the refinements did

- **No stop on oversold buys:** helped. The 3-ATR stop cut L1 from 11.7% to 9.4% a year.
- **Selling by regime (mean first in a downtrend, overbought in an uptrend):** helped at account level (11.7% against 9.8% for overbought-only), because money is recycled faster.
- **Elder "red bar" skip:** made no difference.
- **Order of picking when signals cluster:** made no detectable difference. Lowest volatility first, deepest oversold first, funds first and above-the-200-week first all landed inside the range of random ordering (4.1% to 7.0% at the 40% cap).
- **The 40% family cap:** halved the return and the fall. It is a risk dial, not an edge.
- **New-high trend with four slots:** results depended on which four signals filled the slots (−0.6% to +4.8% a year). Eight smaller slots narrowed that to +1.7% to +3.4%.
- **Monthly 200-day trend filter on SPY:** hurt in this period. It flipped 14 times and made 9% in total against 53% for holding.
- **Idle cash parked in SPY:** no gain in return (12.6% against 13.2% in the single run tested) and a deeper fall (21.5% against 16.6%).
- **Lower costs:** at 0.1% a round trip the 70/30 split rises to about 10.6% a year, and the two quick rules alone to 6.4%.
- **Trading at the close instead of the next open:** raised quick-rule win rates by 3 to 13 points but changed the average trade by 0.1% or less.

## Limits

- The stock list is today's large companies, which flatters every buy-the-dip rule. The twins share that bias, so the gap to the twins is the fairer number.
- One five-year window with fast recoveries. A long bear market would be harder on oversold buying.
- About 29 rule variants and 45 account set-ups were tried. The quick-rule choice (keep S1 and S5) was made on this same data, so their 3% a year is likely overstated.
- L3 and L6 rest on five and seven trades.
- "Quality" was not tested with profit or debt data; large size was the only stand-in.
- The news veto could not be tested on history.

Scripts and logs: `research_notes/Master trader methods for bots/tests/`.
