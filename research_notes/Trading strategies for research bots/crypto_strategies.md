# Crypto trading strategies for spot, long-only BTC, ETH and SOL on Coinbase (hourly and daily bars): published evidence, costs and realistic expectations

Research date: 16 Dec 2026. Scope: BTC-USD, ETH-USD and SOL-USD traded spot, long-only (paper buys), on Coinbase, using hourly and daily bars. Many sources below were read only through abstracts, search summaries or secondary write-ups, and this is flagged item by item. "Backtest" means in-sample or simulated results. "OOS" means out-of-sample or post-publication re-runs. "Live" means real fund or track-record results; almost none of those were found.

Overall finding: the credible, repeatable edge in this universe is **slow trend following on daily bars**: moving averages of roughly 20 to 100 days, Donchian or channel breakouts with 20 to 360-day lookbacks, and ensembles of lookbacks, often combined with volatility scaling. Its main reliable benefit is **much smaller drawdowns at roughly buy-and-hold-like risk-adjusted returns**, not a higher return than holding. In 2023 to 2026 re-runs net of costs, no trend rule beat buy-and-hold BTC by more than its standard error. Hourly and intraday rules, seasonality, fast mean reversion and machine-learning signals mostly fail after realistic costs. That matters even more at Coinbase retail fee tiers, where a round trip costs about 0.5% to 2.4% depending on tier, region and maker or taker.

---

## 1. Time-series momentum and trend following (Liu & Tsyvinski 2021; Liu, Tsyvinski & Wu 2022; moving-average rules on BTC; recent 2022–2026 studies)

### Takeaway
The academic foundations (Liu & Tsyvinski, RFS 2021; Liu, Tsyvinski & Wu, JF 2022) show strong **time-series momentum at 1 to 4 week horizons** and a cross-sectional momentum factor. Simple daily trend rules on BTC (SMA of about 20 to 50 days, 10/40-day crossovers, Donchian ensembles) reach full-sample Sharpe of about 1.0 to 1.6 versus about 1.0 to 1.2 for buy-and-hold, and cut maximum drawdown from about -75%/-86% to about -17%/-44%. Independent 2023 to Oct 2026 re-runs net of costs show **Sharpe of about 0.75 to 1.26 versus 1.14 for holding BTC**. The edge is mainly drawdown protection; extra return is statistically unproven.

