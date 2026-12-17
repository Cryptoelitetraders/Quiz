# Older bot retirement test

Five-year replay (20 Dec 2021 to 16 Dec 2026) of the 43 older rule bots, using the live bot code: the same signal, entry range, stop, target and time limit the nightly run uses. Costs are 0.3% a round trip for US listings and 1.0% for coins. Paper research only.

## Verdict

- **Weekly losers: retire all.** 12,006 trades averaged +0.03% each after costs. They beat random picks by about 0.1% a trade, but that is not enough to make money.
- **Dip buyers: keep only "Share dips · economy check".** It averaged +0.17% a trade, positive in both halves, against −0.16% for random shares on the same days. The plain share version made nothing and both ETF versions lost.
- **ETF trend switch: no edge as a family.** +1.15% a trade against +1.07% for a random ETF on the same day. More than half the trades ended at the stop. Only the 100-day cross and the ensemble, both with steady exits, beat both kinds of twin.
- **Crypto daily trend: an edge in the first half only.** +8.7% a trade before mid-2024 and +0.8% since. Four bots beat both twins and were positive in both halves.
- **Stock momentum: the patient exits work, the steady exits do not.** The patient 12-month and 6-month bots made about +6% a trade against +3.2% to +3.7% for random shares bought the same day. With steady exits half the trades hit the stop. "Near 52-week high" lost to random picks in every version.

## How it was tested

- Each day a bot saw only prices up to that day's close. Calls were scored by the live scoring code.
- Each call has two kinds of random twin, 40 draws each: a random listing from the same list on the same day, and the same listing on a random day. The twins use the bot's own stop, target and time limit.
- "p" is the share of 40 twin sets that did at least as well as the bot. Low is good.
- The news-check bots cannot be replayed (no headline history), so each follows its parent's result.

## Results by bot

