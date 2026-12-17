# Position sizing, risk management, regime filters and signal combination (as of December 2026)

Method note for the report writer: every cited finding below comes from web-search result summaries of the linked pages (25 searches). I could not open full texts (the one direct fetch, Alpha Architect, returned HTTP 403). Numbers are as reported in those summaries; where a figure is second-hand or from a vendor/blog I say so. Items under "Inferences" are my own arithmetic or reasoning, not sourced facts.

## 1. How top discretionary and quant traders size positions and manage risk

### Takeaway
The common thread is asymmetry and survival, not win rate: small losses, large winners, size scaled to conviction/edge and cut by a simple trend rule (Jones), and many small uncorrelated edges (Simons, Dalio). Most of the famous quotes are only verifiable through secondary quote sites, so wording should be treated as approximate.

### Cited Findings
- Paul Tudor Jones is quoted as "My metric for everything I look at is the 200-day moving average of closing prices"; in the Tony Robbins exchange he confirms the rule had him flat at the top before the 1987 crash ("You got it"). Wording varies between transcripts — [25iq](https://25iq.com/2015/07/25/a-dozen-things-ive-learned-from-paul-tudor-jones-about-investing-and-trading); [Trend Following](https://trendfollowing.com/paul-tudor-jones)
- Jones's 5:1 target (risk one to make five) is widely attributed; the point made is that it lets him be wrong most of the time and still come out ahead. "The most important rule of trading is to play great defense, not great offense" is the most common wording, but sites differ — [TraderLion](https://traderlion.com/quotes/paul-tudor-jones-quotes/); [25iq](https://25iq.com/2015/07/25/a-dozen-things-ive-learned-from-paul-tudor-jones-about-investing-and-trading)
- Druckenmiller credits Soros with the idea that long-term returns come from preservation of capital plus home runs, and that what matters is not whether you are right or wrong but how much you make when right versus lose when wrong (attributed to Schwager's The New Market Wizards; exact wording differs by site) — [Acquirer's Multiple](https://acquirersmultiple.com/2017/11/stanley-druckenmiller-the-greatest-lesson-i-ever-learned-from-george-soros/); [TraderLion](https://traderlion.com/quotes/druckenmiller-quotes/)
- Druckenmiller also argues for taking the biggest swings when already up for the year — [Acquirer's Multiple](https://acquirersmultiple.com/2024/07/stanley-druckenmiller-take-big-swings-especially-when-youre-up)
- Dalio's "Holy Grail": about 15-20 good, uncorrelated return streams sharply cut risk without lowering expected return. Return/risk scales roughly 1x for one stream, about 1.41x for two uncorrelated streams, about 2x for four. The same chart shows that adding many highly correlated assets adds little. The "80% risk reduction" figure appears only in secondary sources — [Macro Ops PDF](https://operators.macro-ops.com/wp-content/uploads/2020/01/Ray-Dalio-on-The-Holy-Grail-Portfolio.pdf); [Macro Ops](https://macroops.substack.com/p/the-holy-grail-portfolio)
- Renaissance/Medallion: Robert Mercer reportedly told a friend "we're right 50.75 percent of the time... but we're 100 percent right 50.75 percent of the time" (Zuckerman, 2019). It is a second-hand remark, not audited data — [Institutional Investor](https://www.institutionalinvestor.com/article/b1k2fymby99nj0/Famed-Medallion-Fund-Stretches-Explanation-to-the-Limit-Professor-Claims)
- Reviewers stress that the tiny edge only paid because Medallion placed millions of trades, held thousands of short-term positions at once and used leverage — [PWL Capital](https://pwlcapital.com/?p=5265); [CFA Institute review](https://rpc.cfainstitute.org/blogs/enterprising-investor/2020/book-review-the-man-who-solved-the-market)
- Thorp / Kelly: full Kelly maximises long-run growth; fractional Kelly trades growth for security. MacLean, Thorp and Ziemba conclude long-term growth maximisers bet full Kelly and more risk-averse investors a fraction — [MacLean, Thorp, Ziemba "Good and bad properties of the Kelly criterion"](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf); [Ziemba chapter](https://www.maths.ed.ac.uk/mckinnon/blackouts/StochOptFinanceAndEnergySpringer/Chap1_KellyZiemba.pdf)
- Thorp: "volatility and drawdowns can be reduced with some loss of optimal growth through the use of Fractional Kelly betting" (bet a fraction alpha of Kelly f, 0 < alpha < 1) — [arXiv 1801.01948](https://arxiv.org/pdf/1801.01948)
- Van Tharp: R is the initial risk set by the stop; every result is expressed as a multiple of R (risk 10 dollars, make 100 dollars = 10R). A system is its distribution of R-multiples, and expectancy is the average R per trade — [Scribd, "A Short Lesson on R and R-multiple"](https://www.scribd.com/document/396639530/A-Short-Lesson-on-R-and-R-multiple)
- Ralph Vince: optimal f is the fraction of capital that maximises compounded growth over the historical trade sequence. Sources warn full optimal f means deep drawdowns and that a future loss can exceed the worst backtest loss; Vince himself favoured "half f" — [TradingView summary of Vince's optimal f](https://www.tradingview.com/script/b4HV7iJR-Optimal-F-by-Ralph-Vince-Position-Sizing-and-Risk-Analysis/); [KTH thesis](https://www.math.kth.se/matstat/seminarier/reports/M-exjobb12/121105.pdf)

### Inferences
- Jones's and Druckenmiller's rules both describe a low-win-rate, high-payoff profile; Simons's describes a near-50% win rate with huge trade count. A 10,000 long-only account making tens of trades a month has neither Medallion's breadth nor its costs, so the Simons lesson that transfers is "combine many weak, lowly correlated signals and be statistically disciplined", not "trade a 50.75% edge".
- Druckenmiller-style concentration depends on a discretionary conviction estimate. For rule bots the nearest analogue is sizing up modestly when several independent signal clusters agree, with a hard cap.

### Gaps
- No verifiable primary-source detail found for Bruce Kovner's sizing rules (commonly cited: size by stop placement, undertrade) or for Soros beyond Druckenmiller's account. No source found in this pass.
- Druckenmiller's liquidity focus was not surfaced by any search result.
- Bridgewater's own All Weather papers were not retrieved; the Holy Grail numbers come from secondary write-ups of Principles.

## 2. Position sizing: fixed fractional, volatility/ATR, equal weight, inverse volatility, fractional Kelly

### Takeaway
Theory and the limited evidence found favour simple, estimation-light sizing: risk a small fixed fraction per trade or weight by inverse volatility, and stay far below full Kelly/optimal f because the inputs are uncertain. I found no rigorous comparative backtest for small accounts, so the specific numbers for a 10,000 account below are my own arithmetic.

### Cited Findings
- Fractional Kelly lowers growth but raises security; full Kelly is only right for a pure long-run growth maximiser who knows the true odds — [MacLean, Thorp, Ziemba](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf)
- A 2026 arXiv preprint (not peer reviewed) argues that under parameter uncertainty a bettor should bet at most half Kelly — [arXiv 2503.17927](https://arxiv.org/html/2503.17927v1)
- Full optimal f produces large equity swings and the worst future loss can exceed the worst historical one; Vince's practical compromise was half f — [KTH thesis](https://www.math.kth.se/matstat/seminarier/reports/M-exjobb12/121105.pdf)
- DeMiguel, Garlappi and Uppal (2009, RFS): of 14 optimised portfolio models across seven datasets, none consistently beat equal weight (1/N) on Sharpe, certainty-equivalent return or turnover. The estimation window needed for mean-variance to beat 1/N is about 3,000 months for 25 assets and about 6,000 months for 50 — [RePEc](https://ideas.repec.org/a/oup/rfinst/v22y2009i5p1915-1953.html); [LBS](https://lbsresearch.london.edu/id/eprint/407)
- One blog backtest claims sizing for consistent risk cut returns by 30% and doubled drawdowns for that strategy — a single anecdote showing volatility sizing is not automatically better — [Algomatic Trading](https://algomatictrading.substack.com/p/why-volatility-adjusted-sizing-matters)
- A single backtest's maximum drawdown is one draw from a wide distribution; planning numbers should come from Monte Carlo resampling — [MQL5 blog](https://www.mql5.com/en/blogs/post/774166)

### Inferences
- Cost in R terms = round-trip cost / stop distance. At 0.3% costs: a 2% stop costs 0.15R per trade, a 5% stop 0.06R, a 10% stop 0.03R. Short-term (2-10 day) bots with tight stops therefore need a clearly higher gross expectancy than long-hold bots; anything with gross expectancy under about 0.2R on tight stops is probably not tradable.
- Worked sizing for 10,000 with no leverage: position value = (risk fraction x equity) / stop percent. At 1% risk (100 dollars) and an 8% stop the position is 1,250 dollars, so 8 positions use all capital. At 0.5% risk and a 5% stop it is 1,000 dollars (10 positions). Because there is no leverage, a per-position cap (for example 10-12% of equity) binds whenever stops are tighter than about 8-10%.
- Suggested starting envelope (judgement, to be tested): 0.5-1.0% equity risk per trade, 8-12 open positions in total, minimum position around 500 dollars so the 0.3% cost stays small against expected gain, total open risk ("heat") capped around 6-8% of equity.
- Kelly check: for a 55% win rate at 1:1 payoff, Kelly f = 0.55 - 0.45 = 10% of equity at risk per bet; half Kelly is 5%, quarter Kelly 2.5%. The 0.5-1% range is therefore well under quarter Kelly even for a good bot, which is appropriate when the win rate is estimated from a few dozen trades and positions are correlated.
- Inverse-volatility weighting is the estimation-light middle ground between equal weight and optimisation: it needs only volatilities, which are far more persistent than returns or correlations.

### Gaps
- No controlled, published comparison of fixed-fractional vs ATR vs equal-weight vs Kelly sizing on stocks with realistic costs was found; the Concretum article on sizing trend trades is paywalled ([Concretum](https://concretumgroup.com/how-to-size-your-trend-trades/)).
- No sourced risk-of-ruin tables were found; Tharp's 1% guideline could not be verified from a primary source in this pass.

## 3. Volatility targeting and volatility-managed portfolios

### Takeaway
Scaling exposure down when volatility is high reliably reduces tail risk and helps the equity market's Sharpe ratio a little, but the large alphas in Moreira and Muir do not survive real-time implementation across strategies. Treat it as a risk-control tool, not a return source.

### Cited Findings
- Harvey, Hoyle, Korgaonkar, Rattray, Sargaison and Van Hemert (JPM 2018), 60+ assets, US equity data from 1926 to 2017: volatility scaling raised the US equity Sharpe ratio from 0.40 to 0.48-0.51, not sensitive to the volatility estimator — [Alpha Architect summary](https://alphaarchitect.com/2019/05/volatility-targeting-improves-risk-adjusted-returns/); [paper PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf)
- Same paper: for bonds, currencies and commodities the Sharpe effect is negligible, but volatility targeting consistently reduces the likelihood of extreme returns and the volatility of volatility across all 60 assets. The equity gain is explained as an implicit momentum overlay via the leverage effect (falling prices raise volatility) — [Man Institute](https://www.man.com/maninstitute/the-impact-of-volatility-targeting)
- Cederburg, O'Doherty, Wang and Yan (JFE 2020), 103 equity strategies: volatility-managed portfolios do not systematically beat their unmanaged versions in direct comparison (53 managed win vs 50 unmanaged in one replication). Moreira-Muir in-sample alphas are reproduced, but the implied strategies are not implementable in real time because the combination weights are unstable and unknown until the sample ends — [Cederburg et al. PDF](https://www.lehigh.edu/~xuy219/research/COWY.pdf); [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:138:y:2020:i:1:p:95-117); [Erasmus thesis replication](https://thesis.eur.nl/pub/50162/Barto_460513.pdf)
- A replication found volatility scaling raised Sharpe for five of the nine equity factors in Moreira and Muir — [Erasmus thesis](https://thesis.eur.nl/pub/49941/Visser_443480.pdf)
- DeMiguel, Martin-Utrera and Uppal (JF 2024): a conditional multifactor portfolio that times volatility across factors beats its unconditional counterpart out of sample and net of costs — a partial rebuttal that changes the construction — [LBS](https://lbsresearch.london.edu/id/eprint/3716)
- "Conditional Volatility Targeting" (FAJ 2020) proposes adjusting exposure only in extreme volatility states — [CFA Institute](https://rpc.cfainstitute.org/research/financial-analysts-journal/2020/conditional-volatility-targeting)
- A 2026 thesis on the STOXX Europe 600 finds the benefit depends on regime and implementation, not stable across environments — [University of Turku thesis](https://www.utupub.fi/bitstreams/7c13cd61-b0dd-48af-b298-315f442cd456/download)

### Inferences
- Without leverage the agent can only scale down, never up, so a volatility target becomes a cap: it gives up return in calm rallies it cannot lever and helps only in high-volatility periods. Expect lower drawdown and lower return, with Sharpe roughly flat to slightly better for the equity-beta part of the book.
- The effect works for equities and for momentum-type strategies because volatility and bad returns cluster together there; it should not be assumed for mean-reversion/dip-buy bots, whose best trades often come in high volatility.
- A conditional version (cut gross exposure only when realised volatility is in its top quintile) is cheaper in turnover, which matters at 0.3% costs.

### Gaps
- Exact Sharpe differences in Cederburg et al. were not retrievable (403 on the Alpha Architect article).
- No source found testing volatility targeting on a long-only, unlevered small-cap/crypto mix for 2020-2026.

## 4. Regime filters: trend, breadth, credit, VIX, yield curve, dual momentum

### Takeaway
The index trend filter (10-month / 200-day average) has by far the best independent evidence: it is robust to parameter choice and cut drawdowns in 2008, 2020 and 2022, at the cost of whipsaws and lower returns than the original backtest. Breadth, credit-spread, VIX-term-structure and dual-momentum evidence found here is thin, vendor-sourced or disappointing out of sample.

### Cited Findings
- Faber's rule (hold an asset above its 10-month average, otherwise T-bills) was built on data to 2005; he later reviewed 11 years of out-of-sample results — [etf.com / Swedroe](https://www.etf.com/sections/index-investor-corner/swedroe-why-financial-trends-persist)
- A Concretum replication over January 2006 to March 2025 using a 200-day average reports the strategy held up through the 2020 COVID sell-off and the 2022 decline, with returns below the in-sample period, and that the choice of rebalancing day alone changed results substantially — [Concretum](https://concretumgroup.substack.com/p/global-tactical-asset-allocation)
- CXO Advisory: Faber's result is not brittle across 8-, 10-, 12- or 14-month averages, but warns that specific parameter values are partly lucky — [CXO Advisory](https://www.cxoadvisory.com/momentum-investing/are-momentum-strategies-fragile/)
- Monthly 10-month timing on SPY since 1993 produced only 16 trades — too few to judge any single period — [TradingView script notes](https://www.tradingview.com/script/PDThQNKY/)
- Whipsaw is the core weakness: false signals make the investor sell low and buy back higher — [Newfound Research](https://blog.thinknewfound.com/tag/trend-equity/)
- Live implementation can diverge from the paper: in 2011 the five-fund GTAA model returned +2.49% while the Cambria GTAA ETF lost 7.29% — [Canadian Couch Potato](https://canadiancouchpotato.com/2013/12/30/the-failed-promise-of-market-timing/)
- Dual momentum (Antonacci GEM): ReSolve's 2019 study found the original specification regressed to the median of parameter variants out of sample (1950-1973 and 2012-2018), concluding there is no statistical reason to think the original settings are special — [Advisor Perspectives / ReSolve](https://files.advisorperspectives.com/articles/2019/05/06/global-equity-momentum-a-craftsmans-perspective)
- Credit: CXO reports a credit-signalled stocks/cash switch returning 16.1% vs 7.3% for Russell 2000 buy-and-hold (May 1997 to April 2011), ignoring trading frictions — [CXO Advisory](https://www.cxoadvisory.com/economic-indicators/credit-as-a-tactical-asset-allocation-signal/)
- Credit spreads are claimed to lead equity peaks with a median lead of 7 months across 8 cycles (small sample, promotional source); a Springer paper finds the high-yield/equity lead-lag is not consistent — [eco3min](https://eco3min.fr/en/us-hy-credit-spread-leading-indicator-dataset/); [Springer](https://link.springer.com/article/10.1057/palgrave.jam.2240077)
- VIX term structure: backwardation occurs less than 20% of the time since 2010 and is short-lived; Cboe asks whether it actually predicts declines. Academic work reads the curve as information about the variance risk premium, not a crash forecast — [Cboe](https://www.cboe.com/insights/posts/inside-volatility-trading-is-vix-backwardation-necessarily-a-sign-of-a-future-down-market); [Quantpedia](https://quantpedia.com/strategies/exploiting-term-structure-of-vix-futures)
- Breadth: Zweig breadth thrust (10-day average of NYSE advancers moving from 40% or below to 61.5% or above within ten sessions) is reported as higher six and twelve months later after all 17 prior triggers, average about +15% and +23% — vendor/secondary sources and a very small sample — [Nasdaq](https://www.nasdaq.com/articles/rare-zweig-breadth-thrust-indicator-suggests-hefty-gains-ahead); [SentimenTrader](https://sentimentrader.com/blog/a-cluster-of-breadth-thrusts-bodes-well-for-stocks)

### Inferences
- The project's own finding (the six-point risk-on gate lifted random picks as much as the bots) is exactly what this literature predicts: these filters are market-beta timing, not stock-selection alpha. The gate should therefore set gross exposure for the whole account, not be counted as an extra "agreement" vote for individual signals.
- Since SPY-above-200-day carries most of the documented value and the other five gate inputs (credit ratio, VIX below 20, sector breadth, small-cap ratio, BTC trend) are correlated risk-appetite measures with weak independent evidence, a graded exposure scale (for example 0-6 points mapped to 30-100% invested) is safer than a binary on/off, and reduces whipsaw cost at 0.3% per round trip.
- Whipsaw mitigation supported indirectly by the sources: monthly or weekly evaluation, a buffer band around the average, and spreading rebalance dates (rebalance-timing luck was large in the Concretum test).
- A fixed "VIX below 20" threshold blocks dip-buy bots precisely when mean reversion pays most; test it separately per strategy family.

### Gaps
- No independent, quantified study of the 10-month/200-day rule for 2020-2026 specifically (CAGR, drawdown, number of whipsaws) was found; Allocate Smartly data was not surfaced. This needs the project's own backtest.
- No rigorous backtest found for percent-of-stocks-above-200-day or advance-decline as a timing filter, for yield-curve timing, or for a VIX term-structure equity filter with drawdown statistics.
- No post-2018 out-of-sample figures for dual momentum were found.

## 5. Signal combination: ensembles of weak signals, weighting, correlation grouping

### Takeaway
Combining many weak signals works in proportion to how independent they are, and simple (equal or lightly shrunk) weights usually beat estimated "optimal" weights out of sample. The key design step is to group correlated signals first and count each group once.

### Cited Findings
- Fundamental law (Grinold; extended by Clarke, de Silva and Thorley 2002): IR = TC x IC x sqrt(breadth). Breadth equals the number of bets only if they are uncorrelated; with positive correlation breadth is lower than N. The transfer coefficient TC measures efficiency lost to constraints such as long-only — [CFA Institute technical appendix](https://www.cfainstitute.org/-/media/documents/support/programs/cfa/technical-append-to-analysis-of-active-portfolio-mgmt.pdf); [Menchero, JOIM](https://joim.com/wp-content/uploads/emember/downloads/p0543.pdf)
- Kakushadze, "101 Formulaic Alphas" (WorldQuant, 2016): average holding period 0.6-6.4 days; average pairwise correlation 15.9% (median 14.3%); turnover has little power to explain alpha correlations — [arXiv 1601.00991](https://arxiv.org/pdf/1601.00991)
- Forecast combination puzzle: a simple average of forecasts often beats combinations with estimated weights because of estimation error in the weights, especially when optimal weights are near equal (Smith and Wallis 2009; Timmermann 2006) — [Warwick repository](https://wrap.warwick.ac.uk/id/eprint/28157); [50-year review, arXiv 2205.04216](https://arxiv.org/pdf/2205.04216)
- Claeskens, Magnus, Vasnev and Wang: there is no guarantee the estimated "optimal" combination beats equal weights or even improves on the individual forecasts — [KU Leuven](https://lirias.kuleuven.be/retrieve/373254)
- DeMiguel et al. 1/N result (above) is the portfolio-weight version of the same finding — [RePEc](https://ideas.repec.org/a/oup/rfinst/v22y2009i5p1915-1953.html)
- Hierarchical Risk Parity (Lopez de Prado 2016): in Monte Carlo experiments HRP delivers lower out-of-sample variance than the minimum-variance solver (CLA) — [SSRN 2708678](https://papers.ssrn.com/abstract=2708678)
- Independent replications are less flattering: HRP was stable but "subpar" out of sample versus naive risk parity on random correlation matrices, and on par or slightly worse in stressed markets — [Marti blog](https://gmarti.gitlab.io/qfin/2018/10/15/hierarchical-risk-parity-part-2.html); [arXiv 2107.10606](https://arxiv.org/pdf/2107.10606)
- Averaging rank signals: across 51 equity markets (1973-2017) a blended average rank of momentum and reversal beat either alone (long-short Sharpe 0.86 for countries, 1.26 for industries) and survived conservative costs — [Alpha Architect](https://alphaarchitect.com/2020/07/combining-momentum-with-long-term-reversal/)
- Valeyre (arXiv 2025) warns that complex baskets of trend signals invite cherry-picking and that one simple EMA is close to optimal — [arXiv 2504.10914](https://arxiv.org/html/2504.10914v8)

### Inferences
- Effective number of independent signals = N / (1 + (N-1) x rho). For 200 bots at WorldQuant-like correlation of 0.159 that is only about 6; at correlation 0.5 it is about 2. This matches the project's own result (20 rules collapsed into 5 clusters) and means "200 bots" should be thought of as roughly 5-10 independent bets.
- "Agreement raises win rate" is real only across clusters. Ten momentum bots agreeing is one vote; momentum plus an independent mean-reversion or fundamental cluster agreeing is two. Count agreement as the number of distinct clusters firing, and weight within a cluster equally (or take the cluster median).
- Recommended weighting given the evidence: equal weight across clusters, shrunk track-record tilt (for example weight = 0.5 x equal + 0.5 x performance-based, capped at 2x equal). Pure performance weighting chases noise; the project's "track-record weights plus grouping plus agreement" result (worst fall 29.5% to 22.4% at similar return) is consistent with the diversification, not the track-record component, doing most of the work — worth an ablation test.
- Cluster on correlation of signal returns (or of entry dates/tickers) over a long window and re-estimate rarely (quarterly), because correlations are noisy and HRP-style trees can flip.
- Online weighting (multiplicative weights, bandits) is the estimated-weights approach in fast form, so the forecast-combination puzzle applies with more force: with 200 arms and noisy daily rewards it will concentrate in recently lucky bots. If used, use a slow learning rate, a weight floor per cluster and a cap, and evaluate against the equal-weight-by-cluster baseline.
- Long-only lowers the transfer coefficient: negative signals can only be expressed as "do not hold", so realised benefit from combining is less than the fundamental law suggests.

### Gaps
- No source was found that directly tests whether indicator "confluence" raises win rate out of sample on stocks.
- No empirical study of multiplicative-weights or bandit allocation across trading rules with out-of-sample results was found in this pass; the overfitting statements above are inference.
- Lopez de Prado's "clustered feature importance" was not retrieved; only HRP evidence is cited.

## 6. Win rate versus expectancy

### Takeaway
Win rate alone says nothing; expectancy (win rate x average win minus loss rate x average loss, after costs) is the target. Trend systems typically win 35-45% of trades, and tightening profit targets raises win rate while lowering average result.

### Cited Findings
- Expectancy = (win rate x average win) - (loss rate x average loss); a positive value is the requirement — [TradersPost](https://blog.traderspost.io/article/trading-strategy-performance-metrics-beyond-win-rate)
- A trend-following system may win only 35% to 45% of trades and be profitable through occasional large winners — [TradersPost](https://blog.traderspost.io/article/trading-strategy-performance-metrics-beyond-win-rate)
- Break-even win rate before costs: 50% at a 1R target, 33.3% at 2R, 25% at 3R — [MQL5 blog](https://www.mql5.com/en/blogs/post/784406)
- In a test of 56,724 arbitrary gold trades, moving the profit target further away cut win rate from 65.0% to 49.6%, 38.8%, 36.5% and 35.7%, while average result improved from -0.043R at the closest target to about zero with no target: "the system with the most wins is the one losing the most per trade" (one asset, blog source, illustrative only) — [MQL5 blog](https://www.mql5.com/en/blogs/post/784406)
- Medallion's reported 50.75% hit rate shows a tiny edge suffices only with enormous trade count — [Institutional Investor](https://www.institutionalinvestor.com/article/b1k2fymby99nj0/Famed-Medallion-Fund-Stretches-Explanation-to-the-Limit-Professor-Claims)
- Jones's 5:1 payoff aim implies profitability at win rates far below 50% — [25iq](https://25iq.com/2015/07/25/a-dozen-things-ive-learned-from-paul-tudor-jones-about-investing-and-trading)

### Inferences
- Rank bots by expectancy in R after 0.3% costs and by its statistical reliability (number of trades), not by win rate. Expect two healthy profiles: long-hold trend bots at 35-45% wins with payoff ratio above 2, and short-term mean-reversion bots at 60-70% wins with payoff ratio below 1.
- With costs of 0.03-0.15R per trade, the break-even win rates above shift up by a few points; a 1R-target bot needs roughly 52-57% rather than 50%.
- Profit targets suit mean-reversion bots (the edge is exhausted on the bounce) and hurt trend bots (they truncate the right tail that pays for the losses).

### Gaps
- No academic source with typical win rate / payoff statistics by strategy style was found; the 35-45% trend figure is from practitioner blogs.

## 7. Portfolio heat, correlation limits, sector caps and drawdown-based de-risking

### Takeaway
Drawdown rules are best supported as a way to detect bots that have stopped working; as a portfolio-level risk dial they reduce risk but also expected return. Correlation and sector caps follow from the diversification arithmetic rather than from direct trading studies.

### Cited Findings
- Van Hemert, Ganz, Harvey, Rattray, Sanchez Martin and Yawitch, "Drawdowns" (JPM 2020): drawdown-based rules are particularly useful for detecting managers who have lost the ability to outperform; used as a risk-reduction technique they affect both expected return and risk — [Duke Scholars](https://scholars.duke.edu/publication/1461725)
- CXO summary of the same paper: cutting risk on a drawdown without adding risk elsewhere generally lowers overall expected return; a time-varying drawdown threshold is advised because the probability of any given drawdown grows with time — [CXO Advisory](https://www.cxoadvisory.com/big-ideas/maximum-drawdown-as-portfolio-strategy-performance-metric/)
- The rules are justified if you believe strategy performance decays through crowding and market adaptation, since they emphasise recent history — [CXO Advisory](https://www.cxoadvisory.com/big-ideas/maximum-drawdown-as-portfolio-strategy-performance-metric/)
- Dalio's chart: adding many highly correlated holdings gives little risk reduction — [Macro Ops](https://macroops.substack.com/p/the-holy-grail-portfolio)
- Druckenmiller argues for the opposite of mechanical de-risking when ahead: press when you are up — [Acquirer's Multiple](https://acquirersmultiple.com/2024/07/stanley-druckenmiller-take-big-swings-especially-when-youre-up)
- Volatility targeting cuts tail risk across 60 assets, an alternative to drawdown-triggered cuts — [Man Institute](https://www.man.com/maninstitute/the-impact-of-volatility-targeting)

### Inferences
- Portfolio volatility relative to a single position is sqrt(1/N + (1 - 1/N) x rho). With average correlation 0.6 (typical for US stocks in a sell-off) the floor is about 0.77 however many positions are held, so beyond 8-12 positions extra names add cost but little diversification; spreading across asset types (stocks, bond/gold ETFs, crypto) and strategy types does more.
- Apply drawdown rules at two levels with different jobs: (a) per bot, as a retirement/demotion test (cut weight when live drawdown exceeds what its backtest distribution makes plausible); (b) at account level, as a mild step-down (for example halve new-position risk after a 10% account drawdown) accepted as insurance that costs return.
- "Cut size after losses" is anti-martingale and coherent with fractional Kelly (bets scale with equity automatically under fixed-fractional sizing), so an extra explicit cut is a second layer; test it rather than assume it helps, because for mean-reverting strategies it sells the recovery.
- Reasonable starting caps (judgement): no more than 25-30% of equity in one sector or one correlation cluster, crypto sleeve capped (for example 10-15%) because of its much higher volatility, total open risk 6-8%.

### Gaps
- No empirical study of "portfolio heat" limits or sector caps for retail-scale long-only systems was found; these are practitioner conventions.
- The Drawdowns paper's own tables were not accessed.

## 8. Splitting capital between long-hold (1-6 month) and short-term (2-10 day) strategies

### Takeaway
Momentum/trend and short-term reversal returns are negatively correlated in equities, so running both improves risk-adjusted return versus either alone; the evidence is from long-short academic portfolios, so the benefit for a long-only book will be smaller.

### Cited Findings
- A Federal Reserve discussion paper finds short-term reversal and momentum returns "fairly strongly negatively correlated" and that combining them yields often large Sharpe increases relative to each alone — [Federal Reserve IFDP 986](https://www.federalreserve.gov/pubs/ifdp/2009/986/ifdp986.htm)
- Across 51 equity markets (1973-2017) a blended momentum-plus-reversal rank signal beat either alone and stayed profitable after conservative costs, though all strategies had long periods of underperformance — [Alpha Architect](https://alphaarchitect.com/2020/07/combining-momentum-with-long-term-reversal/)
- Short-term reversal is concentrated in low-turnover, illiquid stocks, so implementation costs matter — [Alpha Architect](https://alphaarchitect.com/2020/07/combining-momentum-with-long-term-reversal/)
- Volatility scaling helps momentum-like exposures more than others — [Man Institute](https://www.man.com/maninstitute/the-impact-of-volatility-targeting)
- Diversifying across implementations reduces specification risk but "no amount of diversification will protect you from the risk of the style" — [Newfound Research](https://blog.thinknewfound.com/tag/trend-following/page/3)

### Inferences
- Both sleeves are long-only equity/crypto beta, so their correlation will be positive in a crash even if the alphas are negatively correlated. The split diversifies the timing of entries, not the market risk; the regime gate and cash still carry that job.
- Sensible starting split (to be tested): 60% long-hold / 40% short-term by risk budget, with unused short-term capital left in cash or lent to the long-hold sleeve only up to a cap. Cost drag differs sharply: a long-hold sleeve turning over 4 times a year pays about 1.2% a year at 0.3% per round trip; a short-term sleeve turning over 40 times pays about 12% a year on the capital it uses, so the short-term sleeve needs the stricter expectancy hurdle.
- Apply the regime gate differently per sleeve: trend/long-hold entries gated by index trend; dip-buy entries allowed in higher volatility but with smaller size.

### Gaps
- No study of trend plus mean-reversion specifically for long-only retail portfolios or for crypto was found.

## 9. Backtest overfitting when choosing among about 200 bots (brief)

### Takeaway
With 200 candidates the best backtest is mostly luck unless a multiple-testing haircut is applied; simple rules and ensembles are the practical defence.

### Cited Findings
- ReSolve's GEM study shows a published "best" specification regressing to the median of its parameter neighbours out of sample — [Advisor Perspectives / ReSolve](https://files.advisorperspectives.com/articles/2019/05/06/global-equity-momentum-a-craftsmans-perspective)
- CXO: specific parameter values in a published timing rule are partly lucky and the luck does not persist outside the test sample — [CXO Advisory](https://www.cxoadvisory.com/momentum-investing/are-momentum-strategies-fragile/)
- Cederburg et al.: in-sample volatility-management alphas are real in the regression but not obtainable in real time — [Cederburg et al.](https://www.lehigh.edu/~xuy219/research/COWY.pdf)
- Valeyre: complex signal baskets invite cherry-picking — [arXiv 2504.10914](https://arxiv.org/html/2504.10914v8)
- Out-of-sample decay is the normal expectation (Concretum's 2006-2025 extension of Faber earned less than the in-sample period) — [Concretum](https://concretumgroup.substack.com/p/global-tactical-asset-allocation)

### Inferences
- Judge a bot against its parameter neighbours and its cluster (does the family work?), not as an individual winner; allocate to clusters and shrink individual track records toward the cluster mean.
- The regime-gate lesson generalises: always benchmark a bot against random entries under the same gate and holding period, so that market timing is not mistaken for selection skill.

### Gaps
- Deflated Sharpe ratio, probability of backtest overfitting and Harvey-Liu-Zhu thresholds were not researched here, per instructions (covered by the earlier report).
