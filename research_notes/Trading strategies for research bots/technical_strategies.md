# Technical and Short-Horizon Trading Strategies on US Shares and ETFs: Published Evidence (trend following, breakouts, mean reversion, gaps, pairs, patterns, stops, retail results)

Scope note: These notes are for building rule-based scanner bots on a site (iMoneyPilot) that uses daily OHLCV bars and long-only paper buys. A call counts as a win if price hits its target before its stop within a time limit. Each finding is labelled as an in-sample backtest, out-of-sample (OOS) test, post-publication test, or live/index result where the source makes this clear. Research date: Dec 2026.

---

## 1. Time-series momentum / trend following (TSMOM, MA timing): returns, Sharpe, drawdown reduction, 2010s drought, 2022 rebound, 2023-2025

### Takeaway
Diversified multi-asset trend following (futures across about 58-67 markets, long and short) has the strongest long-run evidence of any technical rule. Over 1880-2016 it was positive in every decade, with a net-of-fee Sharpe of about 0.76. Live CTA indices, however, made roughly 0% a year from 2009 to 2018, had a big win in 2022 (SG Trend +27%), then had their second-worst drawdown since 2000 (-20.4%, May 2024 to May 2025). On a single US equity index, the 10-month moving-average rule mainly cut drawdowns rather than raising returns, and after-cost, data-snooping-adjusted tests (Zakamulin) find weak or no outperformance after about 1932-1942.