| Bot | Trades | Wins | Avg net | First half | Second half | Twin, same day (p) | Twin, random day (p) | Verdict |
|---|---|---|---|---|---|---|---|---|
| etf-trend-50d-steady | 291 | 38% | +0.44% | -0.62% | +1.88% | +0.74% (0.70) | +0.45% (0.57) | Retire |
| etf-trend-100d-steady | 243 | 42% | +1.61% | +0.75% | +2.69% | +1.17% (0.20) | +0.37% (0.03) | Keep |
| etf-trend-200d-steady | 185 | 42% | +1.08% | -0.10% | +2.56% | +0.98% (0.45) | +0.25% (0.07) | Retire |
| etf-trend-ensemble-steady | 235 | 43% | +1.55% | +0.86% | +2.36% | +1.02% (0.23) | +0.55% (0.07) | Keep |
| etf-trend-10m-steady | 265 | 36% | +0.48% | -0.40% | +1.43% | +0.38% (0.47) | +0.65% (0.65) | Retire |
| crypto-trend-high20-steady | 65 | 43% | +6.30% | +4.71% | +8.52% | +4.31% (0.12) | +2.58% (0.17) | Keep |
| crypto-trend-high50-steady | 59 | 44% | +5.67% | +7.52% | +3.62% | +3.67% (0.10) | +3.78% (0.30) | Keep |
| crypto-trend-high100-steady | 33 | 42% | +6.32% | +13.83% | -2.69% | +7.26% (0.68) | +2.71% (0.23) | Retire |
| crypto-trend-high200-steady | 27 | 44% | +7.03% | +14.56% | -3.92% | +10.08% (0.78) | +0.94% (0.10) | Retire |
| crypto-trend-20d-steady | 75 | 37% | +0.53% | +3.34% | -2.36% | +1.31% (0.65) | +3.46% (0.72) | Retire |
| crypto-trend-50d-steady | 55 | 40% | +4.69% | +4.05% | +5.51% | +1.38% (0.03) | +3.00% (0.33) | Keep |
| crypto-trend-100d-steady | 48 | 42% | -0.88% | -4.69% | +4.02% | +0.55% (0.78) | +2.84% (0.72) | Retire |
| stock-momentum-m12-steady | 232 | 41% | +2.22% | +1.36% | +3.12% | +1.94% (0.38) | +4.52% (0.97) | Retire |
| stock-momentum-m6-steady | 280 | 40% | +1.76% | +1.29% | +2.20% | +1.87% (0.57) | +3.63% (0.93) | Retire |
| stock-momentum-high52-steady | 350 | 39% | +0.84% | +1.12% | +0.59% | +1.74% (0.88) | +2.45% (0.95) | Retire |
| stock-momentum-m12trend-steady | 232 | 41% | +2.03% | +1.50% | +2.59% | +1.94% (0.50) | +4.72% (0.95) | Retire |
| etf-trend-50d-patient | 214 | 43% | +0.51% | -0.01% | +1.20% | +0.50% (0.40) | +1.59% (0.88) | Retire |
| etf-trend-100d-patient | 183 | 44% | +1.50% | +0.70% | +2.52% | +1.88% (0.70) | +1.75% (0.55) | Retire |
| etf-trend-200d-patient | 139 | 46% | +1.64% | -0.01% | +4.09% | +2.15% (0.65) | +1.24% (0.28) | Retire |
| etf-trend-ensemble-patient | 178 | 43% | +1.74% | +0.94% | +2.71% | +1.25% (0.23) | +1.45% (0.40) | Retire |
| etf-trend-10m-patient | 185 | 43% | +1.65% | +0.97% | +2.42% | +1.51% (0.35) | +2.06% (0.65) | Retire |
| crypto-trend-high20-patient | 46 | 43% | +8.12% | +9.34% | +6.55% | +8.15% (0.53) | +3.42% (0.30) | Retire |
| crypto-trend-high50-patient | 39 | 41% | +8.08% | +18.53% | -2.92% | +8.01% (0.50) | +4.46% (0.28) | Retire |
| crypto-trend-high100-patient | 21 | 52% | +17.97% | +38.44% | -4.54% | +13.52% (0.12) | +5.91% (0.12) | Retire |
| crypto-trend-high200-patient | 20 | 45% | +11.79% | +40.89% | -17.31% | +8.71% (0.20) | +4.54% (0.23) | Retire |
| crypto-trend-20d-patient | 50 | 38% | -0.03% | +3.58% | -3.37% | +0.92% (0.55) | +2.77% (0.75) | Retire |
| crypto-trend-50d-patient | 39 | 41% | +7.52% | +14.03% | +1.34% | +3.20% (0.05) | +3.05% (0.30) | Keep |
| crypto-trend-100d-patient | 35 | 34% | +2.97% | +2.09% | +4.01% | +0.93% (0.25) | +2.93% (0.53) | Retire |
| stock-momentum-m12-patient | 161 | 50% | +6.46% | +3.16% | +10.44% | +3.24% (0.00) | +10.53% (0.95) | Keep |
| stock-momentum-m6-patient | 209 | 53% | +6.03% | +4.52% | +7.59% | +3.71% (0.07) | +7.92% (0.82) | Keep |
| stock-momentum-high52-patient | 294 | 43% | +2.61% | +3.92% | +1.26% | +3.67% (0.78) | +5.07% (0.97) | Retire |
| stock-momentum-m12trend-patient | 165 | 47% | +5.59% | +3.36% | +8.25% | +3.66% (0.12) | +9.98% (0.97) | Keep |
| stock-momentum-m12-macro-steady | 232 | 41% | +2.45% | +0.41% | +4.87% | +1.36% (0.15) | +4.44% (0.97) | Retire |
| stock-momentum-m6-macro-steady | 269 | 40% | +1.84% | +0.01% | +3.71% | +1.49% (0.42) | +3.88% (0.95) | Retire |
| stock-momentum-high52-macro-steady | 346 | 39% | +0.65% | +0.66% | +0.63% | +1.47% (0.88) | +2.50% (1.00) | Retire |
| stock-momentum-m12trend-macro-steady | 231 | 41% | +2.51% | +0.82% | +4.47% | +1.51% (0.17) | +4.74% (0.95) | Retire |
| fast-reversal-mon | 2238 | 50% | -0.08% | -0.08% | -0.08% | -0.08% (0.50) | -0.11% (0.40) | Retire |
| fast-reversal-tue | 2483 | 50% | -0.01% | -0.10% | +0.09% | -0.12% (0.10) | -0.10% (0.12) | Retire |
| fast-reversal-wed | 2451 | 51% | +0.16% | -0.06% | +0.38% | -0.15% (0.00) | -0.09% (0.00) | Retire |
| fast-reversal-thu | 2424 | 49% | +0.04% | -0.02% | +0.09% | -0.12% (0.00) | -0.09% (0.07) | Retire |
| fast-reversal-fri | 2410 | 50% | +0.04% | +0.07% | +0.01% | -0.06% (0.15) | -0.09% (0.05) | Retire |
| fast-dip-stock | 3084 | 50% | -0.01% | -0.13% | +0.09% | -0.12% (0.12) | -0.10% (0.07) | Retire |
| fast-dip-stock-macro | 1952 | 51% | +0.17% | +0.09% | +0.22% | -0.16% (0.00) | -0.10% (0.00) | Keep |
| fast-dip-etf | 835 | 48% | -0.20% | -0.40% | -0.07% | -0.23% (0.30) | -0.16% (0.70) | Retire |
| fast-dip-etf-macro | 508 | 49% | -0.02% | -0.10% | +0.02% | -0.22% (0.00) | -0.16% (0.23) | Retire |

## Results by family

| Family | Trades | Wins | Avg net | First half | Second half | Twin, same day (p) | Twin, random day (p) | Days held |
|---|---|---|---|---|---|---|---|---|
| etf-trend | 2118 | 41% | +1.15% | +0.25% | +2.27% | +1.07% (0.35) | +0.96% (0.23) | 124 |
| crypto-trend | 612 | 41% | +5.06% | +8.71% | +0.84% | +4.19% (0.03) | +3.21% (0.07) | 67 |
| stock-momentum | 3001 | 42% | +2.54% | +1.71% | +3.42% | +2.19% (0.10) | +4.82% (1.00) | 91 |
| fast-reversal | 12006 | 50% | +0.03% | -0.04% | +0.10% | -0.11% (0.00) | -0.09% (0.00) | 5 |
| fast-dip | 6379 | 50% | +0.02% | -0.09% | +0.10% | -0.16% (0.00) | -0.11% (0.00) | 5 |

## Keep rule

A bot is kept if it beat both twins on average and made money in both halves. Stock momentum is judged on the same-day twin only: its random-day twin buys shares already known to have become top performers, which flatters the twin.

## Limits

- 43 bots were tested, so two or three would look good at p below 0.05 by luck alone. The kept bots are on probation, not proven.
- The stock list is today's large companies, which flatters every rule and its twins alike.
- One five-year window.

Script and log: `research_notes/Master trader methods for bots/tests/retire/`.