### Cited Findings
**Foundational academic evidence (in-sample, 2018-era data)**
- Liu & Tsyvinski, "Risks and Returns of Cryptocurrency" (NBER WP 24877, 2018; *Review of Financial Studies* 34(6):2689–2727, 2021) find "a strong time-series momentum effect" and that investor-attention proxies forecast returns. The momentum effect is weaker for Ethereum than for Bitcoin and Ripple. — [NBER](https://nber.org/papers/w24877); [RePEc RFS listing](https://econpapers.repec.org/RePEc:oup:rfinst:v:34:y:2021:i:6:p:2689-2727.)
- Magnitude, per the authors' VoxEU column: for weekly BTC returns, a one-standard-deviation increase in the current week's return is associated with a **3.16% higher return over the next week**. A one-SD increase in weekly Google searches is associated with a **1.84% higher next-week return**. — [CEPR/VoxEU column](https://cepr.org/voxeu/columns/risks-and-returns-cryptocurrencies)
- Liu, Tsyvinski & Wu, "Common Risk Factors in Cryptocurrency" (*Journal of Finance* 77(2):1133–1177, 2022; NBER WP 25882, 2019) find that three factors (crypto market CMKT, size CSMB and momentum CMOM) capture the cross-section. They built crypto versions of 25 equity factors, sorted coins into weekly quintiles, and found **9 of 25** long-short strategies significant. — [EconPapers JF listing](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177); [NBER PDF](https://www.nber.org/papers/w25882.pdf); [Cowles copy](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)

**Moving-average rules on BTC (hourly and daily bars)**
- Rozario, Holt, West & Ng (2020), "A Decade of Evidence of Trend Following Investing in Cryptocurrencies" (arXiv 2009.12155). Data: Bitstamp BTCUSD spot, 13 Sep 2011 to 12 Dec 2019, resampled hourly. They searched crossover windows of 1 to 1,000 hours with **negligible fees, spread and slippage assumed**. The best full-period results were SMA 141/781 hours (Sharpe 1.09), EMA 721/951 hours (Sharpe 1.35) and DEMA 791/981 hours (Sharpe 1.32). The optimal short window was "generally above 200 hrs". Simple SMAs of about **10 and 40 days** "consistently perform well, with a slight dropoff in more recent times", with Sharpe consistently 0.5 to 1.5 and only one losing year. Key practitioner note: "the notable **absence of profitable intra-day trend following strategies** for BTCUSD spot". Parameters optimised on year Y and tested on year Y+1 gave "no predictable and attractive Sharpe ratios" (Sharpe below 1, some negative, in the 2015–2018 slices). The headline 255% annualised walk-forward return (73,700% cumulative) is frictionless and covers the 2011–2019 hyper-growth period. — [arXiv 2009.12155](https://arxiv.org/pdf/2009.12155)
- "Applying Simple Trend Following Rules to Cryptocurrencies" (Aug 2024): hold BTC when price is above its prior-day 20-day SMA, otherwise cash. **Gross Sharpe 1.68.** No net-of-cost or drawdown figures were visible in the summary. — [CXO Advisory summary](https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/)
- A third-party backtest of a 20/100-day MA "after Liu & Tsyvinski 2021" on BTC gives a full-record Sharpe of **1.06 versus 1.02** for its benchmark, with a **max drawdown of -70.22%**, so a crossover alone did not prevent deep drawdowns in that implementation. — [finzdata backtest page](https://data.finzdata.com/s/bitcoin-trend-20-100-moving-average-after-liu-tsyvinski-2021-84ec71)

**Donchian / ensemble trend (2025 paper)**
- Zarattini, Pagani & Barbon, "Catching Crypto Trends: A Tactical Approach for Bitcoin and Altcoins" (SSRN 5209907; Swiss Finance Institute RP 25-80; Apr 2025, revised Oct 2025). Data: survivorship-bias-free OHLCV for 21,616 crypto assets, Jan 2010 to mid-Mar 2025. The rules are **long-only**:
  - Entry when the daily close exceeds the maximum close over each lookback (5, 10, 20, 30, 60, 90, 150, 250 and 360 days).
  - Exit on a trailing stop at the higher of the prior stop and the midpoint of the max/min closes.
  - Each position is sized to 25% annualised volatility using a 90-day standard deviation, with leverage capped at 200%.
  - All lookbacks are equal-weighted and rebalanced daily.
  - Cost scenarios: 0.10%, 0.25% and 0.50%.
  — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/); [RePEc](https://ideas.repec.org/p/chf/rpseri/rp2580.html)
- Headline results for a top-20 rotation net of fees: **Sharpe above 1.5 and annualised alpha of 10.8% versus BTC**. A secondary summary cites an **18% net CAGR** from Jan 2015 to mid-Mar 2025. Skipping rebalances below a 20% threshold recovers about 1%/year at 50 bp costs. Volatility targeting "cuts exposure in fast rallies such as late 2020". — [Concretum summary](https://concretumgroup.com/catching-crypto-trends-a-tactical-approach-for-bitcoin-and-altcoins/); [search summary of abarbon.com / quantifiedstrategies](https://abarbon.com/papers/catching-crypto-trends)

**Independent OOS re-runs (most relevant for 2022–2026)**
- A practitioner re-run of 21 published crypto results (DEV Community, 2026; Bybit perpetuals, BTC/ETH plus 43 coins). Costs: taker 0.055% plus 0.05% slippage per side (about 21 bp round trip), plus funding. The transfer test ran 1 Jan 2023 to 8 Oct 2026 (3.8 years; Sharpe standard error about ±0.51):
  - **BTC Donchian ensemble (Zarattini):** claimed Sharpe 1.56; re-run on the paper's setup 1.33 ±0.37; 2023–2026 net **0.75 ±0.51 versus 1.14 for holding BTC**; max drawdown **-17% versus -53%**; 2022 return **-10% versus -64%**; average net exposure about 22%.
  - **Top-20 Donchian rotation:** claimed 1.57; re-run 1.11; 2023–2026 net **0.89 versus 0.69** for an equal-weight coin basket; drawdown -11% versus -75%; 2022 return -2.5% versus -64%.
  - **50-day MA on BTC (from a Grayscale note):** claimed Sharpe 1.9; re-run 1.35 ±0.41; 2023–2026 net **1.26 ±0.50 versus 1.14 for holding**; max drawdown **-29% versus -53%**; 2022 return **-50% versus -64%**. Funding cut its Sharpe from 1.42 to 1.26.
  - **5 to 100-day averages (Detzel et al.):** claimed Sharpe 2.2 to 2.6; 2023–2026 re-run 0.37 to 1.26.
  - **ETH 65-day rule:** +0.27 Sharpe over holding, but with a standard error of ±0.39.
  - The author's verdict: "**None exceeded its standard error.**" "Slow rules' main benefit was shallower drawdowns, not higher return."
  — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)
- "Robust Edge or Backtest Illusion? Out-of-Sample Evidence on Trend-Following Strategies for Bitcoin" (Enigma in Economics journal; full text returned 404, so these numbers come from the search-engine abstract summary):
  - A volatility-targeted ensemble reached a full-sample **Sharpe of 1.57 versus 1.21 for buy-and-hold**, and roughly halved max drawdown (**-44% versus -86%**).
  - It reportedly stayed superior in an untouched **2022–2026 holdout**.
  - A different, more complex strategy "collapsed out of sample" to about 0.8% annualised (Sharpe about 0.55).
  — [Enigma paper link](https://enigma.or.id/index.php/economy/article/download/133/208/)
- Karassavidis (SSRN 5821842), "Quantitative Evaluation of Volatility-Adaptive Trend-Following Models in Cryptocurrency Markets": Sharpe of about **1.54** for a multi-indicator, volatility-adaptive BTC model over 2020–2025 (from the search summary only; this is a backtest). — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5821842)
- A practitioner write-up reports that the trend signal added only about **0.05 Sharpe and about 2 points of drawdown on top of volatility scaling alone**. This implies much of the "trend" drawdown benefit comes from volatility management. The figure comes from the search summary and was not verified by a full fetch. — [Summitward](https://summitward.com/learn/crypto-trend-following)

### Inferences
- For the scanner bots, the evidence supports **daily-bar trend and breakout setups** with lookbacks of about 20 to 100 days (or an ensemble of 10 to 360 days) as the core long-only signal. The 2022 results show these rules stay mostly in cash in bear markets: -2% to -10% for Donchian versus -64% for holding. That is useful for a long-only "call" bot, which should simply issue no buy calls when the trend is down.
- Published Sharpe ratios shrink by roughly 25% to 50% from claimed results to independent re-runs (for example 1.56 to 0.75, 1.9 to 1.26, and 2.2–2.6 to 0.37–1.26). Plan for decay, and treat any backtest Sharpe above about 1.5 as suspect.
- Rozario et al.'s optimal windows of more than 200 hours (8+ days), and their finding that intraday trend rules fail, suggest an **hourly breakout bot should be filtered by a daily trend regime**. For example, only take hourly long breakouts when BTC is above its 20 to 50-day SMA or a 20-day Donchian midpoint.
- ETH momentum is weaker than BTC's (Liu & Tsyvinski). SOL has little peer-reviewed trend evidence; most multi-coin results (top-20 rotations) imply it behaves like a higher-beta altcoin.

### Gaps
- I could not retrieve full texts of Liu & Tsyvinski (2021) or Liu, Tsyvinski & Wu (2022) to quote exact CMOM weekly premia, sample periods or t-stats. A "roughly 3% excess weekly return" fragment from the Cowles copy was garbled and is unverified.
- Grobys et al. on technical trading rules in crypto was not retrieved this session. Its findings (MA-rule profitability for altcoins versus BTC, and decay) need checking before citing.
- No live (real-money, audited) track records of crypto trend funds were found. All numbers above are backtests or independent re-runs.
- The BTC-only CAGR, max drawdown and exposure figures in the Zarattini paper sit behind the SSRN PDF and paywalled summaries. Note also that its 200% leverage cap is not allowed for spot long-only; capping at 100% would lower returns in strong trends.
- No SOL-specific trend study was found.

---

## 2. Breakout/channel strategies on hourly and daily bars; intraday, time-of-day and day-of-week effects (weekends, US open, funding times)

### Takeaway
**Daily** channel breakouts (Donchian 20 to 360 days) are the best-supported breakout form (see section 1). **Short-lookback and intraday breakouts decay sharply**: the 10-day high/low rule fell from about 2.06 to 0.36 net in 2023–2026. Hour-of-day effects (for example BTC strength at 21:00–23:00 UTC) and weekend effects come from **in-sample, frictionless** studies. They are inconsistent across papers and are not tradable at Coinbase retail fees.

### Cited Findings
**Breakouts**
- The 10-day high/low breakout from Padyšák & Vojtko (Quantpedia) claimed a return-to-volatility ratio of 2.06. The re-run matched 2.08 in-sample but gave **0.42 afterwards and 0.36 in 2023–Oct 2026 net of costs**, versus 1.14 for holding BTC. Its trading costs ran about **14.5%/year even at about 21 bp round trip**. — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)
- AdaptiveTrend on 6-hour bars (Bui & Nguyen) claimed Sharpe 2.41. The re-run gave -0.76 on the paper's setup and 0.43 net in 2023–2026. The article cites costs of **33%/year on 1-hour bars**. A triple-barrier ML model on 15-minute bars claimed 2.0 to 2.6 but re-ran at -2.81 even with perfect fills. ML "skill" amounted to **1 to 3 bp per trade against a 21 bp round trip**. — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)
- Concretum (2025) built a **long-short** ensemble of high-frequency (intraday) BTC trend models, volatility-targeted to 20%. From 2018 to 2025 it had a **gross-of-fees Sharpe of about 1.6, versus just under 0.8 for volatility-targeted long-only BTC**. Performance was strongest from about **19:00 New York time on Sunday for roughly 24 hours (Tokyo open, the "Monday Asia Open Effect")**. US Sunday morning was weaker and more mean-reverting. The effect has been much stronger since mid-2020, which the authors link to institutional entry. The authors call this "one plausible explanation" and give no net-of-fee or OOS test. — [Concretum](https://concretumgroup.com/seasonality-in-bitcoin-intraday-trend-trading/)

**Time-of-day**
- Padyšák & Vojtko (Quantpedia, 18 Feb 2022) used Gemini hourly BTC data from about Oct 2015 to Feb 2022:
  - The **22:00 and 23:00 UTC** hours had the largest returns, both statistically significant; 03:00–04:00 UTC were the worst.
  - The strategy "buy 21:00 UTC, sell 23:00 UTC" returned **33% annualised, with 20.93% volatility and max drawdown of -22.45%**.
  - **No fees were included and there was no OOS test**; the hours were chosen on the full sample.
  - On weekends and holidays, the NYSE-hours window (15:00–21:00 UTC) is stronger and more stable. On NYSE-open days, the "overnight" window dominates.
  — [Quantpedia](https://quantpedia.com/are-there-seasonal-intraday-or-overnight-anomalies-in-bitcoin/)
- A later version of the seasonality work reports about **40.64% annualised** for a seasonality strategy (backtest). — [search summary of Quantpedia "The Seasonality of Bitcoin"](https://quantpedia.com/the-seasonality-of-bitcoin/?a=6080)
- A 2024 *Journal of Applied Finance & Banking* paper reports "no substantial evidence to support the existence of a consistent intraday timing effect". — [JAFB 14(4) 2024](https://www.scienpress.com/Upload/JAFB/Vol%2014_4_3.pdf)

**Day-of-week and weekends**
- A 2014–2024 study of Bitcoin's weekend effect finds **no detectable weekend versus weekday gap in average returns**, but lower weekend volatility and volume. — [ResearchGate: Bitcoin's Weekend Effect 2014–2024](https://www.researchgate.net/publication/396418897_Bitcoin's_Weekend_Effect_Returns_Volatility_and_Volume_2014-2024)
- A *Finance Research Letters* study (2019) of time-of-day, day-of-week and month-of-year effects in BTC returns and volume is consistent with a classical day-of-week effect being absent, but significantly lower weekend risk. Attribution comes from the search summary. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1544612319301710)

**US open and liquidity timing**
- Kaiko: slippage on a $100k BTC-USD sell order on Coinbase tends to **rise at the start and end of US market hours** (pre-2025 study). — [Kaiko Research](https://research.kaiko.com/insights/moving-markets-liquidity-and-large-sell-orders)

### Inferences
- The existing **hourly breakout-retest-confirmation bot** has no direct academic support. The closest evidence is negative: intraday trend rules were unprofitable on BTC spot (Rozario et al.), and short-lookback breakouts decayed (10-day high/low, AdaptiveTrend). Its likely value is better entry timing **within** a daily uptrend. Its calls should be scored net of fees, with targets large enough to clear costs (see section 7).
- Time-of-day and weekend signals are better used as **filters or annotations** than as standalone bots. Examples: avoid entries around the US open, when slippage spikes, or flag Sunday-evening (Asia open) breakouts as higher-quality. A two-trade-per-day seasonality strategy would cost more in fees than the 33%/year it claims at any Coinbase retail tier (see section 7).
- Because hourly effects are non-stationary (Concretum says the Asia-open effect strengthened after 2020), any hour-of-day bot needs rolling OOS monitoring.

### Gaps
- No peer-reviewed study was found on **funding-time effects** (00:00/08:00/16:00 UTC perpetual funding timestamps) for spot BTC, ETH or SOL.
- No study was found that tests **breakout-retest-confirmation** patterns specifically on crypto hourly bars.
- No time-of-day studies were found for ETH-USD or SOL-USD on Coinbase specifically. Most use Gemini, Bitstamp or aggregated data.
- The "Bitcoin on Wall Street Time: Natural Experiments on the Institutionalization of a 24/7 Market" paper ([ResearchGate](https://www.researchgate.net/publication/414091987_Bitcoin_on_Wall_Street_Time_Natural_Experiments_on_the_Institutionalization_of_a_247_Market)) looks relevant to post-ETF US-hours effects, but its content was not retrieved.

---

## 3. Mean reversion at short horizons (hourly/daily reversals) versus momentum at longer horizons

### Takeaway
The pattern is roughly **intraday: mixed momentum and reversal that depends on conditions; daily to weekly: reversal in some cross-sections; 1 to 4 weeks and longer: time-series momentum**. Short-horizon reversal and pairs or mean-reversion strategies have **not survived realistic costs** in recent re-runs.

### Cited Findings
- Shen, Urquhart & Wang (2022), "Bitcoin intraday time series momentum": the first half-hour return (defined by volume or trading-time proxies) **positively predicts the last half-hour return**. They attribute this to liquidity provision rather than late-informed trading, and find predictability strongest in the highest-volume or highest-volatility first sessions. — [University of Birmingham record](https://research.birmingham.ac.uk/en/publications/bitcoin-intraday-time-series-momentum/); [ResearchGate](https://www.researchgate.net/publication/355603160_Bitcoin_intraday_time_series_momentum)
- Wen et al. (2022, *North American Journal of Economics and Finance*), "Intraday return predictability in the cryptocurrency markets: Momentum, reversal, or both", find evidence of **both intraday momentum and intraday reversal**. Reversal is concentrated in **high-volume, high-volatility, low-liquidity periods**, and patterns shift around large jumps and FOMC releases. Data for BTC is from 2013–2020. — [ResearchGate](https://www.researchgate.net/publication/361202793_Intraday_return_predictability_in_the_cryptocurrency_markets_momentum_reversal_or_both)
- "On the Performance of Lagged Momentum and Reversal Strategies Across Daytime and Overnight Sessions in Bitcoin and Ethereum": BTC shows **conditional reversal in both sessions**, whereas **ETH combines positive overnight drift with daytime reversal** (from the search summary). — [ResearchGate](https://www.researchgate.net/publication/414070255_On_the_Performance_of_Lagged_Momentum_and_Reversal_Strategies_Across_Daytime_and_Overnight_Sessions_in_Bitcoin_and_Ethereum_Cryptocurrencies)
- Liu & Tsyvinski (2021): at the **weekly** horizon, momentum dominates (a +1 SD weekly return predicts +3.16% the following week for BTC). — [CEPR/VoxEU](https://cepr.org/voxeu/columns/risks-and-returns-cryptocurrencies)
- Re-run evidence, 2023 to Oct 2026, net of costs:
  - Daily top-5/bottom-5 long-short: claimed Sharpe 2.74 to 3.23, re-run **-2.26**.
  - 5-minute pairs trading: claimed Sharpe about 22, re-run **-2.51**. It earned 40.8 bp per trade before costs in 2018–2019 but only **2.4 bp per trade in 2023–2026**, which shows the edge has decayed.
  - 1-minute cointegration pairs: Sharpe 3.5 to 3.7 only with maker rebates, 0.75 to 0.87 at taker fees, and **-0.10 to -1.53** in 2023–2026.
  - Volume-weighted momentum (Huang et al.): claimed 2.17, re-run 0.10 to 0.38 before costs.
  — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)

### Inferences
- A long-only "buy the dip" bot on hourly bars could exploit the documented reversal in **high-volatility, low-liquidity** hours. However, the per-trade edges seen in the literature (single-digit to tens of bp) are far below Coinbase retail round-trip costs (50 to 240 bp). Expect it to lose after fees unless it trades rarely and targets large moves.
- A more defensible mean-reversion design: buy pullbacks to a moving average or oversold readings **only inside an established daily uptrend** (momentum at longer horizons plus reversal at shorter ones), with multi-day holding periods and targets of several percent.
- For ETH, the evidence of overnight drift with daytime reversal hints at asset-specific timing rules, but it comes from a single study.

### Gaps
- No exact effect sizes (bp per hour, t-stats) were retrieved for Wen et al. or Shen et al.
- No specific study was found on **daily reversal** (for example, 1-day losers bouncing) for BTC, ETH or SOL individually, net of costs.
- No mean-reversion evidence was found that is specific to SOL.

---

## 4. Volatility regimes and volatility targeting: does scaling exposure by realized volatility improve Sharpe?

### Takeaway
Volatility scaling on BTC generally **raises Sharpe modestly and cuts drawdowns substantially**. Examples: Sharpe 1.28 to 1.49 with max drawdown 38% to 18% in one backtest, and 0.75 to 1.12 in another. It explains much of the drawdown benefit attributed to trend rules. The evidence is mostly from backtests, blogs and preprints. No peer-reviewed study isolating plain volatility targeting on BTC was found, and volatility targeting under-participates in fast rallies.

### Cited Findings
- A risk-parity sizing study (Substack, practitioner): a volatility-targeting multiplier at a **20% target lifted Sharpe from 1.28 to 1.49 and cut the worst drawdown from 38% to 18%**. Within a trend portfolio, the Sharpe effect ranged from -0.23 to +0.32 depending on the BTC share. — [Beyond Passive Substack](https://beyondpassive.substack.com/p/sizing-bitcoin-a-first-principles)
- VolRouter preprint (arXiv 2608.10375): on BTC, Sharpe rose **from 0.747 to 1.123** as realized volatility fell from 39.57% to 27.43%, with returns slightly up. This is for the authors' routing method; the gain over simple volatility targeting is not isolated. — [arXiv 2608.10375](https://arxiv.org/html/2608.10375v1)
- Theory (arXiv 2503.16878): a volatility-target index has a higher Sharpe than its underlying when the target volatility is small. — [arXiv 2503.16878](https://arxiv.org/pdf/2503.16878)
- Concretum: **volatility-targeted (20%) long-only BTC had a Sharpe just under 0.8 over 2018–2025** (gross). — [Concretum](https://concretumgroup.com/seasonality-in-bitcoin-intraday-trend-trading/)
- Zarattini et al. size positions to **25% annualised volatility using a 90-day standard deviation**. They note that volatility targeting "cuts exposure in fast rallies such as late 2020" (the main trade-off). — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/); [search summary](https://abarbon.com/papers/catching-crypto-trends)
- The Enigma OOS paper's best strategy was a **volatility-targeted** trend ensemble: Sharpe 1.57 versus 1.21 for buy-and-hold, and drawdown -44% versus -86% (abstract-level summary). — [Enigma](https://enigma.or.id/index.php/economy/article/download/133/208/)
- The trend signal adds only about 0.05 Sharpe and 2 points of drawdown on top of volatility scaling alone (practitioner claim, not fully verified). — [Summitward](https://summitward.com/learn/crypto-trend-following)

### Inferences
- For paper calls, volatility can be used three ways:
  - **Position-size guidance**: suggested allocation = target volatility ÷ realized volatility, capped at 100% because the rules are spot and unlevered.
  - **Regime filter**: for example, suppress breakout calls when 30-day realized volatility is in its top decile, or require wider ATR-based stops.
  - **Scaling stops and targets**: ATR multiples, so hit-rate scoring is comparable across BTC, ETH and SOL, whose volatility differs.
- Since SOL's volatility is typically well above BTC's (see its -96% 2022 drawdown in section 8), equal-percentage targets and stops would be inconsistent. ATR-normalised targets are needed.

### Gaps
- No peer-reviewed, cost-inclusive test of plain realized-volatility targeting on BTC, ETH or SOL individually was found.
- No study was found on volatility-regime switching (for example, a GARCH or HMM regime as an entry filter) with OOS results for these three coins.

---

## 5. Signals needing other data: funding rates and basis/carry, on-chain (MVRV, exchange flows), ETF flows, stablecoin flows, sentiment

### Takeaway
- **Carry/basis** is large (above 10%/year typical, up to 60%), but harvesting it needs a short futures leg, so it is unusable long-only. It does work as a **crash-risk warning**: high carry predicts crashes.
- **On-chain**: there is some evidence for MVRV Z-score as a cycle-timing tool and for USDT exchange inflows predicting BTC and ETH returns. BTC's own exchange netflow does not predict returns.
- **ETF flows**: evidence is mixed, with one peer-reviewed paper positive and industry work finding flows follow price.
- **Attention/sentiment** (Google searches) predicts weekly returns in Liu & Tsyvinski and OOS in Guidolin & Ionta.
- All of these can be used as **filters for long-only spot calls**.

### Cited Findings
**Carry/basis and funding**
- Schmeling, Schrimpf & Todorov, "Crypto Carry" (BIS Working Paper 1087, Apr 2023, revised Oct 2025; CEPR DP 20719):
  - Carry is the return on long spot plus short futures (cash-and-carry). It averages **above 10% annually** and can reach **up to 60% p.a.**
  - It is driven by a volatile convenience yield linked to trend-chasing smaller investors and scarce arbitrage capital, not by interest-rate differentials.
  - **High carry predicts future price crashes**, and rising carry coincides with a higher price of crash insurance.
  — [BIS WP 1087](https://www.bis.org/publ/work1087.htm); [BIS PDF](https://www.bis.org/publ/work1087.pdf); [IDEAS CEPR](https://ideas.repec.org/p/cpr/ceprdp/20719.html)
- Bybit perpetual funding on BTC and ETH summed to about **7.4%/year over 2023–2026**, costing perpetual-implemented slow trend rules 0.15 to 0.2 Sharpe. This is a reason spot implementation avoids a drag that perpetual-based backtests carry. — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)

**On-chain**
- Grobys, Näsman & Sandretto (University of Vaasa): the **MVRV Z-score** was the best-performing cycle-timing rule, with higher returns and better risk-adjusted performance than both the benchmark and an NUPL-based alternative. It is unclear whether there was a held-out period. — [Vaasa repository](https://osuva.uwasa.fi/bitstreams/6575b90c-6140-44e7-a798-011a1793d134/download)
- arXiv 2411.06327, "Return and Volatility Forecasting Using On-Chain Flows in Cryptocurrency Markets": **USDT net inflows to exchanges predict BTC and ETH returns**, while **BTC net inflow to exchanges does not significantly forecast BTC returns**. — [arXiv 2411.06327](https://arxiv.org/abs/2411.06327)
- Guidolin & Ionta (*JIFMIM*, 2026): in a dynamic OOS framework across 40 cryptocurrencies, **network activity, hashrate and a Google-search sentiment measure "all show strong performance"**. — [Bocconi IRIS PDF](https://iris.unibocconi.it/retrieve/ca0d5636-301d-4177-b28c-1e88a6b6cdb1/Guidolin%20and%20Ionta%20JIFMIM%202026.pdf)
- Glassnode's "Systematic Feature Discovery" (vendor research) used 2017–2023 for feature selection and **reserved 2024–2025 for OOS validation**. Screening many metrics raises data-mining risk. — [Glassnode Insights](https://insights.glassnode.com/systematic-feature-discovery-for-digital-assets)

**ETF flows (spot BTC/ETH ETFs since Jan 2024)**
- Mazur & Polyzos (*Journal of Alternative Investments*, 2025): **net ETF flows are a strong positive predictor** of bitcoin price effects, "a dominant single factor" over their sample. — [Zayed University record](https://zuscholars.zu.ac.ae/works/7267)
- FalconX (2024, industry, preliminary) found **short-term Granger-predictive power** of flows for price, with a feedback loop in which price rises dampen inflows. — [FalconX](https://falconx.io/newsroom/what-can-spot-etf-flows-tell-us-about-the-trajectory-of-bitcoin-prices-a-preliminary-statistical-investigation)
- DWF Labs (market maker): ETF flows **follow** past BTC price moves. Correlation with the next day's move is **0.09**, and with the next week's **0.03**. — [Cointelegraph](https://cointelegraph.com/news/bitcoin-etf-flows-follow-price-trends-dwf-labs)
- Guliyev & Ahmadova (*Ledger*, 2025) test cointegration between ETF net assets and the BTC price. — [Ledger](https://ledger.pitt.edu/ojs/ledger/article/view/393)
- A Dec 2026 arXiv paper titled "Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test" reports a null result (title-level only). — [arXiv 2612.02319](https://arxiv.org/pdf/2612.02319)

**Sentiment and attention**
- A +1 SD increase in weekly Google searches is associated with **+1.84% BTC return the following week**. Negative attention predicts lower returns. — [CEPR/VoxEU](https://cepr.org/voxeu/columns/risks-and-returns-cryptocurrencies); [NBER](https://nber.org/papers/w24877)

### Inferences
Signals usable for long-only spot:
- **Funding or basis as a "crowding" veto.** Skip or downgrade buy calls when perpetual funding or quarterly basis is extreme. This needs only public futures data (for example Coinbase International or Deribit), not trading futures. It is backed by BIS evidence that high carry predicts crashes.
- **Stablecoin exchange inflows** as a bullish context flag for BTC and ETH.
- **MVRV Z-score** as a slow cycle overlay, for example reducing call frequency or size when MVRV is extreme.
- **ETF flows**: evidence that they predict at daily or weekly horizons is weak or contested, so at most use them as a secondary confirmation.
- **Google Trends or attention spikes** as a weekly momentum confirmation.

Each of these needs its own OOS validation before going live, since most results come from in-sample samples or vendors.

### Gaps
- No peer-reviewed evidence was found that **perpetual funding rates** (as opposed to the futures basis) predict spot returns for BTC, ETH or SOL, or on timing around funding timestamps.
- No exact predictive coefficients or OOS R² were retrieved for the stablecoin-inflow, MVRV or ETF-flow papers.
- No ETH ETF flow (launched Jul 2024) or SOL-specific on-chain evidence was found.

---

## 6. Cross-asset: BTC–ETH–SOL relative-strength rotation among the three

### Takeaway
There is **no direct published test of a three-asset BTC/ETH/SOL rotation**. The indirect evidence is mixed: cross-sectional momentum is a priced factor (Liu, Tsyvinski & Wu), and a long-only top-20 Donchian rotation survived OOS with much smaller drawdowns. However, fast daily cross-sectional long-short rotations collapsed after costs.

### Cited Findings
- A momentum factor (CMOM) is one of three factors explaining crypto cross-sectional returns, built from weekly quintile sorts across many coins. — [NBER WP 25882](https://www.nber.org/papers/w25882.pdf)
- Top-20 Donchian rotation (Zarattini et al.): claimed Sharpe 1.57 net with 10.8% alpha versus BTC. The independent re-run gave **0.89 net in 2023–Oct 2026 versus 0.69 for equal-weight coins**, with max drawdown **-11% versus -75%** and a 2022 return of -2.5% versus -64%. The gap (+0.20 Sharpe, SE ±0.34) is not statistically significant. — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69); [Concretum](https://concretumgroup.com/catching-crypto-trends-a-tactical-approach-for-bitcoin-and-altcoins/)
- A daily top-5/bottom-5 cross-sectional long-short (claimed Sharpe 2.74 to 3.23) re-ran at **-2.26 net** in 2023–2026. — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)
- Rozario et al. note "extremely high levels of correlation between cryptocurrencies" and expect BTC results to carry over to other digital assets. — [arXiv 2009.12155](https://arxiv.org/pdf/2009.12155)

### Inferences
- A three-asset rotation has very little breadth: the three coins are highly correlated and there are only three choices. Expect weak statistical power and the risk of piling into the highest-beta asset (SOL) near tops.
- A defensible version is **slow (weekly or monthly) relative strength combined with an absolute trend filter**: hold or call only coins above their own trend, and rank by 4 to 12-week return or by a volatility-adjusted ETH/BTC or SOL/BTC ratio trend. Daily rotation is likely to be eaten by Coinbase fees.

### Gaps
- No published or OOS test of BTC/ETH/SOL-only rotation, or of ETH/BTC and SOL/BTC ratio-trend strategies, was found.

---

## 7. Costs: Coinbase Advanced fees by tier, spreads and slippage for retail size (£1k–£10k orders), and the effect on hourly strategies

### Takeaway
At the order sizes in question, **Coinbase fees dominate the cost of trading; spread and market impact are negligible for BTC-USD**. Retail entry-tier taker fees are about 0.5% to 1.2% per side (UK/EU about 0.50% taker and 0.25% maker after a reported Sept 2026 cut; earlier schedules up to 1.20% taker). That is **about 5 to 20 times the 0.105%/side assumed in the re-run study**, and enough to destroy any hourly strategy whose per-trade edge is under about 1% to 2%.

### Cited Findings
**Fee model**
- Coinbase Advanced uses maker-taker pricing: market orders and immediately filled limit orders pay taker fees; resting orders pay maker fees.
- The tier is set by trailing 30-day Advanced volume (excluding stable pairs) or by asset balance, and is **recalculated hourly**.
- Pricing is displayed on the order preview page.
— [Coinbase Help](https://help.coinbase.com/en/coinbase/trading-and-funding/advanced-trade/advanced-trade-fees); [Coinbase Advanced markets page](https://www.coinbase.com/advanced-vip)

**Fee schedules (sources conflict; verify in a logged-in account)**
- **Bankrate (Aug 2025):** below $1,000 of 30-day volume, **1.2% taker / 0.6% maker**; next tier 0.75% / 0.35%. — [Bankrate](https://www.bankrate.com/investing/coinbase-review)
- **TokenEcho (data as of 4 Apr 2026):**

  | 30-day volume | Maker | Taker |
  |---|---|---|
  | Under $1k | 0.60% | 1.20% |
  | $1k+ | 0.35% | 0.75% |
  | $10k+ | 0.25% | 0.40% |
  | $50k+ | 0.15% | 0.25% |
  | $500k+ | 0.10% | 0.20% |
  | $1M+ | 0.07% | 0.16% |
  | $15M+ | 0.05% | 0.14% |
  | $100M+ | 0.00% | 0.08% |

  USDC/USD maker fee is 0%. Example: a $500 round trip at 1.20% taker costs $12. — [TokenEcho](https://tokenecho.io/guides/coinbase-advanced-trade-fees/)
- **CryptoResearch.news (updated 7 Nov 2026), citing Coinbase's "We've lowered spot fees" page, effective 16 Sep 2026, US schedule:**

  | Tier | 30-day volume from | Maker | Taker |
  |---|---|---|---|
  | Intro | $0 | 0.50% | 0.90% |
  | Advanced 1 | $10k | 0.35% | 0.75% |
  | Advanced 2 | $50k | 0.15% | 0.30% |
  | Advanced 3 | $250k | 0.10% | 0.15% |
  | VIP 1 | $1M | 0.06% | 0.10% |
  | VIP 2 | $5M | 0.04% | 0.06% |
  | VIP 3 | $20M | 0.01% | 0.05% |

  **UK and EU entry rates are reported as 0.25% maker and 0.50% taker.** — [CryptoResearch.news](https://cryptoresearch.news/guides/coinbase-advanced-fees). Coinbase's own page ([coinbase.com/en-gb/advanced-markets](https://www.coinbase.com/en-gb/advanced-markets)) returned HTTP 403 and could not be checked directly.
- An older Coinbase help table (labelled Coinbase Pro, likely outdated) showed 0.60% taker / 0.40% maker at the lowest tier, falling to 0.20% / 0.10% at $100k–$1M. — [Coinbase Help (legacy)](https://help.coinbase.com/customer/en/portal/articles/2945310-fees)

**Spreads and depth**
- On Advanced, the BTC-USD spread is "usually a cent or two". The simple Buy screen carries about a **0.5% spread** plus a fee (a $1,000 simple-buy round trip has typically cost about 1.5% or more). Coinbase One's zero-fee benefit excludes Advanced. — [CryptoResearch.news](https://cryptoresearch.news/guides/coinbase-advanced-fees); [TokenEcho](https://tokenecho.io/guides/coinbase-advanced-trade-fees/)
- Kaiko (Q1 2025): **Coinbase, Kraken and CEX.IO hold over 60% of BTC market depth** among the most liquid BTC markets. — [Kaiko Q1 2025 report](https://marketing.kaiko.com/hubfs/Kaiko%20Research%20-%20Quarterly%20Report,%20Q1%202025.pdf)
- Coinbase BTC depth within 1% of mid was about **US$16–20 million** (April 2026, secondary reporting of Kaiko data). — [Caleb & Brown](https://calebandbrown.com/blog/crypto-liquidity/)
- Slippage rises at the start and end of US market hours for $100k orders. — [Kaiko](https://research.kaiko.com/insights/moving-markets-liquidity-and-large-sell-orders)

**How costs kill fast strategies (re-run study, at only about 21 bp round trip)**
- Annual trading costs ranged from 14.5% (10-day high/low) to 33% (AdaptiveTrend on 1-hour bars).
- ML strategies earned 1 to 3 bp per trade against 21 bp costs.
- 1-minute pairs flipped from Sharpe 3.5–3.7 with maker rebates to 0.75–0.87 at taker fees.
— [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)

### Inferences
- **Round-trip cost by tier.** Retail taker round trips cost about 1.0% (UK/EU new entry taker), 1.8% (US new entry) or 2.4% (old under-$1k tier). Maker round trips cost about 0.5% to 1.2%. A £1k–£10k order is under 0.1% of Coinbase's 1% BTC depth, so market impact is negligible; for SOL-USD it is likely small but unquantified.
- **Seasonality strategies are uneconomic.** The 21:00–23:00 UTC strategy makes about 730 trades a year (two sides daily). At 0.25% maker that is about 180% a year in fees, and even at a VIP 0.10% taker rate about 73% a year, against a 33% gross return.
- **Score calls on a net basis.** Each paper call should deduct a realistic round trip, defaulting to about 1.0% (UK/EU taker) with an option for 0.5% maker. **Set target distances well above cost**, for example a target of at least 3 to 5 times the round-trip cost (at least about 3% to 5% on taker). That pushes hourly bots toward fewer, larger-move setups or multi-day holding periods.
- Using limit (maker) orders roughly halves costs but adds non-fill risk. The scoring rules should state which assumption is used.
- **Do not reuse published Sharpe ratios.** Published backtests assuming 0.05% to 0.10% per side cannot be applied directly to retail Coinbase accounts. Re-cost them at 0.25% to 0.60% per side.

### Gaps
- The fee schedules conflict across third-party sources (April 2026 versus a reported 16 Sep 2026 cut). The official UK (£) fee table and higher UK tiers could not be verified because Coinbase pages returned 403.
- No dated primary data was found on Coinbase **ETH-USD and SOL-USD** spreads or depth for retail-size orders. The "0.086 bp BTC spread" figure seen in one guide is undated and unverified.
- No figures were found for GBP pairs (BTC-GBP and others) versus USD pairs.

---

## 8. Realistic return and drawdown expectations; BTC/ETH/SOL historical drawdowns; sensible crypto sleeve size for a £10k account

### Takeaway
- **Buy-and-hold drawdowns**: BTC has fallen about 75% to 85% in each bear market, ETH about 82% to 94%, and SOL about 96% (2022). In 2025–26 the falls from 2025 peaks were BTC -47%, ETH -60% and SOL -72%.
- **Trend rules** cut drawdowns to about 11% to 44%. In 2023–26 they delivered Sharpe of about 0.75 to 1.26, roughly equal to holding BTC's 1.14.
- **The user's target is not supported.** £1k/month on £10k is about 10% a month, or about +214% a year compounded. That is well beyond any credible net evidence: the best robust strategies imply perhaps 15% to 40% a year with large variance.
- **Sizing**: allocation studies put the Sharpe-maximising crypto weight at about 10% to 20% of a portfolio.

### Cited Findings
**Historical drawdowns**
- **BTC.** 2018: about **-83% to -85%** from the Dec 2017 high. 2022: about **-73% to -78%** from the Nov 2021 all-time high (Glassnode -73.3% mid-cycle, K33 -74% in June, later more than -78%). Successive cycle drawdowns were roughly -94%, -87%, -84% and -77% (secondary). — [CoinMarketCap Academy](https://coinmarketcap.com/academy/article/a-comparison-of-the-2018-bear-market-and-2022-crypto-market-drawdown); [Glassnode](https://insights.glassnode.com/2022-bear-of-historic-proportions/); [K33](https://k33.com/research/archive/articles/the-2022-bear-market-is-on-track-with-the-2018-bear-market); [NewsBTC](https://www.newsbtc.com/news/currency-expert-altcoins-bitcoin-ethereum); [bit.com](https://www.bit.com/hk/knowledge-hub/bitcoin-cycles)
- **ETH.** 2018: from $1,396 to $86.54, a **-93.8%** fall. 2022: about **-82%**. — [CoinMarketCap Academy](https://coinmarketcap.com/academy/article/a-comparison-of-the-2018-bear-market-and-2022-crypto-market-drawdown); [NewsBTC](https://www.newsbtc.com/news/currency-expert-altcoins-bitcoin-ethereum)
- **SOL.** 2022: about **-96%**. — [NewsBTC](https://www.newsbtc.com/news/currency-expert-altcoins-bitcoin-ethereum)
- **2025–26 cycle.** Falls from 2025 peaks: **BTC -47%, ETH -60%, XRP -64%, SOL -72%**. — [AOL / 24/7 Wall St](https://www.aol.com/articles/bitcoin-xrp-ethereum-solana-down-180101028.html)
- **2022 calendar-year returns in the re-run:** buy-and-hold **-64%**, BTC Donchian ensemble -10%, top-20 rotation -2.5%, 50-day MA -50%. — [DEV Community re-run](https://dev.to/oluomotoso/we-re-ran-21-published-crypto-trading-results-slow-trend-cut-drawdown-not-return-3h69)

**Strategy return levels**
- Zarattini et al.'s top-20 rotation: about **18% net CAGR** (2015–Mar 2025), Sharpe above 1.5 (backtest). — [search summary](https://abarbon.com/papers/catching-crypto-trends)
- Quantpedia's best intraday seasonality result: 33% a year gross with -22% drawdown, in-sample and before fees. — [Quantpedia](https://quantpedia.com/are-there-seasonal-intraday-or-overnight-anomalies-in-bitcoin/)
- Volatility-targeted long-only BTC: Sharpe just under 0.8 over 2018–2025. — [Concretum](https://concretumgroup.com/seasonality-in-bitcoin-intraday-trend-trading/)

**Allocation and sleeve sizing**
- The Sharpe-maximising BTC weight is about **10–20%** depending on the starting portfolio. — [Portfolio Lab](https://www.portfoliolab.app/blog/how-much-bitcoin-in-portfolio)
- The largest Sharpe gains come from allocations **up to about 10%**. — [CoinShares](https://coinshares.com/us/insights/research-data/just-the-right-amount-of-bitcoin/)

### Inferences
- **What the target implies.** £1,000 a month on £10,000 is 10% a month, about 214% a year compounded. Taking a robust net Sharpe of about 1, with trend-strategy volatility of about 20% to 40%, the expected excess return is roughly 20% to 40% a year, or about £170 to £330 a month on £10k, with multi-month losing streaks. Hitting £1k a month consistently would need leverage or concentration that, given past -75% to -96% drawdowns, risks ruin. The 100-bot plan should be framed around **risk-adjusted hit rates and drawdown control**, not a fixed monthly income.
- **Running many bots does not add independent edge.** Most crypto signals are highly correlated (BTC, ETH and SOL move together, and trend and breakout rules overlap). One hundred bots will produce many near-duplicate calls. Bot results should be judged on **deflated, net-of-fee, OOS hit rates**, keeping multiple-testing risk in mind.
- **Sleeve size.** For a £10k account, a sensible crypto sleeve based on the allocation evidence is about **£1k–£2k (10–20%)**. A trend-filtered sleeve could justify the upper end because of smaller drawdowns. A 100% crypto allocation would have suffered -75% to -96% in past bear markets under buy-and-hold.
- **Scoring rules.** The target-before-stop-within-time-limit scoring should record **R-multiple net of fees** as well as win or loss. A 40% win rate with 3:1 reward-to-risk beats a 60% win rate at 1:1 after 1% to 2% round-trip costs, and trend strategies characteristically have low win rates and large winners.

### Gaps
- No live, audited, net-of-fee retail track record for any crypto strategy was found.
- No source was found giving realistic monthly return distributions (for example, the percentage of losing months) for trend strategies on BTC, ETH or SOL.
- The drawdown figures come from varying measurement dates and secondary sources. Exact peak-to-trough values on Coinbase's own BTC-USD, ETH-USD and SOL-USD price history were not computed.