### Cited Findings
**Moskowitz, Ooi & Pedersen (2012, JFE), in-sample 1985-2009**
- Universe: 58 liquid futures and forwards (equity indexes, currencies, commodities, bonds). Main rule: 12-month lookback, 1-month holding. Each position is sized to 40% ex-ante volatility, which gives the equal-weighted TSMOM factor about 12% annual volatility over 1985-2009 — [MOP 2012 PDF](https://fairmodel.econ.yale.edu/ec439/jpde.pdf)
- The diversified TSMOM portfolio had "a Sharpe ratio greater than one on an annual basis, or roughly 2.5 times the Sharpe ratio for the equity market portfolio," with little correlation to passive benchmarks — [MOP 2012 PDF](https://fairmodel.econ.yale.edu/ec439/jpde.pdf)
- Alpha against market, SMB, HML and UMD was about 1.58% per month (4.75% per quarter). It loads positively on cross-sectional momentum (UMD) — [MOP 2012 PDF](https://fairmodel.econ.yale.edu/ec439/jpde.pdf)
- Returns persist for 1-12 months, then partly reverse. 12-month TSMOM profits were positive for every contract examined — [SSRN abstract](https://papers.ssrn.com/abstract=2089463); [AQR dataset page](https://www.aqr.com/insights/datasets/time-series-momentum-original-paper-data)

**Hurst, Ooi & Pedersen (2017, Journal of Portfolio Management), "A Century of Evidence on Trend-Following Investing": simulated 1880-2016, mostly OOS relative to MOP**
- Universe: 67 markets. Equal-weighted 1-, 3- and 12-month TSMOM signals, 10% annual volatility target, simulated transaction costs, and 2-and-20 fees with a high-water mark subtracted. "The first 10 decades of data is out-of-sample evidence relative to the literature" — [Hurst et al. 2017 PDF](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)
- Positive returns in every decade. Each of the 1-, 3- and 12-month signals was positive in every decade. Lagging the signal by one month makes performance worse, "especially for the shorter-term signals" — [Hurst et al. 2017 PDF](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)
- The average single-market TSMOM Sharpe is only about 0.4. Diversification across markets produces the portfolio result — [Hurst et al. 2017 PDF](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)
- Positive in 8 of the 10 largest 60/40 drawdowns since 1880 (those averaged about 15 months peak to trough). It may do poorly in very fast crashes such as 1987 — [Hurst et al. 2017 PDF](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)
- Average cross-asset correlations "increased meaningfully from late 2008 until the middle of 2014" (risk-on/risk-off). This hurts trend diversification — [Hurst et al. 2017 PDF](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)
- Net-of-fee Sharpe was about 0.76-0.77, with near-zero correlation to US stocks and bonds. The lowest decade net return was +1.6% (the decade starting 1910) — [Alpha Architect summary](https://alphaarchitect.com/2018/02/time-series-momentum-aka-trend-following-the-historical-evidence/); [2014 version, TrendFollowing.com](https://www.TrendFollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf). A search summary of the 2017 version gives an 11.0% annualized excess return gross of fees and net of costs. I could not verify this against the paper's image tables.

**Challenge to TSMOM**
- Huang, Li, Wang & Zhou (2020, JFE) used the MOP dataset for 1985-2015. Asset-by-asset regressions show "little evidence" of TSMOM in or out of sample. The pooled t-stat of 4.34 is below bootstrap 5% critical values (12.53 parametric, 4.83 nonparametric). The TSMOM strategy's performance is "virtually the same" as a strategy based on historical sample means that needs no predictability — [Alpha Architect](https://alphaarchitect.com/2020/03/30/an-empirical-challenge-for-trend-following/); [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:135:y:2020:i:3:p:774-794)

**Live and index performance, 2009-2025**
- SG Trend Index from 2009 to 2018: 0.4% annualized, 21.8% maximum drawdown, MAR 0.02. Over the following four years it made 12.7% annualized (practitioner blog, secondary) — [Price Action Lab](https://www.priceactionlab.com/Blog/?p=68040)
- The Barclay CTA Index's Sharpe ratio since March 2009 has been "essentially zero (0.1 +/- 0.3 s.e.)" (2019 paper) — [Babbedge & Kerson 2019, CME](https://www.cmegroup.com/education/files/trends-not-dead-babbedge-kerson-2019.pdf)
- Newedge Trend Index from Jan 2009 to Jun 2013: -0.8% annualized — [UCC working paper 2014](https://www.ucc.ie/en/media/research/centreforinvestmentresearch/wp/TrendFollowingFeb2014.pdf)
- AQR says the weak 2010s were mainly because market moves were smaller than usual ("more muted"), not because trends had disappeared — [AQR, "You Can't Always Trend When You Want"](https://www.aqr.com/Insights/Research/White-Papers/You-Cant-Always-Trend-When-You-Want)
- One CFM piece reports the SG Trend Index returned "nearly 130%" cumulative over 2010-2020. This conflicts with the 0.4%-a-year figure for 2009-2018, and I could not reconcile the two — [CFM "Lucking Up"](https://www.cfm.com/wp-content/uploads/2022/12/187-Lucking-Up.pdf)
- 2022: SG Trend Index +27.3%, its best year. The SG CTA Index made about 20.1-20.2% (the article gives both figures) — [Hedgeweek](https://hedgeweek.com/news/trend-followers-turn-leaders-ctas-deliver-record-returns-2022)
- SG Trend Index made +20.9% in 2008 and +27.4% in 2022, while MSCI ACWI fell 42.2% and 18.4%. From May 2024 to May 2025 it fell 20.4%, the second-largest drawdown since 2000. It has had 16 drawdowns of more than 10% since 2000, roughly every 18-24 months. Cambridge Associates (Aug 2025) concludes the strategy is "not structurally broken" but cyclical — [Cambridge Associates](https://publishedresearch.cambridgeassociates.com/?p=19140)
- SG Trend Index: about +2.6% in 2024 and -10.48% in H1 2025 (to Jun 26) — [Alternatives Watch](https://www.alternativeswatch.com/2025/07/01/trend-following-hedge-funds-loss-h1-societe-generale-index/). The trailing 12 months to Dec 2025 were about +2.39%, so 2025 was roughly flat to slightly positive after a deep H1 loss (inferred from a trailing figure) — [Top Traders Unplugged](https://www.toptradersunplugged.com/?p=20381)

**Moving-average timing on US equities (Faber; Zakamulin)**
- Faber's rule: hold the index when the month-end price is above its 10-month SMA, otherwise hold cash or bonds. A summary of Faber's work gives these S&P figures for 1840-2011: buy-and-hold 8.77% with 16.54% volatility, timing 9.33% with 11.47% volatility. Faber's five-asset portfolio for 1973-2011 had a max drawdown of -9.56% versus -46.00% for buy-and-hold (that is the multi-asset portfolio, not the S&P alone). The results exclude taxes, commissions and slippage, and Faber notes that choosing 10 months may involve data snooping — [Juniata Voices summary](https://admissions.juniata.edu/offices/juniata-voices/media/andrew-and-castro.pdf); [CXO Advisory](https://www.cxoadvisory.com/technical-trading/long-term-outperformance-from-trends-defined-by-moving-averages)
- SMA10 timing across five asset classes made 10.5% vs 9.9% annualized for buy-and-hold (1973-2012) — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/long-term-outperformance-from-trends-defined-by-moving-averages)
- Zakamulin, using up to 155 years of S&P data: the improvement in risk-adjusted returns from timing rules comes mainly from the 1860-1942 subsample. One summary reports no statistically significant outperformance after 1932. Neither alternative MA weighting schemes nor alternative windows helped — [CXO summary](https://www.cxoadvisory.com/?p=27792); [CXO horse race](https://www.cxoadvisory.com/technical-trading/long-run-moving-average-horse-race-for-timing-the-u-s-stock-market); [SSRN 2677212](https://papers.ssrn.com/abstract=2677212)
- Zakamulin (J. Asset Management 2014): published MA-timing results carry "considerable data-mining bias" and ignore frictions. OOS tests with realistic costs give performance far below what is claimed — [Springer](https://link.springer.com/article/10.1057/jam.2014.25)

### Inferences
- The best-documented trend edge needs diversification across asset classes and both long and short positions. A long-only scanner on US shares and ETFs can capture only part of it: holding ETFs such as SPY, TLT, GLD, DBC and UUP when they are above trend gives the long half. The academic Sharpe figures (above 1 gross, about 0.76 net) do not carry over to single-instrument, long-only trades.
- Trend signals are slow (1-12 month lookbacks; lagging a signal by one month hurts). A trend bot needs time limits of months, not days. A 5-20 day "target before stop" window would mostly score noise.
- With a 10% vol target and a net Sharpe of about 0.76, the expected excess return is about 7-8% a year before leverage. That is far below 10% a month, the implied target of $1k a month on $10k (about 214% a year compounded).
- Live CTA results since 2009 (about 0 Sharpe in the 2010s, -20% in 2024-25) show that long stretches of flat or negative results are normal. Paper-call scoring over a few months will not tell a good trend bot from a bad one.

### Gaps
- I could not extract exact Exhibit 1 numbers (gross and net returns, volatility by decade) from the Hurst et al. PDF; the tables are images.
- I found no verified SG Trend Index annualized return or Sharpe for exactly 2010-2019, and no official calendar-2023 or calendar-2025 figures.
- I found no source giving the exact 1901-2012 S&P 500 drawdown for Faber's timing rule (often quoted as about -50% vs -83% for buy-and-hold, but not verified here).

---

## 2. Breakout strategies (Donchian, 52-week high, squeeze, Darvas, Turtle) and the classic technical-rule tests (BLL 1992, STW 1999, Bajgrowicz & Scaillet 2012, Park & Irwin 2007)

### Takeaway
On the DJIA, simple moving-average and trading-range-break (breakout) rules worked in-sample before about 1986. After data-snooping corrections and realistic costs they fail out of sample. From 1962 to 2011, no rule out of about 7,846 beats the index even with zero costs. The one credible long-only stock breakout result (buy all-time highs with a wide 10-ATR trailing stop) works by riding a small number of very large winners. It wins about 49% of the time, the average win is 2.56 times the average loss, and the average hold is about 305 days. That is the opposite of a short-time-limit, fixed-target design. I found no peer-reviewed evidence for squeeze, VCP or Darvas box breakouts.

### Cited Findings
**Brock, Lakonishok & LeBaron (1992, JF), in-sample DJIA 1897-1986**
- Tested 26 rules (variable and fixed moving averages, trading-range breaks) with bootstrap tests. Buy signals consistently produced higher and less volatile returns than sell signals, and returns after sell signals were negative. Transaction costs were not included — [IDEAS](https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html)
- Later work: Bessembinder & Chan (1998) argue BLL profits would be fully offset by transaction costs. Ready (2002) finds them spurious — [Urquhart, Gebka & Hudson review](https://eprints.soton.ac.uk/377140/1/Urquhart_How.pdf)

**Sullivan, Timmermann & White (1999, JF), using White's Reality Check**
- Universe of about 8,000 rule parameterizations (filters, MAs, support/resistance or channel breakouts, OBV) on DJIA 1897-1996 — [STW 1999 PDF](https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Sullivan_Timmermann_White.pdf)
- In the BLL sample (1897-1986), some rules still beat the benchmark after the data-snooping adjustment. The best BLL-universe rule over 1897-1996 was a 50-day MA with a 1% band, at 9.4% annualized. The best rule in the full universe made 17.17% a year but traded 6,310 times (63.1 a year), so its **break-even cost was only 0.27% per trade** — [STW 1999 PDF](https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Sullivan_Timmermann_White.pdf)
- **OOS 1987-1996:** the best BLL-universe rule made 8.63% with a Reality Check p-value of 0.154. The full-universe best made 14.41% with p = 0.341, even though its nominal p-value was 0.004. On S&P 500 futures (1984-1996) the p-values were 0.421 and 0.908. The authors conclude there is "scant evidence that technical trading rules were of any economic value during the period 1987-1996" and suggest cheaper computing and liquidity removed the patterns — [STW 1999 PDF](https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Sullivan_Timmermann_White.pdf)

**Bajgrowicz & Scaillet (2012, JFE), false discovery rate method on DJIA 1897-2011, 7,846 rules**
- One-way costs of only **16, 35 and 70 bps** remove all outperforming rules in 1897-1914, 1915-1938 and 1939-1962. **For 1962-1986, 1987-1996 and 1997-2011, no outperforming rules are detected even with zero transaction costs** — [Bajgrowicz & Scaillet PDF](https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Bajgrowicz_Scaillet.pdf)
- Persistence tests: an investor "would never have been able to select ex ante the future best-performing rules." Their conclusion is that public technical indicators "currently do not have predictive power that exceeds their transaction costs." Once costs are included, the best rules switch from 2-day to 250-day windows — [Bajgrowicz & Scaillet PDF](https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Bajgrowicz_Scaillet.pdf); [CFA Digest](https://rpc.cfainstitute.org/research/cfa-digest/2013/02/technical-trading-revisited-false-discoveries-persistence-tests-and-transaction-costs-digest)

**Park & Irwin (2007, J. Economic Surveys), meta-review**
- Of 95 "modern" studies, 56 found positive results, 20 negative and 19 mixed. Stock-market TA profits appear "at least until the early 1990s." Most studies suffer from data snooping, ex-post selection of rules, and problems estimating risk and costs — [IDEAS](https://ideas.repec.org/a/bla/jecsur/v21y2007i4p786-826.html)

**Long-only breakout on US stocks (all-time high plus ATR trailing stop)**
- Wilcox & Crittenden (2005, Blackstar Funds white paper, not peer reviewed): 24,000+ NYSE, AMEX and NASDAQ stocks including delisted ones (survivorship-bias free), Jan 1983-Dec 2004, with price and liquidity filters. Entry on a new all-time high, exit on a 10-ATR trailing stop, 0.5% round-trip cost. 18,000+ trades. **Win rate 49.3%; average win / average loss = 2.56; expectancy about 15.2% per trade; average hold 305 calendar days.** 17% of trades gained 50% or more and fewer than 3% lost 50% or more. ATR stops from 8 to 12 gave similar results; looser stops raised the win rate and lowered the win/loss ratio — [Wilcox & Crittenden 2005 PDF](https://www.cis.upenn.edu/~mkearns/finread/trend.pdf)
- Zarattini, Pagani & Wilcox (2025) update: survivorship-free liquid US stocks from 1950 to Nov 2024, 66,000+ simulated long-only trend trades. **Fewer than 7% of trades produce the majority of cumulative profits.** The profit distribution is stable in the 2005-2024 OOS period. The portfolio made a 15.19% CAGR with 6.18% alpha over 1991-2024 (gross). Costs make it "difficult to implement for portfolios under $1 million" without turnover control — [Concretum Group](https://concretumgroup.com/does-trend-following-still-work-on-stocks/)

**52-week high**
- George & Hwang (2004, JF): how close a stock is to its 52-week high predicts future returns better than past returns do. Long-short returns are about 0.45% a month (secondary sources), and they do not reverse in the long run. This is a long-short ranking result, not a breakout-entry test — [George & Hwang paper](https://www.bauer.uh.edu/tgeorge/papers/gh5-paper.pdf); [Alpha Architect](https://alphaarchitect.com/2014/11/the-secret-to-momentum-is-the-52-week-high)

**Donchian, Turtle and squeeze rules on stocks (non-academic)**
- A vendor blog finds Donchian channels work as trend rules on commodities and currencies but not on stocks. An inverted (mean-reversion) version did better on stocks — [Quantified Strategies](https://quantifiedstrategies.substack.com/p/donchian-breakout-strategy)
- A vendor test of 4,887 trades on a 20-period Donchian channel found a 35% win rate and called it ineffective. Whether costs were included is unclear — [Wikipedia citing StockChartPro](https://en.wikipedia.org/wiki/Donchian_channel)

### Inferences
- For short-horizon breakout bots (days to weeks, fixed target), the academic record is negative after about 1987 once costs and multiple testing are accounted for. The only robust stock breakout evidence needs wide trailing stops, no fixed profit target and holds of many months. A rule like "win if +X% before -Y% within N days" cuts off the right tail that produces the edge (under 7% of trades make most of the profit).
- If breakout bots are built anyway, use them as long-horizon "trend" calls (e.g. 52-week or all-time-high entry, 3-10 ATR trailing stop, time limit of 6-12 months or none). Expect a hit rate of about 35-50%, with value coming from the average win being much larger than the average loss.
- Running 100 bots is itself a data-snooping exercise (STW and Bajgrowicz & Scaillet are exactly about this). Any bot that "wins" in paper trading should be judged against a multiple-testing correction (Reality Check or FDR), or about 5 of 100 random bots will look significant at the 5% level by chance.

### Gaps
- I found no peer-reviewed tests of Bollinger/Keltner squeezes, volatility-contraction patterns, Darvas boxes or Turtle rules on US stocks after costs.
- I found no long-only, top-leg-only return figure for 52-week-high breakouts.
- BLL's headline buy-versus-sell annual return numbers (often quoted as about 12% vs -7%) were not verified from the primary text here.

---

## 3. Short-term mean reversion on stocks and ETFs (RSI(2), Connors pullbacks, N down days, IBS, Bollinger reversion, short-term reversal)

### Takeaway
There is a real structural basis for short-horizon mean reversion in index-level ETFs: S&P 500 daily autocorrelation turned negative in the 2000s, coinciding with ETF growth. Dip-buying rules (RSI(2) below 5-10 in an uptrend, IBS below 0.2, N down days) win often (about 70-75% in backtests) but have small edges. Average losses are often larger than average wins, market exposure is low (about 9-30% of the time), and costs or slippage can erase the edge. Evidence is mostly practitioner or vendor backtests without data-snooping correction. One independent 2016-2026 S&P test shows a thin edge: a 71% win rate but a 1.7% CAGR, and losing years in 2018-2020 and 2023. For individual stocks, the weekly reversal anomaly is mostly in illiquid names and is largely eaten by costs.

### Cited Findings
**Structural evidence (academic)**
- Baltussen, van Bekkum & Da (JFE, 2018/19): S&P 500 daily first-order autocorrelation was positive (around +0.05) from 1951, declined from the 1980s, switched sign during the 2000s and "remained negative ever since." The shift tracks the growth of index products (about 7% of S&P market cap) — [Baltussen, van Bekkum & Da PDF](https://personal.eur.nl/vanbekkum/2018%20JFE%20BaltussenVanBekkumDa.pdf)
- Lewellen: the S&P 500 and large-cap portfolios show stronger reversals (10-day slope -0.17) than individual micro-caps (-0.12). The sample period was not confirmed in my excerpt — [Lewellen PDF](https://faculty.tuck.dartmouth.edu/images/uploads/faculty/jonathan-lewellen/Autocorrelations.pdf)
- Avramov, Chordia & Goyal (2006, JF): the largest reversals and contrarian profits are in high-turnover, low-liquidity stocks, and "contrarian trading strategy profits are smaller than the likely transactions costs" — [IDEAS](https://ideas.repec.org/a/bla/jfinan/v61y2006i5p2365-2394.html)
- Counterpoint (EFMA 2011, "Another Look at Trading Costs and Short-Term Reversal Profits"): excluding small caps and using lower-turnover portfolio construction gives about 30-50 bps per week net of costs. This is long-short — [EFMA 2011 paper](https://efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2011-Braga/papers/0259_update.pdf)

**RSI(2) and Connors-style pullbacks (practitioner and vendor evidence)**
- Connors & Alvarez's 2008 book (*Short Term Trading Strategies That Work*) is the source of the RSI(2) rule. CXO Advisory notes the analyses are hypothetical, "apparently do not correct for data snooping bias, and do not test out of sample," so they likely overstate live results — [CXO Advisory](https://cxoadvisory.com/technical-trading/a-few-notes-on-short-term-trading-strategies-that-work)
- Independent backtest of the S&P 500 index, Oct 2016-Oct 2026 (post-publication OOS): long when RSI(2) is below 5 and price is above the 200-day SMA, exit on a close above the 5-day SMA (the test also had a short side). **73 trades; win rate 71.2%; average win +1.22% vs average loss -2.10%; profit factor 1.43; CAGR +1.7% vs buy-and-hold +13.5%; max drawdown -21.5% vs -35.0%.** The break-even win rate is about 63%. Losing years: 2018, 2019, 2020, 2023. Costs were 0.02% a side with no slippage — [Backtrex](https://backtrex.com/en/backtests/connors-rsi-2-sp-500)
- Vendor claim (Connors Research): an "RSI 25" SPY rule predicted short-term direction more than 91% of the time since 1993, and 96.77% of signals since 2009 were profitable. Most other ETF mean-reversion strategies "continued to perform." This has a commercial interest and gives no cost or drawdown details — [Connors Research Traders Journal](https://tradingmarkets.com/?p=1593757)
- Paid newsletter test of the "multiple days down" style rule on ES futures (1997 onward; more than half the record is post-publication): 74.41% winning trades, profit factor 2.48, about 9% market exposure — [Alpha Algo Trading Research](https://algotr.substack.com/p/this-simple-2009-strategy-still-wins)

**IBS (internal bar strength = (Close - Low)/(High - Low), computable from daily bars)**
- Pagonidis (2013), "The IBS Effect: Mean Reversion in Equity ETFs": next-day average return about +0.35% when IBS is below 0.2 and -0.13% when IBS is above 0.8. Reportedly consistent since the early 1990s (secondary report) — [arXiv 2306.12434 citing Pagonidis](https://arxiv.org/html/2306.12434v1)
- Pandey & Joshi (2023, arXiv) confirm IBS predicts close-to-close returns on country equity ETFs using recent data. A long-short ranked version beats the threshold version mainly because it is always in the market. Commissions, borrow and slippage could reduce performance, especially on the short side — [arXiv 2306.12434](https://arxiv.org/abs/2306.12434v1)

**Post-publication decay (general)**
- McLean & Pontiff (2016, JF): across 97 return predictors, returns are 26% lower out of sample and 58% lower after publication — [McLean & Pontiff PDF](https://Www.Gwern.net/doc/economics/2016-mclean.pdf)
- Jacobs & Müller: across 241 anomalies in 39 markets, the US is the only country with a reliable post-publication decline — [Jacobs & Müller PDF](https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/seminars/papers-fin-acc-res-seminars/17s/jacobs.pdf)

### Inferences
- Mean reversion in liquid index and sector ETFs (SPY, QQQ, IWM, sector SPDRs) is the best fit for a daily-bar, long-only, short-time-limit "target before stop" bot. The holds are short (about 2-7 days), entry and exit use only daily bars (close-to-close), and there is a structural explanation (negative index autocorrelation since the 2000s).
- These systems get high win rates mechanically: the exits are close and losses are left to run (wide or no stop). On the site's win-rate scoreboard they will look excellent (70%+) even when expectancy is near zero. The scoreboard must show the average R-multiple or the % return per call, not just the hit rate.
- A tight stop hurts mean-reversion rules, because entries happen after declines and the stop often triggers just before the bounce. Kaminski & Lo's theory (section 7) says stops lose money when returns reverse. Use a time stop (e.g. 5-10 days) plus a wide catastrophic stop rather than a tight percentage stop.
- Low exposure (about 10-30% time in market) means returns per unit of capital are low. Even a real edge of about 0.5-1% per trade at 10-20 trades a year per ETF cannot produce 10% a month on $10k.
- Single-stock RSI(2)/IBS signals face higher costs and gap risk. The academic reversal evidence says single-stock reversal profits are mostly in illiquid names and get eaten by costs. Prefer ETFs and large caps.

### Gaps
- I found no peer-reviewed, data-snooping-corrected, pre/post-2008 split study of RSI(2) on SPY or other US ETFs. Decay evidence is anecdotal: one independent 2016-2026 test shows a thin edge.
- I found no independent study of IBS decay after 2013.
- I found no academic test of Bollinger Band reversion on US ETFs after costs.

---

## 4. Gap strategies, overnight return anomalies and intraday momentum: which work with daily bars

### Takeaway
On US indexes from 1928 to 2018, opening gaps tend to continue in the gap direction during the gap day (not "fill"), and the effect is temporary. Opening gaps are computable from daily bars (open vs prior close), but resolving stops and targets inside the day needs intraday data. Almost all of the US equity premium has historically come overnight (close to open), and many anomalies earn their profits overnight. Intraday momentum (first half-hour predicts last half-hour; Gao et al. 2018; Zarattini et al. 2024) is well supported but needs intraday bars. Post-earnings drift, the classic gap-after-earnings anomaly, has largely vanished in large caps since about 2006 (contested in 2025).

### Cited Findings
- Plastun, Sibande, Gupta & Wohar (2020, NAJEF): DJI, S&P 500 and NASDAQ from 1928 to 2018. Strong evidence of abnormal moves after gaps: on gap days, "prices tend to change in the direction of the gap"; the momentum is temporary; there is no seasonality. The results contradict the myth that gaps get filled. Daily data only — [IDEAS working paper](https://ideas.repec.org/p/pre/wpaper/201963.html); [UP repository](https://repository.up.ac.za/handle/2263/78336)
- An earlier Caporale & Plastun (2017) study (2000-2015) found US stock gap behaviour mostly consistent with efficiency, a conflict with the 2020 paper — [IDEAS working paper](https://ideas.repec.org/p/pre/wpaper/201963.html)
- Cliff, Cooper & Gulen (2008) and Keim & Stambaugh (1984): overnight returns are significantly higher than daytime returns (summaries; the primary paper was not retrieved) — [core.ac.uk paper citing them](https://core.ac.uk/download/157632316.pdf); [Alpha Architect](https://alphaarchitect.com/2015/02/12/overnight-momentum-vs-intraday-momentum/)
- Lou, Polk & Skouras (2019, JFE): across 14 strategies, profits are earned "either entirely overnight (for reversal and a variety of momentum strategies) or entirely intraday," usually with opposite signs in the two halves (a "tug of war") — [LSE Research Online](https://researchonline.lse.ac.uk/id/eprint/87481); [accepted version](https://core.ac.uk/download/155777465.pdf)
- A CEPR paper finds "almost 100% of the U.S equity premium is earned during a 1-hour window between 2:00 a.m. and 3:00 a.m. (ET)" (futures data) — [CEPR DP14462](https://repec.cepr.org/repec/cpr/ceprdp/DP14462.pdf)
- Gao, Han, Li & Zhou (2018, JFE), "Market Intraday Momentum": SPY high-frequency data, 1993-2013. The first half-hour return (measured from the prior close) predicts the last half-hour return with **R² 1.6%**, rising to 2.6% when the 12th half-hour is added. **OOS R² is 1.2%.** Predictability rises with volatility and volume (R² about 4.3% in the financial crisis per Alpha Architect). **This needs intraday data** — [Notre Dame PDF](https://www3.nd.edu/~zda/intramom.pdf); [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:2:p:394-414); [Alpha Architect](https://alphaarchitect.com/2014/08/attention-prop-traders-the-first-half-hour-of-trading-predicts-the-last-half-hour/)
- Zarattini, Aziz & Barbon (2024; SFI WP 24-97): a SPY intraday momentum "noise area" breakout with VWAP stops, sizing to a 2% daily volatility target and leverage up to 4x. 2007 to early 2024: **total return 1,985%, 19.6% annualized, Sharpe 1.33 net of costs**. Placed 4th in the Quantpedia Awards 2025. **Needs intraday data and leverage** — [St. Gallen repository](https://www.alexandria.unisg.ch/entities/publication/71ef0a23-34e3-4b37-a8d7-d98285579662); [SFI](https://www.sfi.ch/de/publications/n-24-97-beat-the-market-an-effective-intraday-momentum-strategy-for-s-p500-etf-spy); [FSI news](https://fsi.unisg.ch/de/newsdetail/news/quantpedia-awards-2025-fsis-barbon-and-team-secure-4th-place-with-intraday-momentum-strategy/)
- Martineau (2022, Critical Finance Review), "Rest in Peace Post-Earnings Announcement Drift": PEAD "non-existent since 2006" for large stocks and only recently gone for microcaps; prices fully absorb surprises on the announcement day. Two papers accepted in 2025 dispute this ("alive and well"), and the disagreement reflects "research design choices" — [IDEAS](https://ideas.repec.org/p/osf/socarx/z7k3p.html); [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)

### Inferences
- Daily-bar computable: gap size (Open/PrevClose - 1), gap-day open-to-close direction, close-to-open (overnight) returns, and multi-day post-gap drift. Not computable from daily bars: first half-hour or opening-range signals (Gao et al., Zarattini et al., ORB), and which of stop or target was hit first when both fall inside one daily bar.
- Long-only "gap-and-go" (buy at the open after an up-gap, exit at the close) matches the Plastun continuation finding, but needs execution at the open and a same-day exit. Gap-fade bots run against the main US evidence.
- Scoring rule for the site: if the same daily bar contains both the stop and the target, the order is unknown. The conservative convention is to count it as a loss (stop first), or flag it as ambiguous. Otherwise daily-bar scoring will overstate win rates, especially for tight-target, gap-day calls.
- Overnight-return effects suggest that for a long-only daily bot, buying at the close and holding overnight captures most of the market premium. Calls that enter at the next open give up part of it.

### Gaps
- I could not retrieve the exact Plastun et al. gap-strategy returns, costs or fade-versus-continuation magnitudes.
- I found no clean study of opening gaps after earnings on daily bars (gap-and-go on earnings days) for 2015-2026.
- I found no evidence on whether Gao et al.'s intraday momentum has decayed since 2013 beyond the Zarattini et al. extension.

---

## 5. Pairs trading and statistical arbitrage

### Takeaway
Classic distance-method pairs trading made up to about 11% a year (1962-2002), but its profits roughly halved after 1988. After realistic commissions, market impact and short-selling fees, much of it disappears. The best 1962-2014 method made about 33-38 bps a month net. It needs short selling, so it does not fit a long-only paper-buy site.

### Cited Findings
- Gatev, Goetzmann & Rouwenhorst (2006, RFS): a simple distance rule gives "average annualized excess returns of up to 11%" for self-financing pairs portfolios (1962-2002), which "typically exceed conservative transaction-cost estimates." The NBER version (1962-1997) reported up to 12% — [EconPapers](https://econpapers.repec.org/RePEc:oup:rfinst:v:19:y:2006:i:3:p:797-827); [NBER w7032](https://nber.org/papers/w7032)
- Do & Faff (2010, FAJ), "Does Simple Pairs Trading Still Work?": the top-20-pairs mean excess return fell from **0.86% a month (1962-1988) to 0.37% (1989-2002)**, and the decline continued after that. Rising arbitrage risk explains up to 70% of the drop. Pairs trading does well in long turbulent periods, including the GFC — [IDEAS](https://ideas.repec.org/a/taf/ufajxx/v66y2010i4p83-95.html)
- Do & Faff (2012): after commissions, market impact and short-selling fees, the GGR strategy loses its profitability (secondhand summary) — [White Rose paper summarising Do & Faff](https://eprints.whiterose.ac.uk/id/eprint/143981/3/Pairs%20Trading%20Across%20Mainland%20China%20and%20Hong%20Kong%20Stock%20Markets.pdf)
- Rad, Low & Faff (2016, Quantitative Finance), whole US market 1962-2014 with time-varying costs: distance, cointegration and copula methods made **91, 85 and 43 bps a month before costs and 38, 33 and 5 bps after**. Since 2009, trading opportunities for the distance and cointegration methods "reduced considerably" — [IDEAS](https://ideas.repec.org:443/a/taf/quantf/v16y2016i10p1541-1558.html); [PDF](https://randlow.github.io/2016_QF_PairsTrading.pdf)

### Inferences
- Pairs and stat-arb trading needs simultaneous shorts (and pays borrow fees). The site cannot represent it with long-only paper buys. At most, a "relative-value long" could buy the cheap leg of a diverged pair. That is no longer market-neutral and is effectively a mean-reversion bet with market beta.
- At about 0.3-0.4% a month net for the best methods, with fewer opportunities after 2009, pairs trading is far from the return target even with shorting.

### Gaps
- I could not access the original Do & Faff (2012) cost-adjusted figures directly.
- I found no 2015-2026 US pairs-trading after-cost performance study.

---

## 6. Candlestick and chart patterns (head and shoulders, flags; Lo, Mamaysky & Wang 2000)

### Takeaway
Lo, Mamaysky & Wang found that some algorithmically defined chart patterns carry "incremental information" about returns, but did not show after-cost trading profits. Head-and-shoulders evidence conflicts. Candlestick signals on DJIA stocks showed no predictive value in bootstrap tests. I found no after-cost evidence of a robust edge.

### Cited Findings
- Lo, Mamaysky & Wang (2000, JF): kernel-regression smoothing to detect 10 patterns (head-and-shoulders, inverse H&S, broadening, triangle, rectangle tops and bottoms, double tops and bottoms) over a 31-year sample. "Several technical indicators do provide incremental information and may have some practical value." It tests conditional return distributions, not net trading profits — [NBER w7613](https://www.nber.org/papers/w7613); [MIT page](https://web.mit.edu/Alo/www/Papers/techanal.html)
- Savin, Weller & Zvingelis (2007): a strategy conditioned on head-and-shoulders patterns earned about 5-7% a year in risk-adjusted excess returns — [Savin et al. PDF](https://www.biz.uiowa.edu/faculty/gsavin/papers/HSrevision_paw_10%2019%2006.pdf)
- Osler (NY Fed Staff Report 42): trading head-and-shoulders patterns "is not profitable" — [NY Fed SR42](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr42.html)
- Marshall, Young & Rose (2006, J. Banking & Finance): 28 candlestick signals on DJIA stocks, 1992-2002, 10-day holds. Bootstrap tests found no evidence any signal predicts price moves, and "candlestick technical analysis does not have value" — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/candlesticks-fiddlesticks/); [IDEAS](https://ideas.repec.org:443/a/eee/jbfina/v30y2006i8p2303-2323.html); [Massey thesis](https://mro.massey.ac.nz/handle/10179/1604)

### Inferences
- Candlestick-pattern bots should be treated as low-prior "control" bots, useful as a baseline to show what random-like performance looks like on the scoreboard. They should not be presented as edge-bearing.
- Chart-pattern detection is computable from daily OHLCV (LMW-style kernel smoothing), but pattern bots carry heavy multiple-testing risk because there are many pattern definitions.

### Gaps
- I found no post-2010 after-cost study of flags, pennants, cup-and-handle or H&S on US stocks or ETFs.
- I did not retrieve exact numbers for the Marshall et al. 2006 tables.

---

## 7. The win-rate / target / stop framing: hit rates for breakout vs mean-reversion systems, expectancy vs win rate, and the effect of stop-losses

### Takeaway
Win rate depends mainly on where the target and stop are placed, not on whether the system has skill. Trend and breakout systems typically win about 35-50% of the time with large average wins (Wilcox & Crittenden: 49.3%, win/loss 2.56). Mean-reversion systems win about 70-75% with average wins smaller than average losses (RSI(2): 71%, +1.22% vs -2.10%). Theory and evidence on stop-losses say stops raise expected returns only when returns trend (momentum). Under a random walk or mean reversion, stops always reduce expected return. Stops on momentum portfolios cut crash losses sharply (worst month -49.8% to -11.4%) in gross backtests.

### Cited Findings
**Hit rates and payoff ratios**
- Long-only all-time-high breakout with a 10-ATR stop (1983-2004, 18,000+ trades, after 0.5% round-trip cost): win rate 49.3%, average win / average loss 2.56, expectancy about +15.2% per trade, average hold 305 days. Looser stops gave a higher win rate and a lower W/L ratio — [Wilcox & Crittenden 2005](https://www.cis.upenn.edu/~mkearns/finread/trend.pdf)
- Long-only stock trend, 1950-2024, 66,000+ trades: fewer than 7% of trades make the majority of profits — [Concretum Group 2025](https://concretumgroup.com/does-trend-following-still-work-on-stocks/)
- 20-period Donchian breakout: 35% win rate over 4,887 trades (vendor) — [Wikipedia citing StockChartPro](https://en.wikipedia.org/wiki/Donchian_channel)
- RSI(2) on the S&P 500, 2016-2026: 71.2% win rate, +1.22% average win vs -2.10% average loss, about 63% break-even win rate, profit factor 1.43 — [Backtrex](https://backtrex.com/en/backtests/connors-rsi-2-sp-500)
- Mean-reversion "multiple days down" on ES: 74.41% winners, profit factor 2.48 (paid newsletter) — [Alpha Algo Trading Research](https://algotr.substack.com/p/this-simple-2009-strategy-still-wins)

**Stop-loss theory and evidence**
- Kaminski & Lo (2008 WP; J. Financial Markets 2014): under a random walk, simple 0/1 stop-loss rules always lower expected return (a negative "stopping premium"). With momentum (positive serial correlation) stops can add value. Using monthly US equity returns from 1950 to 2004, with long-term Treasuries as the stop asset, certain stop-loss rules added about **50-100 bps a month during stop-out periods** — [IDEAS SIFR WP 63](https://ideas.repec.org/p/hhs/sifrwp/0063.html); [MIT DSpace](https://dspace.mit.edu/handle/1721.1/114876)
- Han, Zhou & Zhu (2016), "Taming Momentum Crashes" (1926-2013, gross of costs): a 10% stop-loss on each stock in the momentum portfolio cut the **worst monthly loss from -49.8% to -11.4% (equal-weighted) and from about -65% to -23.3% (value-weighted)**, and more than doubled the Sharpe. A 15% version raised the average equal-weighted monthly return from 0.99% to 1.93%, the Sharpe from 0.17 to 0.40, and cut the worst month to -17.4%. Caveats: limit-order execution, gross of costs, more trading, micro-cap liquidity, and data-snooping concerns over the thresholds — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/stop-losses-to-avoid-stock-momentum-crashes/); [Alpha Architect](https://alphaarchitect.com/2016/08/10/taming-the-momentum-roller-coaster-fact-or-fiction/)

### Inferences
- **Baseline hit rate under no edge.** For a driftless random walk, the probability of hitting a target at distance T before a stop at distance S is about S/(S+T) (gambler's-ruin result; this is a derivation, not from a cited source). So a 2:1 reward-to-risk call wins about 33% of the time by chance, a 1:1 call about 50%, and a 1:3 call (tight target, wide stop) about 75%. The site should score each bot's win rate against its own S/(S+T) baseline, adjusted for the time limit and for drift. Otherwise bots can "earn" high win rates just by placing targets close and stops far away.
- **Use expectancy, not win rate.** Report the average R-multiple (return / initial risk) and the % return per call, net of an assumed cost (e.g. 5-10 bps per side for liquid ETFs and more for small caps). A 71%-win RSI(2) system and a 49%-win breakout system can both be profitable or both unprofitable.
- **Stop placement by strategy type:** trend and breakout bots should use wide or trailing (ATR-based) stops and long time limits, which is consistent with Kaminski & Lo's momentum case. Mean-reversion bots should use time exits and wide disaster stops, because a tight stop hurts when returns reverse.
- **Time limits truncate trend edges.** With an average profitable trend hold of about 305 days, a 10-30 day time limit will turn most trend calls into "expired" outcomes and lose the right tail.
- **Rough strategy fit for iMoneyPilot (daily bars, long-only, target/stop/time):**
  - ETF dip-buying (RSI(2), IBS, N down days in an uptrend; 2-10 day holds): good fit, moderate evidence, thin edge.
  - Long-only trend/breakout on stocks and ETFs (52-week or all-time-high entry, ATR trailing stop, 3-12 month limit): fits only with long horizons and wide stops; 35-50% hit rate.
  - MA trend filter (10-month or 200-day SMA): mainly a risk filter that cuts drawdowns, not a return engine; best used as a regime gate for other bots.
  - Gap-day continuation (open to close): needs entry at the open; daily bars cannot tell whether stop or target came first.
  - Intraday momentum / ORB: not feasible without intraday data.
  - Pairs / stat-arb and short sides of TSMOM or RSI(2): not feasible long-only.
  - Candlestick / chart patterns: computable, but the evidence is negative or mixed.

### Gaps
- I found no peer-reviewed cross-strategy study of hit rate versus target/stop geometry on US stocks with daily bars.
- I could not retrieve Kaminski & Lo's 2014 published-version tables (Jan 1993-Nov 2011 data are mentioned in an abstract summary).

---

## 8. Evidence on retail technical traders' results

### Takeaway
Large-sample studies consistently find that active retail traders underperform. The most active US households earned 11.4% a year against the market's 17.9%. Taiwan's individual investors lost 3.8 percentage points a year in aggregate. Fewer than 1% of day traders are predictably profitable. Only 1.1% of persistent Brazilian index-futures day traders earned more than the minimum wage. These studies show that the costs and turnover of short-horizon trading are the main obstacle.

### Cited Findings
- Barber & Odean (2000, JF): 66,465 US discount-broker households, 1991-1996. The most active traders earned 11.4% a year against the market's 17.9%; infrequent traders earned 18.5% — [IDEAS](https://ideas.repec.org/a/bla/jfinan/v55y2000i2p773-806.html)
- Barber, Lee, Liu & Odean (2009, RFS), "Just How Much Do Individual Investors Lose by Trading?": using complete Taiwan trading records, individual investors' aggregate portfolio suffers a 3.8-percentage-point annual penalty. The losses equal about 2.2% of Taiwan's GDP (about $32bn) — [Odean faculty PDF](https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf)
- Barber, Lee, Liu & Odean (2014, J. Financial Markets), "The Cross-Section of Speculator Skill": fewer than 1% of day traders (the top 4,000 by prior-year returns) earn reliably positive returns. The top 500 earn 61.3 bps a day before fees (37.9 after); bottom-ranked traders lose — [IDEAS](https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html); [Berkeley PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)
- Barber, Lee, Liu, Odean et al., "Learning Fast or Slow": 97% of day traders can expect to lose money from trading (Taiwan) — [Learning Fast or Slow PDF](https://www.econ.puc-rio.br/uploads/adm/seminarios/Learning_fast_or_slow_180606.pdf)
- Chague, De-Losso & Giovannetti (2019/2020), "Day Trading for a Living?": of 1,551 Brazilian retail traders who day-traded iBovespa mini-futures persistently, **17 (1.1%) earned more than the minimum wage (about US$16 a day) and 8 (0.5%) earned more than a bank teller's starting salary**. They find no evidence of learning — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101); [Bloomberg](https://www.bloomberg.com/news/articles/2020-08-15/day-traders-in-brazil-study-would-ve-done-better-with-9-to-5-job); [CXO Advisory](https://www.cxoadvisory.com/?p=32819)

### Inferences
- The public site should expect that most bot calls, scored honestly net of costs, will look like the retail evidence (no edge), and should say so on the site. High-turnover short-horizon bots are the most exposed to cost drag.
- The user's goal of about 10% a month ($1k a month on $10k, about 214% a year compounded) is above every credible after-cost result in this review. Diversified trend made about 7-8% a year net at 10% volatility. Long-only stock trend made about 15% CAGR gross. Leveraged intraday SPY momentum made 19.6% a year. Even the best-documented systems imply results in the low tens of percent a year, with multi-year drawdowns.

### Gaps
- I could not verify the often-quoted "97% of Brazilian day traders who persisted more than 300 days lost money" from Chague et al.; this search confirmed only the minimum-wage figures.
- I found no study isolating retail traders who specifically use technical-analysis rules (as opposed to day traders in general) in US markets for 2015-2026.
