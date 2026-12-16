# Equity Factor and Anomaly Strategies for Long-Only Paper Bots in US Shares and ETFs: Published Evidence, Net-of-Cost Edge and Post-Publication Decay

Researcher notes, compiled 16 Dec 2026.

How to read the numbers. Many figures below were computed by the researcher from primary data downloads, not taken from papers:
- Kenneth French Data Library, CRSP 202610 vintage, monthly and daily data through 31 Oct 2026 ([French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)).
- AQR Data Library, US QMJ and BAB factors through Oct 2026 ([AQR QMJ data](https://www.aqr.com/Insights/Datasets/Quality-Minus-Junk-Factors-Monthly); [AQR BAB data](https://www.aqr.com/Insights/Datasets/Betting-Against-Beta-Equity-Factors-Monthly)).

Conventions for these computed figures:
- All returns are gross of trading costs, taxes and FX, in USD.
- "Long-only" means a value-weighted portfolio of the stocks in the top decile, quintile or 30% bucket, using NYSE breakpoints and all NYSE, AMEX and NASDAQ stocks.
- "2026" means January to October 2026.
- CAGR is the compound annual growth rate. SR is the Sharpe ratio: excess return over T-bills divided by volatility, annualised. MaxDD is the maximum drawdown from monthly data. TE is tracking error and IR is information ratio, both measured against the market.
- Factor spreads are long-short: the long portfolio minus the short portfolio.
- Each computed figure is labelled "[computed: French data]" or "[computed: AQR data]".

## 1. Cross-sectional momentum (Jegadeesh-Titman 12-1, industry momentum, 52-week-high, residual momentum)

### Takeaway
Momentum is the strongest price-only anomaly historically. It is also the one most clearly weakened since 2010.
- The long-short UMD factor earned about 8.7%/yr (SR 0.57) in 1963-2009, but only about 2.9%/yr (SR 0.22) in 2010-Oct 2026, with violent crashes.
- A long-only, value-weighted top-decile momentum portfolio still beat the market gross over 2010-2026: CAGR 16.7% vs 14.0%. That edge came with about 22-28% volatility, an IR of only about 0.27, and very lumpy years.
- About half of momentum profits come from the long side, so a long-only version captures a meaningful share.
- Monthly turnover is about 35% per side, and costs eat roughly half of the gross spread for decile portfolios.
- Industry momentum at a 1-month horizon does not survive costs.

### Cited Findings
**Original evidence and definitions**
- Jegadeesh & Titman (1993): a self-financing strategy buying the top 10% and selling the bottom 10% of stocks on past 6-month returns, held 6 months, earned about 1% per month (as summarised in George & Hwang 2004) — [George & Hwang 2004, JF](https://scispace.com/pdf/the-52-week-high-and-momentum-investing-4u9j16d52p.pdf)
- George & Hwang (2004, JF), July 1963-Dec 2001, (6,6) strategies with a 1-month skip: JT individual-stock momentum, Moskowitz-Grinblatt industry momentum and the 52-week-high strategy each earned "all around 0.45% per month". Nearness to the 52-week high "dominates and improves upon" past-return momentum. 52-week-high returns "do not reverse in the long run" — [George & Hwang 2004](https://scispace.com/pdf/the-52-week-high-and-momentum-investing-4u9j16d52p.pdf)
- A later SSRN paper (secondary snippet) reports that both strategies show return decay over time, with less decay for the 52-week-high strategy — [search result pointing to SSRN id4587697 copy](https://www.scribd.com/document/694152012/SSRN-id4587697). Low confidence: not verified in full text.
- Moskowitz & Grinblatt (1999, JF 54(4):1249-1290): stock momentum is "significantly less profitable once we control for industry momentum". Industry momentum is strongest at the 1-month horizon — [IDEAS/RePEc](https://ideas.repec.org/a/bla/jfinan/v54y1999i4p1249-1290.html)
- Residual momentum, Blitz, Huij & Martens (2011, J. Empirical Finance): ranks stocks on Fama-French residual returns. Its Sharpe ratio is "approximately double" that of total-return momentum, mainly from lower volatility, because time-varying factor exposures (the cause of crashes) are removed — [EUR repository](https://repub.eur.nl/pub/22252)
- A search snippet attributed to Ehsani & Linnainmaa reports US residual momentum SR 0.59 vs 1.23 for a beta-neutral version — [AEA 2023 program](https://www.aeaweb.org/conference/2023/program/paper/8Ah8THYY). Low confidence: the attribution to this URL is unverified.

**Long-only vs long-short**
- Israel & Moskowitz (2013, JFE 108:275-301): long positions generate "almost all of size, 60% of value, and half of momentum profits". Momentum profits show "no reliable relation with size", while the value premium is weak among the largest stocks. Little evidence that falling trading costs or rising hedge fund ownership changed size, value or momentum returns over 86 years — [IDEAS/RePEc](https://ideas.repec.org/a/eee/jfinec/v108y2013i2p275-301.html); [AQR](https://www.aqr.com/Insights/Research/Journal-Article/The-Role-of-Shorting-Firm-Size-and-Time-on-Market-Anomalies)

**Recent performance [computed: French data, gross]**
UMD factor (French "Mom", 2x3 size/prior-return sort, monthly rebalanced, long-short):

| Period | Mean | Vol | SR | MaxDD |
|---|---|---|---|---|
| 1963-07 to 2009-12 | 8.65%/yr | 15.2% | 0.57 | -57.8% (2009) |
| 2010-01 to 2026-10 | 2.85%/yr | 12.9% | 0.22 | -25.6% |
| 2015-2026 | 2.33%/yr | | 0.16 | |
| 2020-2026 | 2.36%/yr | | 0.15 | |

- UMD calendar-year returns: 2009 -52.8%, 2015 +21.2%, 2016 -18.2%, 2018 +10.7%, 2020 -1.0%, 2021 -2.8%, 2022 +19.8%, 2023 -20.9%, 2024 +17.2%, 2025 -2.6%, 2026 YTD +3.8%.
- Worst UMD months since 2000: Apr 2009 -34.4%, Jan 2001 -25.4%, Nov 2002 -16.5%, Jan 2023 -16.2%, Nov 2020 -12.6% (vaccine-news rebound), May 2009 -12.5%, Jul 2026 -12.3%, Mar 2009 -11.8%.

Long-only top-decile momentum (12-2 month prior return, top decile, value-weighted, monthly rebalanced) vs the market:

| Period | CAGR (mkt) | Vol | SR | MaxDD | Active return / TE / IR |
|---|---|---|---|---|---|
| 1963-2009 | 17.0% (9.7%) | 21.5% | 0.59 | -51.3% | +7.7%/yr / 11.8% / 0.65 |
| 2010-2026 | 16.7% (14.0%) | 22.6% | 0.74 | -31.2% | +3.7%/yr / 13.9% / 0.27 |
| 2020-2026 | 18.8% (14.7%) | 27.9% | | | |

- Top-decile vs market calendar years: 2020 +47.1% vs +24.1%; 2021 -5.0% vs +24.0%; 2022 -12.5% vs -19.8%; 2024 +59.1% vs +25.1%; 2025 +5.7% vs +17.6%; 2026 YTD +27.3% vs +10.7%.
- Decile 9 (the next-best decile) VW underperformed the market in 2010-2026: 12.5% vs 14.0%. So recent long-only momentum gains are concentrated in the extreme decile.
- Equal-weighted top decile: 20.8% CAGR in 1963-2009 (+11.3%/yr active), but only 12.5% in 2010-2026 (active ≈0) and 9.8% in 2015-2026 (-1.8%/yr). The small-cap momentum edge has faded.
- Equal-weighted loser decile, 2010-2026: CAGR -2.2% vs market +14.0%. Avoiding past losers (a long-only "exclusion" use of momentum) still added value.

**Crashes**
- Daniel & Moskowitz (2016, JFE 122(2):221-247): momentum has "infrequent but strong and persistent strings of negative returns". Crashes occur in "panic" rebounds after bear markets, e.g. 1932 and March-May 2009, when losers (high beta) rally. Crashes are partly forecastable — [NBER w20439](https://www.nber.org/papers/w20439)
- A volatility-scaled "dynamic" momentum "virtually eliminated crashes and nearly doubled the Sharpe ratio" (practitioner summary) — [Alpha Architect summary](https://alphaarchitect.com/2023/07/risk-of-momentum-crashes/)
- MSCI reported a 22.4% momentum drawdown during 2008-2009 for its momentum index (index-based, not UMD) — [MSCI](https://www.msci.com/research-and-insights/blog-post/is-momentum-crashing)

**Turnover and trading costs**
- Novy-Marx & Velikov (2016, RFS 29(1):104-147), 1963-2013, VW decile long-short with NYSE breakpoints and effective-spread costs:
  - Momentum: gross 1.33%/month, one-sided turnover 34.5%/month, costs 0.65%/month, net 0.68%/month (t=2.45).
  - Industry momentum: gross 0.93%, turnover 90.1%, costs 1.22%, net -0.29%/month.
  - Rule of thumb: costs cut spreads by more than 1% of monthly one-sided turnover (20% turnover means at least 20 bps/month lost). Equal-weighted strategies cost 2-3 times more.
  - A buy/hold spread (stricter entry than exit rules) is the most effective cost-mitigation technique.
  - The combined value + momentum + profitability strategy had the best net spread, 0.99%/month (t=5.18).
  - Source: [Novy-Marx & Velikov PDF](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)
- Frazzini, Israel & Moskowitz (AQR, 2012 draft; about $1 trillion of live institutional trades, 1998-2011): actual costs are far below academic estimates. Break-even fund sizes for US size, value and momentum are $103bn, $83bn and $52bn. Size, value and momentum are "robust, sizable and implementable" — [AQR working paper](https://www.aqr.com/Insights/Research/Working-Paper/Trading-Costs-of-Asset-Pricing-Anomalies)

**Post-2025 commentary**
- MTUM (the iShares momentum ETF) was up 15.5% by early July 2025, more than twice the market (ETF proxy, practitioner source) — [Capital Spectator](https://capitalspectator.substack.com/p/momentum-is-still-2025s-top-performer)
- Morningstar's global factor review ranked value first and momentum second for full-year 2025 — [Morningstar Indexes](https://indexes.morningstar.com/insights/markets-review/blt38fa44e53b25d808)

### Inferences
- Momentum is fully computable from free daily bars: 12-1 month returns, distance to the 52-week high, and residual momentum against SPY or sector ETFs. This makes it the best candidate family for a price-only bot fleet.
- The 2010-2026 evidence says the long-only top-decile edge is real but small relative to its tracking error (IR about 0.3). Expect multi-year stretches of underperformance, such as 2021 and 2025.
- Bots should consider:
  - volatility scaling or crash filters (after a bear market, cut momentum exposure when losers have high beta);
  - 52-week-high or residual variants to reduce crash risk;
  - a buy/hold buffer, e.g. buy in the top 10% and hold until the stock drops out of the top 20-30%, to cut turnover.
- Using momentum as a negative screen (never buy bottom-decile losers) is a cheap, robust long-only application. EW losers lost money in 2010-2026 while the market compounded at 14%.
- French deciles hold hundreds of stocks. A £10k paper account holding 20-30 names will have much higher idiosyncratic risk than these figures show.

### Gaps
- No primary source found for live, net-of-cost long-only momentum fund returns in 2010-2026 (e.g., MTUM vs S&P 500 full-period figures).
- The full-text magnitude of residual momentum's Sharpe improvement in the original paper was not verified (secondary summaries only).
- No minimum-number-of-stocks study was found for momentum portfolios.

## 2. Post-earnings-announcement drift (PEAD), earnings-announcement returns and analyst revisions

### Takeaway
PEAD was historically large, but the best recent evidence says it has largely disappeared outside microcaps:
- no drift for non-microcap stocks since about 2006 using analyst surprises;
- microcaps lost it around 2016-2019 (Martineau 2022);
- a 2025 replication finds the drift factor insignificant once microcaps are excluded (t=1.43, 2001-2024).

Two 2025 papers claim PEAD persists, but critics attribute this to design choices (microcaps, return-based surprises). Even historically, the SUE strategy's net-of-cost spread was insignificant: about 0.26%/month after costs at about 35% monthly turnover.

### Cited Findings
**Martineau (2022), "Rest in Peace Post-Earnings Announcement Drift", Critical Finance Review 11(3-4):613-646, sample 1984-2019:**
- "For large stocks, PEAD have been non-existent since 2006 but has only disappeared recently for microcap stocks."
- Since 2006, analyst earnings surprises fail to predict 60-day post-announcement returns (BHAR[2,60]) for all-but-microcap stocks, and since 2016 for microcaps.
- PEAD "is not present for the smallest 'all-but-microcap' stocks and at shorter horizon."
- Source: [Martineau CFR PDF](https://cfr.ivo-welch.info/published/papers/martineau2021rest.pdf)
- Prices now react more on the announcement day itself:
  - All-but-microcap and microcap prices are 6x and 3x more responsive to surprises on announcement day in 2016-2019 than in 1984-1990.
  - The announcement-day BHAR[0,1] response to surprise rank rose from 20 bps (30 bps for microcaps) early in the sample to 120 bps (100 bps).
  - Source: [Martineau](https://cfr.ivo-welch.info/published/papers/martineau2021rest.pdf)
- Using random-walk (non-analyst) surprises, all-but-microcap stocks show no significant drift after 1990. Microcaps still show significant drift, concentrated in firms with poor information environments (e.g., no analyst following) and "concentrated just over a few days following announcements" — [Martineau](https://cfr.ivo-welch.info/published/papers/martineau2021rest.pdf)
- Martineau attributes the decline to decimalisation and to 2005-era rules that accelerated electronic and high-frequency trading — [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)

**The 2025 counter-evidence and reconciliation**
- Dickerson, Julliard & Mueller (JFE, 2025 in press): earnings drift "remains a major market factor" (joint bond-stock pricing model) — [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)
- Hirshleifer, Peng & Wang (RFS 38(3), 2025): drift with t ≈ 14, weaker for socially connected firms — [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)
- Subrahmanyam (2025 working paper), US data Feb 2001-Dec 2024:
  - The earnings drift factor has t=2.18 with all stocks but t=1.43 excluding microcaps (bottom 20% by NYSE size, about 3% of market value).
  - Conclusion: microcaps drive the apparent PEAD.
  - Critique of Dickerson et al.: they use announcement abnormal returns rather than accounting surprises and do not filter microcaps.
  - Source: [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)

**Costs (historical, 1963-2013, VW decile long-short)**
- PEAD (SUE): gross 0.72%/month, turnover 35.1%/month, costs 0.46%, net 0.26%/month (t=1.60, insignificant).
- PEAD (CAR3, the 3-day announcement abnormal return): gross 0.91%, costs 0.57%, net 0.34%/month (t=2.41).
- Source: [Novy-Marx & Velikov](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)

**Classic definition**
- Bernard & Thomas (1989, J. Accounting Research 27:1-36): good-news (bad-news) firms' abnormal returns drift up (down) for at least 60 days after announcements (secondary summary) — [Wikipedia: PEAD](https://en.wikipedia.org/wiki/Post-earnings-announcement_drift)

### Inferences
- For a long-only bot fleet on large and mid-cap NASDAQ/NYSE names, classic SUE-based PEAD should be treated as essentially dead after costs. Any remaining edge is in microcaps, which are costly and illiquid and probably unsuitable for credible paper calls.
- A price-only variant is feasible with daily bars plus an earnings calendar: buy after a large positive announcement-day gap or return (CAR3). It historically had a stronger net spread than SUE, but Martineau's evidence implies most of the information is now priced on day 0-1. Any test must start from the close of day 1 or later to avoid look-ahead.
- PEAD needs earnings dates (and actual vs. consensus EPS for SUE). Free daily bars alone are insufficient.

### Gaps
- Exact Bernard & Thomas (1989) decile drift magnitudes were not retrieved from the original paper.
- No primary-source figures were found for analyst-revision (earnings-estimate momentum) strategies after 2010. This remains unresearched here.
- No net-of-cost long-only PEAD return series for 2015-2026 was found.

## 3. Value, quality/profitability, low volatility/betting-against-beta, and size

### Takeaway
Over 2010-Oct 2026 the classic long-short factor premia were roughly flat to negative:
- HML: -0.4%/yr
- SMB: -1.0%/yr
- CMA: +0.7%/yr
- RMW: +1.6%/yr

Value suffered a -53% drawdown before rebounding in 2021-2022. Long-only versions behaved differently:
- High-profitability stocks were the standout long-only tilt: top-decile operating profitability had a CAGR of 16.1% vs 14.0% for the market, a lower drawdown (-19.5%) and TE of only about 5%.
- Low-volatility stocks matched market returns with about 20% less volatility and a much smaller drawdown.
- Low-beta stocks lagged the market by about 2.6%/yr.
- Small caps lagged by 1-3%/yr.

BAB and QMJ remain positive long-short, but they need leverage and shorting, and both weakened sharply in 2020-2026.

### Cited Findings
**Value [computed: French data, gross]**
- HML (long-short): 1963-2009 mean 5.00%/yr, SR 0.50. 2010-2026 mean -0.35%/yr, SR -0.03, maxDD -53.3%. 2020-2026 mean +2.6%/yr.
- HML calendar years: 2020 -30.6%, 2021 +22.3%, 2022 +31.6%, 2023 -11.0%, 2024 -6.2%, 2025 +7.4%, 2026 YTD +10.6%.
- Long-only value (top 30% book-to-market, VW, rebalanced annually in June):

| Period | CAGR (mkt) | Vol | MaxDD | IR |
|---|---|---|---|---|
| 1963-2009 | 13.9% (9.7%) | | | 0.52 |
| 2010-2026 | 13.8% (14.0%) | 19.4% (mkt 14.9%) | -38.4% | 0.05 |
| 2020-2026 | 17.7% (14.7%) | | | |

- Deep value (top 10% book-to-market) 2020-2026: CAGR 21.1% vs 14.7% for the market, at 29.5% volatility.

**Profitability and quality [computed: French data, gross]**
- RMW (long-short): 1963-2009 mean 3.41%/yr, SR 0.43. 2010-2026 mean 1.57%/yr, SR 0.19. 2025 -12.7%, 2026 YTD -11.1%.
- Long-only high operating profitability (VW, annual rebalance):

| Portfolio, period | CAGR (mkt) | Vol | SR | MaxDD | TE | IR |
|---|---|---|---|---|---|---|
| Top 30%, 2010-2026 | 15.2% (14.0%) | 14.6% | 0.95 | -24.8% | 3.2% | 0.31 |
| Top 10%, 2010-2026 | 16.1% (14.0%) | 15.1% | 0.98 | -19.5% | 5.2% | 0.36 |
| Top 10%, 2015-2026 | 16.6% (13.3%) | | | | | |
| Top 10%, 1963-2009 | 10.5% (9.7%) | | | | | |

- Novy-Marx & Velikov (1963-2013): gross profitability gross 0.40%/month, turnover only 1.96%/month, costs 0.03%, net 0.37%/month (t=2.74). Value: gross 0.47%, costs 0.05%, net 0.42%/month. Size, value and profitability have "the greatest capacities" — [Novy-Marx & Velikov](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)
- QMJ (AQR, US, long-short; quality scored on profitability, growth, safety and payout) [computed: AQR data]:

| Period | Mean | SR | MaxDD |
|---|---|---|---|
| 1957-2009 | 4.33%/yr | 0.59 | -23.9% |
| 2010-2026 | 3.10%/yr | 0.30 | -36.2% |
| 2020-2026 | 1.36%/yr | 0.10 | |

- QMJ calendar years: 2020 -13.2%, 2021 +18.7%, 2022 +23.0%, 2023 -4.4%, 2024 -9.7%, 2025 -11.3%, 2026 YTD +6.3%.
- QMJ definition and construction (long top 30% / short bottom 30% quality among large stocks) — [AQR QMJ dataset](https://www.aqr.com/insights/datasets/quality-minus-junk-factors-monthly); paper: Asness, Frazzini & Pedersen (2019, Review of Accounting Studies) — [CBS repository](https://research-api.cbs.dk/ws/portalfiles/portal/60211462/lasse_heje_pedersen_et_al_quality_minus_junk_publishersversion.pdf)

**Low volatility and low beta**
- BAB (AQR, US) holds low-beta stocks leveraged to beta 1 and shorts high-beta stocks deleveraged to beta 1. Frazzini & Pedersen (2014, JFE 111(1):1-25) report a US Sharpe of 0.78 over roughly 1926-2012 (secondary) — [Alpha Architect](https://alphaarchitect.com/betting-against-beta-new-insights/); [NBER w16601](https://www.nber.org/papers/W16601)
- BAB performance [computed: AQR data]:

| Period | Mean | SR | MaxDD |
|---|---|---|---|
| 1930-2009 | 8.12%/yr | 0.70 | -54.6% |
| 2010-2026 | 6.25%/yr | 0.75 | -15.3% |
| 2015-2026 | 4.04%/yr | 0.44 | |
| 2020-2026 | 1.49%/yr | 0.14 | |

- BAB calendar years: 2023 -9.6%, 2024 +7.4%, 2025 -2.7%.
- Novy-Marx & Velikov (JFE, Jan 2022) argue BAB's Sharpe and alpha come from construction choices that "hugely overweight micro- and nano-cap stocks" — [Novy-Marx BABAB PDF](https://mysimon.rochester.edu/novy-marx/research/BABAB.pdf)
- Long-only low beta (bottom 20% of 60-month beta, VW, annual rebalance) [computed: French data]:

| Period | CAGR (mkt) | Vol (mkt) | SR (mkt) | MaxDD (mkt) |
|---|---|---|---|---|
| 1963-2009 | 10.2% (9.7%) | | | |
| 2010-2026 | 11.6% (14.0%) | 11.4% (14.9%) | 0.90 (0.87) | -16.8% (-24.8%) |
| 2020-2026 | 9.2% (14.7%) | | | |

- The high-beta quintile returned 25.4% CAGR in 2020-2026, a headwind for low-risk tilts.
- Long-only low variance (bottom 20% of 60-day variance, VW, monthly rebalance) [computed: French data]: 2010-2026 CAGR 14.1% vs 14.0% for the market, vol 12.2%, SR 1.03, maxDD -17.7%. 2020-2026 CAGR 13.7% vs 14.7%.

**Size**
- SMB [computed: French data]: 1963-2009 mean 3.34%/yr, SR 0.31. 2010-2026 -1.04%/yr. 2015-2026 -2.11%/yr. 2024 -11.2%, 2025 -7.5%.
- Long-only smallest 30% (VW) 2010-2026: CAGR 11.7% vs 14.0%. Smallest 10%: 9.3%.
- Jensen, Kelly & Pedersen (2023): size and low-leverage are the only themes with a replication rate below 50% — [JKP publisher version](https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf)
- Israel & Moskowitz (2013): the long side generates almost all of the size premium — [IDEAS/RePEc](https://ideas.repec.org/a/eee/jfinec/v108y2013i2p275-301.html)

### Inferences
- For a long-only site, the most defensible "fundamental" tilt is profitability or quality, which needs annual fundamentals (operating profit, book equity). That data is not in free daily bars, though it can be partly proxied by quality ETFs (e.g. QUAL) or ETF holdings.
- Low-volatility selection needs only daily bars (60-day or 1-year volatility), rebalances monthly, and gave market-like returns with smaller drawdowns since 2010. It suits a "defensive" bot, but should not be sold as a return-booster: low-beta lagged by 2.6%/yr.
- Value is a regime bet with decade-long drawdowns. Small-cap tilts have had no premium since 2010 and should not be expected to deliver one.
- Combining value, momentum and profitability gave the best historical net spread (Novy-Marx & Velikov, 0.99%/month long-short), which argues for multi-signal bots over single-anomaly bots.

### Gaps
- Long-only QMJ and BAB-equivalent returns (e.g. AQR's quality-sorted decile portfolios) for 2010-2026 were not computed.
- Robeco and Research Affiliates long-only low-vol live track records were not retrieved.

## 4. Short-term reversal (1-week / 1-month)

### Takeaway
One-month reversal looks profitable gross in equal-weighted, small-cap portfolios. Even gross, it has been dead in value-weighted factor form since 2010: ST_Rev averaged +0.5%/yr in 2010-2026 and -4.3%/yr in 2020-2026, with 2025 at -18.4%. At about 90% monthly turnover it loses money net of costs:
- Novy-Marx & Velikov: gross +0.37%/month, net -1.28%/month.
- Only institutional-style large-cap implementations with turnover controls were reported net-profitable, and only through 2009.

### Cited Findings
- ST_Rev factor (long-short, 2x3 sort on prior-month return) [computed: French data, gross]:

| Period | Mean | SR | MaxDD |
|---|---|---|---|
| 1963-2009 | 6.42%/yr | 0.58 | |
| 2010-2026 | 0.47%/yr | 0.04 | -41.5% |
| 2020-2026 | -4.27%/yr | -0.32 | |

- ST_Rev calendar years: 2024 -8.2%, 2025 -18.4%.
- Long-only prior-month loser decile [computed: French data, gross]:
  - Equal-weighted: 1963-2009 CAGR 26.3% vs 9.7% for the market. 2010-2026: 4.2% vs 14.0%. 2015-2026: 1.0%. The historical EW figure is inflated by bid-ask bounce and microcaps.
  - Value-weighted: 2010-2026 CAGR 12.8% vs 14.0%, with 28% volatility and -52% maxDD.
- Novy-Marx & Velikov (1963-2013): short-run reversals gross 0.37%/month, turnover 90.9%/month, costs 1.65%/month, net -1.28%/month (t=-6.02). Industry-relative reversals net -0.80%/month. The low-volatility industry-relative reversal variant had gross 1.25% and net +0.19% (t=1.41, insignificant) — [Novy-Marx & Velikov](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)
- Frazzini, Israel & Moskowitz: short-term reversals "do not survive trading costs at reasonable size". Global break-even fund size is about $17bn, vs $122bn for momentum — [AQR working paper](https://www.aqr.com/Insights/Research/Working-Paper/Trading-Costs-of-Asset-Pricing-Anomalies)
- de Groot, Huij & Zhou (2012, J. Banking & Finance 36(2):371-382), US 1990-2009:
  - Reversal strategies earned 30-50 bps per week net of costs when restricted to large, liquid stocks (net profitability limited to roughly the largest 100 stocks) with turnover-limiting rules.
  - Critics note the cost model assumed about $1m trades.
  - Sources: [EUR repository](https://repub.eur.nl/pub/25718); [CXO Advisory summary](https://www.cxoadvisory.com/technical-trading/short-term-reversal-and-trading-friction/)
- Lou, Polk & Skouras (2019, JFE): reversal profits accrue entirely intraday and momentum profits overnight ("tug of war") — [LSE PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)

### Inferences
- A paper-call site can ignore commissions, but it should still model spread and slippage. With realistic costs, 1-week or 1-month reversal on anything but mega-caps is a losing proposition, and even the gross value-weighted factor has had no premium since 2010.
- If any reversal bots are run, restrict them to S&P 100-type names and use a large-cap, low-vol, industry-relative design. Label them experimental.
- Reversal is price-only (daily bars suffice).

### Gaps
- No post-2010 study was found showing net-profitable short-term reversal in US large caps.
- Weekly (5-day) reversal was not computed separately; French data only provides the 1-month version.

## 5. Sector/industry rotation and ETF momentum (Faber tactical asset allocation, Antonacci dual momentum)

### Takeaway
Trend-following and dual-momentum ETF rules mainly cut drawdowns, not raise returns, and their out-of-sample record since publication is mediocre in a strong bull market:
- A 10-month-SMA timing rule on the US market cut maxDD from -50% to -18% over 2006-2026, but compounded at 9.6% vs 11.2% for buy-and-hold, and 8.9% vs 13.3% over 2015-2026 [computed].
- Antonacci's GEM specification "regressed to the median" out of sample.
- Monthly industry momentum is too high-turnover to survive costs at stock level.

### Cited Findings
- Faber's GTAA (2007; updated 2013): a 10-month SMA rule across asset classes. The original paper used data through 2005; the 2013 update reported 2006-2012 out-of-sample outperformance of more than 2 pp/yr with single-digit drawdowns (blog summary of Faber's update) — [blog mirror of 2013 update](https://transvaal-titian.blogspot.com/2013/06/qtaa-update-global-tactical-510-mebane.html). This is contradicted for 2009-2012 by a reproduction of Faber's own table showing timing trailing buy-and-hold in every year 2009-2012 (e.g. 1.26% vs 11.57% in 2012) — [Canadian Couch Potato](https://canadiancouchpotato.com/2013/12/30/the-failed-promise-of-market-timing/)
- Faber (2018, Journal of Portfolio Management), "Revisited 10 Years Later", reviews the 11 out-of-sample years. Exact out-of-sample figures were not retrieved; a secondary summary quotes 9.8% to 11.3% for the multi-asset version without clarifying the period — [search result summary of etf.com Swedroe article](https://www.etf.com/sections/index-investor-corner/swedroe-why-financial-trends-persist)
- 10-month SMA timing of the US total market (in the market when the index is above its 10-month SMA, else T-bills, monthly) [computed: French data, gross]:

| Period | Timing CAGR / vol / SR / MaxDD | Buy-and-hold CAGR / vol / SR / MaxDD | Notes |
|---|---|---|---|
| 1964-07 to 2005 | 10.2% / 11.9% / 0.40 / -24.3% | 10.5% / 15.5% / 0.35 / -46.5% | |
| 2006 to 2026-10 | 9.6% / 10.6% / 0.76 / -17.6% | 11.2% / 15.5% / 0.65 / -50.3% | about 30 switches, invested 80% of months |
| 2015-2026 | 8.9% / / 0.63 / | 13.3% / / 0.76 / | |

- Antonacci dual momentum (GEM): Resolve Asset Management (2019) re-tested 1,226 parameter variants. The original specification's out-of-sample results (1950-1973 and 2012-2018) "regressed to the median", consistent with in-sample luck. They recommend ensembles over a single specification — [Advisor Perspectives](https://www.advisorperspectives.com/articles/2019/05/06/global-equity-momentum-a-craftsmans-perspective)
- GEM results depend heavily on the currency base and hedging for non-US investors — [Harvest/Antonacci](https://www.hvst.com/posts/dual-momentum-for-non-us-investors-w57TlxOr)
- Industry momentum, stock-level, monthly: net -0.29%/month after 1.22%/month costs at 90% turnover (1963-2013) — [Novy-Marx & Velikov](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)
- A 2025 independent test of GTAA with a 200-day SMA (Jan 2006-Mar 2025) found out-of-sample results weaker than in-sample (practitioner blog) — [Concretum Group](https://concretumgroup.substack.com/p/global-tactical-asset-allocation)

### Inferences
- Sector-ETF momentum and trend rules are ideal for daily-bar bots: there are few instruments (11 SPDR sectors, broad asset-class ETFs), turnover is low (monthly signals, about 1-2 switches per year for single-asset trend), there is no shorting, and ETF spreads are tight.
- Their value is risk control (drawdown roughly halved). In 2010-2026 they cost about 3-5%/yr vs buy-and-hold.
- Use ensembles of lookbacks (e.g., 3/6/9/12 months, multiple SMA lengths) rather than one optimised specification, per the Resolve results.
- For a £-denominated account, note GBP/USD FX effects on US-ETF returns (relevant to the GEM currency finding).

### Gaps
- No primary source was found for GEM or GTAA live performance after 2018.
- Sector-ETF relative-momentum (e.g., top 3 of 11 sector SPDRs) out-of-sample results were not found in peer-reviewed sources.

## 6. Calendar effects: turn-of-the-month, pre-FOMC, pre-holiday, Halloween/Sell-in-May, overnight vs intraday

### Takeaway
On 2015-2026 US data, most classic calendar effects are statistically gone [computed from French daily and monthly data]:
- turn-of-the-month: t=0.08;
- Halloween: Nov-Apr ≈ May-Oct;
- pre-FOMC drift: reported to have disappeared after 2015.

The pre-holiday effect is still positive but statistically weak and only about 9 days a year. The overnight-vs-intraday split persists in SPY data through 2023, but it cannot be harvested after trading costs (ETF products built on it closed in 2023).

### Cited Findings
**Turn-of-month (TOM)** [computed: French daily data]. TOM = last trading day plus the first 3 trading days of the month (about 19% of days).

| Period | TOM mean daily excess return | Other days | t (difference) | Share of total excess return from TOM |
|---|---|---|---|---|
| 1926-1989 | 0.156% | 0.000% | 7.84 | |
| 1990-2014 | 0.090% | 0.018% | 1.99 | 54% |
| 2000-2014 | | | 1.07 | |
| 2015-2026 | 0.052% | 0.047% | 0.08 | 20% (≈ its share of days) |

- A TOM-only strategy (cash otherwise) compounded 4.4%/yr vs 13.4% buy-and-hold in 2015-2026.

**Pre-holiday** [computed: French daily data]. Day before a weekday market closure.

| Period | n | Pre-holiday mean | Other days | t | Hit rate |
|---|---|---|---|---|---|
| 1990-2014 | 217 | 0.099% | 0.029% | 1.05 | |
| 2015-2026 | 111 | 0.136% | 0.045% | 1.15 | 68% |
| 2020-2026 | 65 | 0.213% | 0.045% | 1.87 | |

- None of the post-1990 differences are significant at 5%.

**Halloween / Sell-in-May** [computed: French monthly market excess returns].

| Period | Nov-Apr mean monthly | May-Oct mean monthly | t |
|---|---|---|---|
| 1927-1989 | 0.93% | 0.39% | 1.27 |
| 1990-2014 | 1.08% | 0.17% | 1.82 |
| 2015-Oct 2026 | 0.96% | 1.00% | -0.05 |

**Halloween / Sell-in-May: literature**
- Bouman & Jacobsen (2002): 37 markets, 1970-1998. Zhang & Jacobsen (2021, J. International Money & Finance): 62,962 index observations worldwide, the effect is present "everywhere and all the time" — [IDEAS/RePEc](https://ideas.repec.org/a/eee/jimfin/v110y2021ics0261560620302242.html)
- Maberly & Pierce: in the US the effect disappears once October 1987 and August 1998 are excluded — [CFA Institute blog](https://blogs.cfainstitute.org/investor/2016/04/12/dumb-alpha-sell-in-may-and-go-away)

**Pre-FOMC drift**
- Lucca & Moench: about 40 bps on press-conference FOMC days in the post-2011 period, similar to the original sample (NY Fed, 2018) — [Liberty Street Economics](https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html)
- Kurov, Wolfe & Gilbert (2021, Finance Research Letters 40): extending to Dec 2019, the pre-FOMC drift "essentially disappeared after 2015", with and without press conferences — [IDEAS/RePEc](https://ideas.repec.org/a/eee/finlet/v40y2021ics1544612320315956.html). Ben Dor & Rosa (2019) found no change.
- Ignatieva & Ohashi (Applied Economics, 2025): a drift exists but the effect of press-conference announcements is short-lived — [IDEAS/RePEc](https://ideas.repec.org/a/taf/applec/v57y2025i17p2021-2037.html)

**Overnight vs intraday**
- Lou, Polk & Skouras (2019, JFE): across 14 strategies, profits are earned either entirely overnight (momentum and others) or entirely intraday (reversal and others). Trading costs make harvesting "much less attractive" — [LSE PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)
- Their May 2026 version reports SPY average quarterly overnight return of 1.84% vs intraday 0.21% (core TAQ sample 1993-2023). Smoothed past overnight returns negatively forecast quarterly market returns — [LPS 2026 PDF](https://personal.lse.ac.uk/POLK/research/LPS_ClientelePerspectiveOnEquityPremium_20260603.pdf)
- The NightShares 500 and 2000 ETFs (NSPY, NIWM), which held overnight futures exposure, stopped trading on 31 July 2023 after failing to gather assets and underperforming — [ETF Stream](https://www.etfstream.com/news/blackout-for-night-effect-etfs)
- Trading costs wipe out the overnight anomaly (practitioner study) — [Alpha Architect 2020](https://alphaarchitect.com/2020/06/trading-costs-wipe-out-the-overnight-return-anomaly/)
- The anomaly has been "more of a curiosity" since 2009 (practitioner) — [Falkenstein Substack](https://efalken.substack.com/p/the-equity-overnight-anomaly-etfs)

**Day of week** [computed: French daily data, 2015-2026]
- Mean daily market excess return: Monday 0.062%, Tuesday 0.049%, Wednesday 0.082%, Thursday 0.010%, Friday 0.038%. There is no negative Monday effect.

### Inferences
- Calendar bots need only daily bars plus exchange-holiday and FOMC calendars. They are cheap to build but should be framed as "educational/null-hypothesis" bots: the 2015-2026 data shows no reliable edge for TOM or Halloween.
- Pre-holiday is the only one still positive (about +0.09% per event over normal days), worth roughly 0.8%/yr gross if held only those days, and statistically fragile.
- Overnight-only holding (buy close, sell open) needs open prices (available in daily OHLC bars). It doubles round-trips per day, so spreads dominate. Not recommended except as a tracked experiment.

### Gaps
- No primary 2020-2026 study was found on pre-FOMC drift.
- The pre-holiday and TOM results here are the researcher's own computations from French data, not peer-reviewed.
- Overnight/intraday returns for 2024-2026 were not computed: French data lacks open prices.

## 7. Post-publication decay: how many anomalies survive and how much returns shrink

### Takeaway
Anomaly returns shrink by about one-quarter out of sample and by more than half after publication (McLean & Pontiff: 26% and 58%). About 35% (HXZ, VW with microcaps controlled) to 82% (JKP Bayesian) of anomalies "replicate" depending on method, but replicated magnitudes are smaller. After realistic costs, post-publication decay and the modern (post-2000s) trading era, the average anomaly's expected long-short return is about 4 bps/month, the best about 10 bps, and combinations about 20 bps/month (Chen & Velikov 2023).

### Cited Findings
**McLean & Pontiff (2016, JF 71(1):5-32)**
- Based on 97 predictors: "Portfolio returns are 26% lower out-of-sample and 58% lower post-publication."
- 32% (58% - 26%) is attributed to publication-informed trading; 26% is an upper bound on data-mining effects.
- Average monthly long-short return: 0.582% in-sample, 0.402% out-of-sample pre-publication, 0.264% post-publication.
- Average gap from sample-end to publication: 56 months.
- Post-publication declines are larger for predictors with higher in-sample returns and for those concentrated in liquid, low-idiosyncratic-risk stocks. Trading volume and the short-interest gap rise after publication.
- Sources: [JF PDF via Gwern](https://www.gwern.net/doc/economics/2016-mclean.pdf); [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32)

**Hou, Xue & Zhang (2020, RFS 33(5):2019-2133), "Replicating Anomalies"**
- 452 anomalies. With microcaps mitigated (NYSE breakpoints, value-weighting), 65% fail |t| ≥ 1.96, and 82% fail at t ≥ 2.78.
- Replicated anomalies have much smaller magnitudes than originally reported. Microcaps are about 3% of market equity.
- Source: [NBER w23394](https://nber.org/papers/w23394)
- Critique (Chen & Zimmermann, FEDS 2021-037): the failure rate drops to 43.1% under an alternative hurdle — [Fed FEDS 2021-037](https://www.federalreserve.gov/econres/feds/files/2021-037pap.pdf)

**Jensen, Kelly & Pedersen (2023, JF 78(5)), "Is There a Replication Crisis in Finance?"**
- 153 factors in 93 countries.
- US replication rate: 55.6% (OLS, comparable to HXZ's 35%), 61.3% after adjustment, and 82.4% under a Bayesian model with multiple-testing control. The global rate is also 82.4%.
- Posterior false discovery rate 0.1%; expected fraction of true factors 94%.
- More than 50% replication in 11 of 13 themes; the exceptions are low leverage and size.
- Higher in-sample alpha predicts higher out-of-sample alpha, but "there appears to be some decay of the strongest factors that could be due to arbitrage or data mining."
- Jacobs & Müller (2020): "the United States is the only country with a reliable post-publication decline."
- Sources: [JKP publisher version](https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf); data at jkpfactors.com

**Chen & Zimmermann**
- "Publication Bias and the Cross-Section of Stock Returns" (FEDS 2018-033): across 156 hedge portfolios, publication-bias-adjusted returns are only 12% smaller than in-sample returns. Post-publication returns are about 50% smaller, implying mispricing that gets arbitraged rather than pure data mining — [Fed FEDS 2018-033](https://www.federalreserve.gov/econres/feds/files/2018033pap.pdf)
- "Open Source Cross-Sectional Asset Pricing" (Critical Finance Review, 2022): reproduces nearly all of 319 published predictors with public code and data (openassetpricing.com) — [Fed page](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm)
- Chen & Lopez-Lira (2024 working paper): post-sample means are 53% of in-sample for published anomalies vs 51% for data-mined signals, a modest advantage for peer review — [arXiv](https://arxiv.org/html/2212.10317v5)

**Chen & Velikov (2023, JFQA 58(3):968-1004), "Zeroing In on the Expected Returns of Anomalies"**
- 204 anomalies. After effective bid-ask spreads, post-publication decay and the modern trading era (early 2000s onward), the average anomaly's net expected return is "a measly 4 bps per month".
- The strongest anomalies reach about 10 bps/month; combination strategies about 20 bps/month.
- Price impact is excluded, so these may still overstate net returns.
- Source: [Cambridge/JFQA](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/zeroing-in-on-the-expected-returns-of-anomalies/945133D5A3ECEEAF466AEE91551FD225)

**Consistent with the above [computed: French data, gross long-short means, 1963-2009 vs 2010-2026]**

| Factor | 1963-2009 | 2010-2026 | Decline |
|---|---|---|---|
| Momentum | 8.65% | 2.85% | -67% |
| ST reversal | 6.42% | 0.47% | -93% |
| HML | 5.00% | -0.35% | -107% |
| SMB | 3.34% | -1.04% | -131% |
| RMW | 3.41% | 1.57% | -54% |
| CMA | 3.87% | 0.68% | -82% |

- Over the same windows, AQR BAB fell from 8.1% to 6.3% and QMJ from 4.3% to 3.1%.

### Inferences
- Planning assumption for bot design: any published anomaly's future gross edge is about 40-50% of its paper value, and net edge for a small retail-style account is near zero for high-turnover signals.
- The most durable edges are low-turnover (value, profitability, investment), have large capacity, or are risk-management oriented (trend filters, volatility scaling).
- Running "100 bots" on overlapping published signals mostly produces correlated bets on 4-6 underlying themes (momentum, value, quality/profitability, low-risk, trend). Bot outputs should be clustered by theme before claiming diversification, since JKP show factors cluster into about 13 themes.

### Gaps
- No post-2020 replication of McLean & Pontiff's decay estimates was found.
- Chen & Velikov's results are for long-short portfolios. No equivalent net-return study for long-only versions was found.

## 8. Strategy summary for bot design (returns, risk, holding period, turnover, data needs, shorting)

### Takeaway
No published equity anomaly, long-only and after costs, comes close to the user's target of £1,000/month on £10,000 (about 120%/yr):
- Realistic long-only anomaly portfolios compounded about 9-19%/yr gross in 2010-2026, with 11-28% volatility and 17-50% drawdowns.
- The excess over the market is typically -3% to +4%/yr before costs.

The best long-only candidates for daily-bar bots:
- top-decile 12-1 momentum with buffers and crash filters;
- low-volatility selection (risk reduction);
- sector or asset-class trend filters (drawdown control).

Profitability/quality is the best fundamental tilt but needs fundamental data. PEAD, short-term reversal and calendar effects should be treated as low or no edge.

### Cited Findings
Figures are value-weighted unless stated, 2010-Oct 2026, gross. Market CAGR over the same period was 14.0% (vol 14.9%, maxDD -24.8%) [computed: French data unless otherwise cited].

| Strategy (long-only implementation) | CAGR 2010-26 | Vol | SR | MaxDD | Holding / rebalance | One-sided turnover | Data needed | Needs shorting for the paper version? |
|---|---|---|---|---|---|---|---|---|
| Top-decile 12-1 momentum (VW) | 16.7% | 22.6% | 0.74 | -31.2% | Monthly | about 35%/month for decile long-short ([NM&V](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)) | Daily/monthly prices only | Paper is long-short. About half the profit comes from the long side ([Israel & Moskowitz](https://ideas.repec.org/a/eee/jfinec/v108y2013i2p275-301.html)) |
| Top-decile momentum (EW) | 12.5% | 22.3% | 0.58 | -36.8% | Monthly | Higher; EW costs 2-3x VW ([NM&V](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)) | Prices | Same |
| 52-week-high momentum | n/a (not computed) | | | | 6-month holding in paper | | Prices | Paper is long-short, about 0.45%/month (1963-2001) ([G&H](https://scispace.com/pdf/the-52-week-high-and-momentum-investing-4u9j16d52p.pdf)) |
| High operating profitability, top 10% | 16.1% | 15.1% | 0.98 | -19.5% | Annual (June) | about 2%/month, gross profitability LS ([NM&V](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)) | Annual fundamentals | No; works long-only |
| High operating profitability, top 30% | 15.2% | 14.6% | 0.95 | -24.8% | Annual | Low | Fundamentals | No |
| Value, top 30% book-to-market | 13.8% | 19.4% | 0.69 | -38.4% | Annual | about 3%/month LS ([NM&V](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)) | Fundamentals | Long side is about 60% of the premium |
| Low variance, bottom 20% | 14.1% | 12.2% | 1.03 | -17.7% | Monthly | Moderate (not measured) | Prices | No (BAB needs leverage and shorts) |
| Low beta, bottom 20% | 11.6% | 11.4% | 0.90 | -16.8% | Annual | Low | Prices | No |
| Small size, bottom 30% | 11.7% | 20.9% | 0.57 | -37.9% | Annual | Low | Prices × shares | No |
| 1-month reversal losers (VW) | 12.8% | 28.1% | 0.52 | -52.0% | Monthly or weekly | about 91%/month; net -1.28%/month LS ([NM&V](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)) | Prices | Paper is long-short |
| 10-month SMA timing, US market | 9.3% | 11.2% | 0.72 | -17.6% | Monthly; about 1.5 switches/yr | Very low | Prices | No |
| Turn-of-month only (2015-26) | 4.4% | 7.6% | n/a | n/a | 4 days/month | 24 round-trips/yr | Daily prices | No |
| PEAD (SUE / CAR3) | No US long-only series found | | | | About 60-day holding in classic studies | About 35%/month; SUE net 0.26%/month, insignificant ([NM&V](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)) | Earnings dates plus EPS surprises | Long-short in paper; edge now confined to microcaps ([Martineau](https://cfr.ivo-welch.info/published/papers/martineau2021rest.pdf)) |

- Long-short factor Sharpe ratios 2010-2026 for reference: UMD 0.22, HML -0.03, SMB -0.11, RMW 0.19, CMA 0.09, ST_Rev 0.04 [computed: French data]; QMJ 0.30, BAB 0.75 [computed: AQR data].

### Inferences
- On £10,000 the long-only anomaly portfolios above imply expected gains of roughly £75-£150/month gross in a typical year, assuming a 9-18% CAGR. Single years can swing from about -40% to +60% (e.g., top-decile momentum: -12.5% in 2022, +59.1% in 2024).
- The £1,000/month target needs about 120%/yr. Nothing in this literature supports that without leverage, concentration and correspondingly high ruin risk. The site should present targets as excess-vs-benchmark and drawdown metrics instead.
- Free daily bars (e.g., Yahoo/Stooq) typically omit delisted stocks. Survivorship bias will inflate backtests of momentum, reversal and small-cap bots relative to the CRSP-based figures here. Bots should be validated on forward paper performance and against a SPY benchmark.
- A practical portfolio for a £10k paper account is 15-30 equal-sized positions (about £330-£670 each), limited to liquid NYSE/NASDAQ names (e.g., top 1,000 by market cap) to keep spread costs near the large-cap levels in Novy-Marx & Velikov. This is a judgement, not a sourced figure.
- Strategies that need fundamentals (value, profitability, quality, PEAD-SUE) need an extra data source beyond free daily bars. Momentum, 52-week-high, residual momentum, low volatility, trend/SMA, sector-ETF rotation, reversal and calendar bots can all run on daily OHLC bars.

### Gaps
- No peer-reviewed study gives the minimum number of stocks needed to capture each factor in a small long-only portfolio.
- 52-week-high and residual-momentum long-only results for 2010-2026 were not computed (not in French data).
- Long-only net-of-cost estimates for a retail-size (about £10k) account were not found in the literature. The values above are gross.
- GBP/USD currency effects on a £-denominated account were not analysed.
