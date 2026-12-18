# Elliott Wave: Independent Evidence and Automation for Rule-Based Bots

Research date: 18 December 2026. Scope: evidence, algorithms, setups, testing. The rule book, ratio tables and volume formulas are deliberately not restated (other researchers cover them).

Reading note on source quality. Several pages could not be opened in this session (thepatternsite.com returned HTTP 403, the eSignal scanner help page returned 503, most journal full texts are paywalled). Where a number comes only from a search snippet or a secondary summary, it is marked "(snippet only)" or "(secondary)". Anything I know from general background but could not source in this session is in the Gaps sections, labelled "unverified background", and should not be quoted as a cited fact.

---

## 1. Evidence and criticism: does Elliott wave analysis have predictive value?

### Takeaway
No independent study found in this session shows a mechanically defined Elliott wave rule beating a random or buy-and-hold benchmark net of costs. The favourable academic papers are either hand-counted case studies with no statistics, or pattern-recognition papers that report recognition accuracy, not trading profit. The independent controls that do exist (Batchelor & Ramyar on Dow ratios, a 2023 forex capstone, a 2026 crypto swing test) find no difference from chance, and the best-known practitioner track record (Prechter, as tracked by Hulbert) is poor over 20 years.

### Cited Findings

Criticism from named authors
- Benoit Mandelbrot, "The (Mis)Behavior of Markets" (Basic Books, 2004), p. 245: wave prediction is "a very uncertain business", "an art to which the subjective judgment of the chartists matters more than the objective" verdict of the numbers; the record, like most technical analysis, is "at best mixed". — [Wikipedia: Elliott wave principle, Criticism](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- David Aronson, "Evidence-Based Technical Analysis" (Wiley, 2006), p. 61: the Elliott wave principle "as popularly practiced, is not a legitimate theory, but a story". He attributes its persuasiveness to loosely defined rules and the freedom to postulate many nested waves, which lets an analyst fit any segment of market history; he compares it to pre-Copernican astronomy (good fit, wrong theory). — [Wikipedia: Elliott wave principle, Criticism](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Unattributed standard critique recorded on the same page: the principle is too vague to be useful because practitioners cannot consistently identify where a wave begins or ends, so forecasts are subject to subjective revision. — [Wikipedia: Elliott wave principle](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Glenn Neely ("Mastering Elliott Wave", 1990), an Elliott practitioner, argues that strict application of orthodox Elliott concepts "skews forecasting accuracy" because markets have changed. — [Wikipedia: Elliott wave principle](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Burton Malkiel: no passage in which Malkiel addresses Prechter or Elliott wave by name was found in this session. What was found is his general position: markets are efficient in the sense that they "don't allow investors to earn above-average risk adjusted returns", and although the market "is not statistically a perfect random walk", investors should act as if it were essentially unpredictable. — [Malkiel, "The Efficient Market Hypothesis and Its Critics" (2003)](https://eml.berkeley.edu/~craine/EconH195/Fall_16/webpage/Malkiel_Efficient%20Mkts.pdf); [Knowledge at Wharton, Malkiel–Thaler debate](https://knowledge.wharton.upenn.edu/?p=3308)

Tests of the Fibonacci ratios that Elliott targets depend on
- Batchelor & Ramyar, "Magic numbers in the Dow" (25th International Symposium on Forecasting, 2005): the idea that prices retrace to a Fibonacci ratio "clearly lacks any scientific rationale"; they found "no significant difference" between the frequencies of price and time ratios in Dow Jones cycles and the frequencies expected at random. Costs: not applicable (a frequency test, not a trading test). — [Wikipedia: Elliott wave principle, citing Batchelor & Ramyar](https://en.wikipedia.org/wiki/Elliott_wave_principle)

Academic papers named in the brief
- D'Angelo & Grimaldi (2017), "The Effectiveness of the Elliott Waves Theory to Forecast Financial Markets: Evidence from the Currency Market", International Business Research 10(6), pp. 1–18. Sample: one instrument, the USD/EUR exchange rate, 2009–2015. Result as stated in the abstract: the rate "could be forecasted with great accuracy" and the paper "confirmed the usefulness" of Elliott's model; it also proposes a possible future pattern from March 2017. The abstract page reports no statistics, no out-of-sample test, no benchmark and no trading costs, and does not say whether the count was done by hand or by algorithm. Only the abstract was accessible. — [CCSE journal page](https://ccsenet.org/journal/index.php/ibr/article/view/68095); [RePEc record](https://econpapers.repec.org/RePEc:ibn:ibrjnl:v:10:y:2017:i:6:p:1-18)
- Zhalgasbek (2023), "Analysis of Elliott Wave Theory on Time-Series Data from Forex", Nazarbayev University capstone (student project, restricted full text). Method: "pattern-based probabilistic models". Result: the patterns identified by Elliott wave theory "did not have statistically significant predictive power for daily exchange rates". Pairs, period, p-values and costs are not on the public page. — [Nazarbayev University Repository](https://nur.nu.edu.kz/handle/123456789/7226)
- Volna, Kotyrba & Jarusek (2013), "Multi-classifier based on Elliott wave's recognition", Computers & Mathematics with Applications 66(2):213–225, DOI 10.1016/j.camwa.2013.01.012. Method: a backpropagation neural network trained on pattern examples, plus a second network that simulates a rule-based knowledge system. Stated result: Elliott patterns "were successfully extracted and recognized in different time scales" and "can be used for time series trend prediction". This is a recognition result; no trading return, benchmark or cost figure appears in the abstract-level records. (snippet/abstract only) — [Bohrium paper record](https://www.bohrium.com/paper-details/multi-classifier-based-on-elliott-wave-s-recognition/813237138085642241-913); [researchr record](https://researchr.org/publication/VolnaKJ13)
- Atsalakis, Dimitrakakis & Zopounidis (2011), "Elliott Wave Theory and neuro-fuzzy systems, in stock market prediction: The WASP system", Expert Systems with Applications 38(8):9196–9206, DOI 10.1016/j.eswa.2011.01.068. WASP = Wave Analysis Stock Prediction, a neuro-fuzzy system using Elliott-derived inputs to forecast trend. The abstract says only that results were "very encouraging"; no hit rate, sample or cost figure was retrievable. (abstract only) — [dblp record](https://dblp.org/rec/journals/eswa/AtsalakisDZ11); [TU Crete repository](https://dias.library.tuc.gr/view/57611?locale=el)
- Tirea, Tandau & Negru (2012), "Stock Market Multi-Agent Recommendation System Based on the Elliott Wave Principle" (IFIP/Springer LNCS). A multi-agent architecture using Fibonacci numbers, Elliott wave theory and other technical methods; the authors built "a prototype to validate the model". No backtest or performance numbers were visible. (snippet only) — [IFIP digital library](https://dl.ifip.org/IFIP-LNCS/hal-01542446v1); [Springer chapter](https://rd.springer.com/chapter/10.1007/978-3-642-32498-7_25)
- Wawer & Chudziak (2025), "ElliottAgents" (LLM multi-agent Elliott analysis). The authors claim validation "through extensive testing on historical market data" and note that earlier multi-agent efforts "lacked advanced tools for automated wave pattern recognition". Results were not in the snippets. (snippet only) — [arXiv 2507.03435](https://arxiv.org/html/2507.03435v1); [arXiv 2506.16813](https://arxiv.org/html/2506.16813v1)
- Poser, "Applying Elliott Wave Theory Profitably" (Wiley, 2003) is a practitioner book cited by Wikipedia as a source for the method, not as an independent test. — [Wikipedia: Elliott wave principle](https://en.wikipedia.org/wiki/Elliott_wave_principle)

Socionomics
- Prechter & Parker (2007), "The Financial/Economic Dichotomy in Social Behavioral Dynamics: The Socionomic Perspective", Journal of Behavioral Finance 8(2):84–108. A theoretical paper: it argues that financial and economic behaviour have different motivational dynamics, that neoclassical economics is not a useful model of finance, and presents a "law of patterned herding". It is not a trading test and reports no strategy returns. Prechter's own site says the theory opposes the Efficient Market Hypothesis on ten points. — [Paper PDF](https://www.jasonhartman.com/wp-content/uploads/jbf-final-finan-econ-dichot.pdf); [robertprechter.com, Financial Theory](https://robertprechter.com/financial-theory/)

Tests on crypto
- No peer-reviewed test of Elliott wave on Bitcoin was found. A 2014-era commentary says no formal study had been done. — [Bitcoinist](https://bitcoinist.com/can-elliott-waves-really-predict-price-bitcoin/)
- Phemex Academy test (2026; vendor content from a crypto exchange, not peer reviewed). Sample: 29 crypto perpetuals, daily closes, February 2024 to mid-November 2026; ZigZag swings at a 20% close-to-close reversal threshold (10% for Bitcoin). Entry measured only on the day the swing was confirmed; outcome = close 10 days later. Control: each coin's daily moves shuffled in random order.
  - 793 swings. Pullback depth distribution, real vs shuffled: under 38.2%: 92 swings, 11.6% vs 9.3%; 38.2–61.8%: 118 swings, 14.9% vs 15.3%; 61.8–100%: 184 swings, 23.2% vs 25.7%; over 100% (whole prior move given back): 399 swings, 50.3% vs 49.7%.
  - Forward result: 17 of 43 Fibonacci-zone pullbacks (39.5%) closed higher 10 days later, vs 44.7% of all days and about 37% for pullbacks of other depths. The pre-set bar was a five-point advantage; it failed.
  - Bitcoin at 10%: 3 of 28 swings ended in the 38.2–61.8% zone (shuffled expectation about 16%); 10 of 14 pullbacks closed below the start of the rise.
  - Stated limitations: no fees, funding or stops; overlapping 10-day windows; only 43 zone signals; mostly falling market (median 10-day move about −1.5%); the "wave 3 not shortest" rule untested.
  - Not net of costs. — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)

Track record of Prechter / Elliott Wave International (via Hulbert Financial Digest, as relayed by MarketWatch and collected by CXO Advisory)
- Hulbert's portfolio tracking applies to the Elliott Wave Financial Forecaster, which split from the Elliott Wave Theorist in 1999; the Theorist no longer gave specific portfolio advice. — [CXO Advisory: Robert Prechter](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- Brimelow, 20 Oct 2005: the "trader's portfolio has endured a staggering annualized loss of 18.1%" over the 20 years through September 2005. — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- 12 Jan 2004: the traders' portfolio had an annualized loss of close to 20% since 1985, while buy-and-hold gained more than 12% annualized. On the other hand, since July 1980 the timing-only strategy beat the Wilshire 5000 on a risk-adjusted basis, and over five years gained 3.5% a year vs 1.8%. — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- 26 Apr 2002: followers who shorted on his signals lost 99.2% over 15 years against a 398.6% dividend-reinvested market gain; followers who went to cash instead gained 135.2%. — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- Hulbert, 25 Nov 2009: the newsletter's "timing advice for traders is in last place for performance over the last 20 years" among all timing strategies Hulbert tracked, although it was top-rated over the prior two years (the 2008 crash). — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/); [RealClearMarkets, 25 Nov 2009](https://www.realclearmarkets.com/2009/11/25/elliott_wave_adviser_even_more_bearish_95883.html)
- Shorter windows flattered the record after 2008: at 15 Jul 2010, 10-year annualized +1.51% vs −1.51% for the Wilshire 5000 and 3-year +5.81% vs −9.36%, but the past 12 months were −2.13% vs +22.89%. At 4 Mar 2009, past 12 months about +24% vs −46%. — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- CXO Advisory's own grading: 21% accuracy on Prechter's 2005–2012 public stock-market calls, against a 47% average for all graded gurus. CXO cautions that the sample is very small because of his long horizon, that calls were collected indirectly from MarketWatch columns, and that confidence in the measurement is "very low". It also says he "was very negative on stocks for the entire sample period". — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- CXO adds that Prechter's self-reported record appears retrospectively assembled and may carry confirmation bias; Prechter disputes Hulbert's methodology but offers no alternative measure. (search summary of CXO) — [CXO Advisory](https://www.cxoadvisory.com/?p=3525)

### Inferences
- The published "positive" literature does not meet the standard a bot designer needs. D'Angelo & Grimaldi is one currency pair with a discretionary count and no statistics; Volna et al. and Atsalakis et al. measure whether software can find shapes that look like Elliott waves, which says nothing about whether those shapes predict returns after costs.
- The three controlled comparisons found (Batchelor & Ramyar on the Dow, the 2023 forex capstone, the 2026 Phemex crypto test) all point the same way: retracement depths and Fibonacci-zone bounces look like chance. None is a top-tier journal study, but none of the favourable papers has a random control at all.
- The Prechter record separates two things that matter for a long-only bot. Using Elliott to go short lost almost everything; using it only to step aside into cash was roughly a wash against the market over long windows and helped in crashes. A long-only bot is structurally closer to the "cash" variant, so the realistic prior is "about the same as buy-and-hold with less time in the market", not "large edge".
- Aronson's unfalsifiability objection is exactly what automation removes: once the pivot rule, the three hard rules and the tolerances are frozen in code, the count can fail. The cost is that the frozen version is no longer what discretionary Elliotticians practise, so a null result will be dismissed by practitioners and a positive result is a result about that specific code, not about "Elliott wave".
- The Phemex figure that about 50% of zigzag swings retrace more than 100% of the prior swing, on real and shuffled data alike, is a useful base rate: roughly half of all candidate "wave 2" pullbacks will invalidate, by chance alone.

### Gaps
- Malkiel's specific treatment of Prechter/Elliott in "A Random Walk Down Wall Street" was not located; only his general efficient-market position is sourced.
- Full texts and numbers for Volna et al. (2013), Atsalakis et al. (2011), Tirea et al. (2012) and D'Angelo & Grimaldi (2017) were not accessible; recognition accuracy, hit rates, sample sizes and whether any cost was applied remain unknown. Atsalakis et al. should not be quoted with a hit-rate figure from these notes.
- Nothing was found for "Magazzino et al." or "Wen et al." Elliott wave tests; I cannot confirm what those papers contain.
- No performance data for any fund run on Elliott wave was found.
- Hulbert figures end in 2010 and are second-hand (MarketWatch via CXO). No post-2012 audited record for EWI was found; Hulbert Financial Digest itself is no longer published (unverified background).
- Unverified background, not sourced this session: Aronson's book also argues for data-mining-bias corrections (White's Reality Check, Monte Carlo permutation) when testing technical rules; this is relevant to section 5 but should be checked against the book before quoting.

---

## 2. Automation: how published algorithms detect waves

### Takeaway
Every automated counter follows the same pipeline: reduce price to alternating swing pivots, slide a six-pivot window over them, reject windows that break the three hard rules, then score the survivors on Fibonacci fit and other soft guidelines. The single biggest practical trap is that pivots are only known after the fact; a backtest must act on the confirmation bar, not on the pivot bar, and several popular scripts openly state that they repaint.

### Cited Findings

Swing / pivot detection options (ta4j Elliott module, open source, Java)
- Fractal pivots: a fixed window, default example 5 bars before and 5 bars after the pivot; asymmetric lookback/lookforward windows are supported. — [ta4j wiki: Elliott Wave Indicators](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- ZigZag with a volatility threshold: the reversal threshold is ATR(14); an adaptive variant exposes ATR period, multiplier, min/max clamp and smoothing (example live profile: ATR 14, multiplier 1.0, smoothing 3). — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Slope-change detector: example settings window 5, persistence 2, ATR 14, minimum ATR reversal 0.5. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Consensus of detectors: pivots of the same type are clustered; the example requires 2 votes within a 2-bar cluster. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Noise filters: a default compressor drops swings smaller than 1% of price or shorter than 2 bars; a magnitude filter example keeps only swings at least 10% of the largest swing. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Percentage ZigZag in practice: the Phemex crypto test used a 20% daily-close reversal for altcoin perpetuals and 10% for Bitcoin, giving 793 swings on 29 coins over about 2.75 years and 28 swings on Bitcoin. — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)

Repainting / look-ahead
- A ZigZag pivot cannot be confirmed until price has travelled the full deviation away from it; until then the last pivot can move. "Zig Zag repaints by design." — [Lemonn: Zig Zag indicator](https://lemonn.co.in/blog/knowledge-hub/zig-zag-indicator/)
- A strategy that buys at historical ZigZag lows is buying at points identified only later; standard statistics log profit from the extreme bar, which could not have been traded ("You cannot buy at Bar 0 because the indicator hasn't triggered yet"). — [TradingView: ZigZag with Real-Time Confirmation Stats](https://it.tradingview.com/script/Mlb9H3VB-ZigZag-with-Real-Time-Confirmation-Stats/); [TradingView: Repainting Statistics, Displayed vs Tradeable Win Rate](https://th.tradingview.com/script/NkmqfEAK-Repainting-Statistics-Displayed-vs-Tradeable-Win-Rate/)
- Threshold trade-off: a smaller deviation confirms sooner but creates many more pivots, each of which can be revised; a larger one means fewer revisions and a longer wait. — [Lemonn: Zig Zag indicator](https://lemonn.co.in/blog/knowledge-hub/zig-zag-indicator/)
- Fix: enter at the price of the bar where confirmation actually happens, and never reference the indicator's "last value"; refer to values a fixed number of bars back. — [TrendSpider help: Repainting indicators and offsets](https://help.trendspider.com/articles/repainting-indicators-and-offsets); [TradingView: ZigZag with Real-Time Confirmation Stats](https://it.tradingview.com/script/Mlb9H3VB-ZigZag-with-Real-Time-Confirmation-Stats/)
- ta4j states its detectors are causal (the value at index i uses only data up to i); a fractal pivot is confirmed only after its lookforward bars have closed, so the delay equals the lookforward count (5 bars by default). A still-forming terminal swing is included by default for live display and can be switched off (`includeProvisionalTerminalSwing`) for confirmed-pivot-only trading rules. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- The LuxAlgo-library "Elliott Wave Pattern Analyzer" TradingView script states that signals are confirmed after the pivot length and that it may repaint. — [TradingView script Jjjct8vV](https://www.tradingview.com/script/Jjjct8vV/)
- StockCharts ChartSchool, as quoted by Phemex: the ZigZag "has no predictive power, because it draws lines based on hindsight". — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)

Rule validation from six pivots
- ta4j hard checks: wave 2 does not retrace more than 100% of wave 1; wave 3 is not the shortest of waves 1, 3, 5; wave 4 does not overlap wave 1 (except diagonals); wave 5 exceeds the wave 3 extreme in a standard impulse. An invalidation indicator returns a boolean when any is broken. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- The TradingView Pattern Analyzer applies the same three rules plus "wave 5 completes the structure", adds a minimum wave 3 extension of 1.618 × wave 1 by default, has a strict mode, and has an "allow wave 4–1 overlap" switch for ending diagonals. It detects impulses and diagonals only; the author states zigzags, flats, triangles and combinations are not implemented. — [TradingView script Jjjct8vV](https://www.tradingview.com/script/Jjjct8vV/); [LuxAlgo library listing](https://www.luxalgo.com/library/indicator/Jjjct8vV-elliott-wave-pattern-analyzer/)
- Fibonacci tolerance: ta4j's validator defaults to a tolerance of 0.05 around canonical levels (examples loosen it to 0.25). — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)

Scoring candidate counts
- ta4j confidence = 0.35 × Fibonacci proximity + 0.20 × time proportions + 0.15 × alternation (wave 2 vs wave 4) + 0.15 × channel adherence + 0.15 × structure completeness, each factor in [0, 1]. At or above 0.7 is "high confidence", below 0.3 "low". Extension ratios outside preferred zones get soft penalties, not rejection. Example runner settings: minimum confidence 0.15, at most 5 scenarios kept. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- The TradingView Pattern Analyzer scores 0–100% on Fibonacci adherence, wave proportions, rule compliance and structural clarity, and displays only patterns above a default 60% threshold. Recommended pivot lengths: 5, 7, 14. — [TradingView script Jjjct8vV](https://www.tradingview.com/script/Jjjct8vV/)

Projected targets used by the software
- ta4j: wave 3 target = wave 2 end + wave 1 amplitude × 1.0, 1.618 or 2.618; wave 5 target = wave 4 end + wave 1 amplitude × 0.618, 1.0 or 1.618; corrective C target = wave B end ∓ wave A amplitude × 0.618, 1.0 or 1.618. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- TradingView Pattern Analyzer: after wave 5, retracement projections at 0.382, 0.500, 0.618, 0.786 of the whole impulse; extension projections at 0.618, 1.000, 1.272, 1.618 (optional 2.000, 2.618, 4.236). — [TradingView script Jjjct8vV](https://www.tradingview.com/script/Jjjct8vV/)

Multi-degree counting and alternate scenarios
- ta4j analyses a base degree plus neighbouring higher and lower degrees (example: one each), produces a result per degree, then matches scenarios across degrees to recommend a base scenario by composite score. Scenarios are ranked by confidence; a trend-bias score runs −1.0 to +1.0 with a neutral band of 0.15. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Invalidation price modes: primary (base scenario's level), conservative (tightest level across high-confidence scenarios), aggressive (widest level, i.e. all scenarios must fail). — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)

Elliott Wave Oscillator and Advanced GET (Tom Joseph)
- The GET Oscillator is a histogram of the difference of two simple moving averages, default 5 and 35. In a five-wave sequence it "should pull back to the zero line to signify the end of the Wave 4". A 5/17 setting is offered for extended fifth waves. — [eSignal KB: GET Oscillator](https://kb.esignal.com/hc/en-us/articles/6362141209755-Advanced-GET-Studies-GET-Oscillator)
- Elliott Trigger: once the oscillator has pulled back to zero, wait for the Elliott Trigger to cross above the zero line as confirmation that wave 4 is over. — [eSignal KB: GET Elliott Trigger](https://kb.esignal.com/hc/en-us/articles/6362123643291-Advanced-GET-Studies-GET-Elliott-Trigger)
- The Profit Taking Index (PTI) and Wave 4 Channels are generated automatically once wave 3 is complete and are part of the criteria for a Type One trade. — [eSignal KB: GET Elliott Waves](https://kb.esignal.com/hc/en-us/articles/6362141187227-Advanced-GET-Studies-GET-Elliott-Waves)
- Divergence rule in the 1999 Advanced GET examples document: "when 5 waves are complete, and there is Elliott Oscillator divergence, the market is ready to change the trend." (snippet only) — [Scribd: Advanced GET examples, April 1999](https://www.scribd.com/document/318451857/1301322860-ExamplesApril1999)
- eSignal's own documentation says the Advanced GET studies "do not compose a mechanical trading system". (snippet only) — [eSignal KB: GET Bias Reversal](https://kb.esignal.com/hc/en-us/articles/6362155957147-Advanced-GET-Studies-GET-Bias-Reversal)
- The PTI formula is not published; a MetaTrader forum thread describes it as "hidden". (snippet only) — [MQL5 forum](https://www.mql5.com/en/forum/176098/page3)

Other open-source implementations surfaced
- `wave-alpha` (PyPI, Python 3.11+): a local-first deterministic Elliott engine with six pattern templates and an optional LLM re-ranker. (snippet only) — [PyPI: wave-alpha](https://pypi.org/project/wave-alpha/)
- `elliot-waves-auto` (ESJavadex): a Flask app covering impulse plus ABC patterns, described as educational, not for live trading. (snippet only) — [repository mirror](https://gh.r-mj.com/ESJavadex/elliot-waves-auto)
- `spy-wave-scanner`: detects five-wave impulses and ABC corrections on SPY intraday and daily. (snippet only) — [project page](https://prcasley.github.io/spy-wave-scanner/)

### Inferences
- A no-hindsight detector for daily bars, consistent with the sources above: (1) run a causal zigzag on closes with threshold k × ATR(14) (or a fixed percentage per asset class); (2) record for each pivot both the pivot bar and the later confirmation bar; (3) at each new confirmation, take the last confirmed pivots P0..Pn plus today's close as the provisional end of the open leg; (4) test rules only on what is confirmed.
- Timing consequence for each setup. A "wave 2 low" is only confirmed after price has already risen by the threshold off that low, so a wave 3 entry is necessarily late by one threshold. A "wave 4 low" is the same. A completed five-wave top is only confirmed after a threshold-sized drop. Entry prices in the backtest must be the confirmation bar's close (or next open), never the pivot price.
- A break-out trigger (close above the wave 1 high) sidesteps pivot confirmation for the last pivot entirely: wave 2's low is "confirmed" by the breakout itself. That makes the wave 3 setup the easiest to code without repainting: only P0 (start) and P1 (wave 1 high) need to be confirmed pivots.
- Suggested minimal data structure: pivots as (bar_index, price, kind, confirm_index). Impulse-so-far checks for a long setup, with L0 < H1, L2, H3, L4: L2 > L0; (H3 − L2) ≥ (H1 − L0) as a practical stand-in for "wave 3 not shortest" while wave 5 is unknown; L4 > H1. Tolerances and the zigzag threshold are the free parameters that must be counted in the multiple-testing budget (section 5).
- Scoring weights such as ta4j's 0.35/0.20/0.15/0.15/0.15 are design choices by the library author, not empirically fitted values; no source claims they were optimised against returns. A bot should either use hard pass/fail filters only, or treat the score threshold as one more parameter.
- For multi-degree confirmation on daily plus weekly bars, the cheap version is two zigzags (for example 1 × and 3 × ATR, or daily and weekly bars) and a rule that the daily setup must be in the direction of the last confirmed weekly leg.
- Because the PTI formula is proprietary and unpublished, a bot cannot replicate Joseph's Type 1 filter exactly. The reproducible parts are the 5/35 oscillator pulling back to zero and a retracement-depth / elapsed-time limit on wave 4.

### Gaps
- The Python repository named "ElliottWaveAnalyzer" (GitHub) was not found by search in this session, so its rule set is not documented here; the Java ta4j class of the same name is what the findings describe.
- MotiveWave, WaveBasis and ElliottWave-Forecast: no documentation of their counting rules was retrieved. They are commercial products; any accuracy claims they make would be vendor marketing and are unverified.
- Directional-change / intrinsic-time event detection: no source retrieved. Unverified background: the directional-change framework (Olsen group; Glattfelder, Dupuis & Olsen, "Patterns in high-frequency FX data: discovery of 12 empirical scaling laws") defines an event when price reverses by a fixed threshold from the last extreme, which is mathematically the same confirmation logic as a percentage zigzag and is causal when acted on at the confirmation tick.
- Bill Williams' Awesome Oscillator: not sourced. Unverified background: it is the 5-period minus 34-period simple moving average of bar midpoints ((high+low)/2), described in "Trading Chaos"/"New Trading Dimensions", and Williams uses the oscillator peak to label wave 3 and divergence to label wave 5.
- No published specification was found for RSI/MACD divergence thresholds between wave 3 and wave 5 (how much lower the oscillator must be). This will have to be a bot parameter.
- ta4j does not document the confirmation delay of its zigzag and slope detectors or the size of its soft penalties.

---

## 3. Tradable setups: mechanical entry, stop and target rules

### Takeaway
The setups in the brief can all be written as exact rules, and the software sources supply the target ratios, but no source found in this session publishes an independently verified win rate or expectancy for any of them. The only probability figures are vendor claims from the 1998 Advanced GET manual (80% / 60% for wave 4 holding its time channels), which are unverified.

### Cited Findings
- Wave 5 ("Type 1") logic in Advanced GET: wait for a labelled wave 3; the oscillator (5/35) must pull back to zero during wave 4; the PTI and wave 4 channels are then evaluated; the Elliott Trigger crossing back above zero confirms that wave 4 has ended. — [eSignal KB: GET Oscillator](https://kb.esignal.com/hc/en-us/articles/6362141209755-Advanced-GET-Studies-GET-Oscillator); [eSignal KB: GET Elliott Trigger](https://kb.esignal.com/hc/en-us/articles/6362123643291-Advanced-GET-Studies-GET-Elliott-Trigger); [eSignal KB: GET Elliott Waves](https://kb.esignal.com/hc/en-us/articles/6362141187227-Advanced-GET-Studies-GET-Elliott-Waves)
- The 1998/1999 Advanced GET manual's example charts label a Type 1 buy with a "PTI > 35" condition, and the most popular entry is a break above a regression trend channel drawn on wave 4. (snippet only; vendor material) — [Scribd: Advanced GET examples, April 1999](https://www.scribd.com/document/318451857/1301322860-ExamplesApril1999)
- Wave 4 time channels, same manual: if the wave 4 retracement stays above the first channel, the probability of a new high in wave 5 is "greater than 80%"; staying above the second channel gives 60%. Vendor claim from 1998, no sample, period or method given; unverified. (snippet only) — [Scribd: Advanced GET examples, April 1999](https://www.scribd.com/document/318451857/1301322860-ExamplesApril1999)
- "Type 2" trade in the same manual is the trend-change trade after a completed five waves with oscillator divergence, with the oscillator having pulled back to zero in wave 4, a test of a MOB level, and entry on the cross of the trend channels. For a long-only bot this is usable only as an exit (after a five-wave rise) or as a long entry after a five-wave decline. (snippet only; vendor material) — [Scribd: Advanced GET examples, April 1999](https://www.scribd.com/document/318451857/1301322860-ExamplesApril1999)
- Target ratios implemented in open-source software: wave 3 target = wave 2 low + 1.0 / 1.618 / 2.618 × wave 1; wave 5 target = wave 4 low + 0.618 / 1.0 / 1.618 × wave 1; C target = B end + 0.618 / 1.0 / 1.618 × A in the corrective direction. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Invalidation levels used as stops in software follow the hard rules (wave 2 below wave 1 start; wave 4 into wave 1 territory). — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- Base rates relevant to these setups from the one controlled crypto test: about 50% of zigzag pullbacks exceeded 100% of the prior swing (i.e. would stop out a wave 2 entry with a stop at the wave 1 start) on both real and shuffled data, and buying 38.2–61.8% pullbacks on the confirmation day won 39.5% of the time over 10 days against 44.7% for all days (43 signals, no costs, falling market). — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)

### Inferences
Proposed exact specifications (my synthesis of the brief plus the sourced ratios; none has a sourced win rate). All use closes of completed daily or weekly bars; orders fill at the next bar's open; pivots must be confirmed by the causal zigzag before the signal bar.

Setup W3 (wave 3 entry)
- Preconditions: confirmed low L0 and confirmed high H1 with (H1 − L0) ≥ the zigzag threshold; subsequent pullback low L2 so far satisfies retracement (H1 − L2) / (H1 − L0) between 0.50 and 0.786, and no close below L0.
- Trigger variants: (a) close above H1 (break-out; no need to wait for L2 confirmation); (b) turn-up: zigzag confirms L2 while the retracement is in range.
- Stop: close below L2 (tight) or below L0 (hard-rule invalidation). Target: L2 + 1.618 × (H1 − L0); optional partial at 1.0 ×.
- Volume filters to test as separate bot variants: wave 1 average volume above its 50-bar average; pullback volume below wave 1 volume; break-out bar volume above average.

Setup W5 (wave 5 entry)
- Preconditions: confirmed L0, H1, L2, H3 with L2 > L0 and (H3 − L2) > (H1 − L0); pullback from H3 retraces 0.236–0.50 of (H3 − L2) and stays above H1; the 5/35 SMA-difference oscillator, which peaked during wave 3, has fallen back to within a small band of zero (for example below 10–20% of its wave 3 peak, or has touched zero).
- Trigger: oscillator turns back up / close above the prior bar's high / break of a down-sloping line on wave 4. Stop: close below H1. Target: H3 (conservative) or L4 + 1.0 × (H1 − L0) (equality), which is one of the ta4j projections.
- Reward-to-risk check: reject trades where (target − entry) / (entry − stop) is below about 1.0 after costs; wave 5 trades to the wave 3 high often have a poor ratio because the stop at H1 is far away.

Setup ABC (zigzag completion in an uptrend)
- Preconditions: larger trend up (weekly close above its 40-week average, or last confirmed higher-degree leg up); confirmed high HA0, low LA, high HB with HB < HA0; price now falling in C.
- Trigger: C reaches 1.0 × A measured from HB (within tolerance) and a reversal bar or zigzag turn-up confirms; a 1.618 × A variant is a separate bot. Stop: below the C low (or below 1.618 × A for the 1.0 variant). Target: HB first, HA0 second.

Setup EXIT (fifth-wave divergence / low volume)
- Applies to any open long, or as an avoid-filter on new entries: price makes a new high above H3 while the 5/35 oscillator (or RSI 14) peak is lower than its wave 3 peak and wave 5 average volume is below wave 3 average volume. Action: exit on the next open, or tighten the stop to the last minor low.
- Testable in isolation as an overlay: compare each base bot with and without the exit.

Cost framing
- With 0.3% round trip on US listings and 1.0% on crypto, a W5 trade aiming for a few percent back to the wave 3 high needs a much higher win rate than a W3 trade aiming at 1.618 × wave 1. On daily zigzags of 5–8% in large caps, wave 1 legs are typically that size or a little more, so W3 targets are of the order of 10%+ and costs are small relative to the target; on crypto the 1.0% cost argues for larger thresholds (10–20%, as in the Phemex test).

### Gaps
- No published win rate or expectancy was found for any of these setups from Tom Joseph, Robert Miner, Jeffrey Kennedy / EWI, Bill Williams, or Gorman & Kennedy's "Visual Guide to Elliott Wave Trading". Their books were not accessible in this session, so their exact rule wording is not quoted here. The setup rules above follow the brief and the software sources, not verified quotations from those authors.
- Unverified background on those authors, to be checked before citing: Joseph's "Applying Technical Analysis" is the origin of the Type 1 (buy end of wave 4) and Type 2 (trade the reversal after wave 5) terminology and of the rule of thumb that wave 4 should retrace the oscillator to zero (commonly described as 90–140% of the wave 3 oscillator peak); Miner's "High Probability Trading Strategies" combines dual-time-frame momentum with wave 2/wave 4 and ABC retracement zones; Kennedy's teaching at EWI and the Gorman & Kennedy book describe the same wave 3, wave 5 and C-wave entries with stops at the hard-rule invalidation levels. I know of no audited statistics from any of them.
- The eSignal "Type I Buy" scanner definition page (scanner.esignal.com/help/type_i_buy.html) returned HTTP 503 and could not be read; it probably contains the exact scan criteria.
- The PTI threshold of 35 is taken from a chart label in a scanned manual via a search snippet; the formula is unpublished.

---

## 4. Related mechanical patterns with published statistics

### Takeaway
Bulkowski's flag statistics are the main published numbers for "pullback in a trend" patterns, and they are sobering: secondary reports of his updated data give ordinary bull flags a break-even failure rate around 44% and an average rise near 9%, and the famous high-and-tight-flag figure has been revised down sharply. I could not open thepatternsite.com, so all Bulkowski numbers here are second-hand and partly conflicting.

### Cited Findings
- High and tight flag, older figure: 69% average rise after an upward breakout in a bull market (second edition of Bulkowski's encyclopedia), with none of 307 patterns failing to rise at least 5%. (snippet/secondary) — [Bulkowski, HTF study page](https://www.thepatternsite.com/HTFStudy.html); [Stocks & Commodities, Bulkowski, "Highs & Tight Flags" (2009)](https://www.traders.com/Documentation/FEEDbk_docs/2009/12/Bulkowski.html)
- High and tight flag, updated figure: a secondary summary reports rank 30 of 39 with a 39% average rise, from a larger automated study of 1,018 stocks and 2,588 non-overlapping patterns; Bulkowski's own quiz page says HTFs are "ranked 38 now, where 1 is the best performing". These two rank figures do not agree with each other. (secondary) — [Liberated Stock Trader](https://liberatedstocktrader.com/?p=24413); [Bulkowski, HTF quiz](https://www.thepatternsite.com/QHTF.html); [Bulkowski, HTF study](https://www.thepatternsite.com/HTFStudy.html)
- One trading site attributes to Bulkowski an "85%" probability of a 39% rise for the high and tight flag. No primary source was found and "success" is not defined. Treat as unverified. — [Liberated Stock Trader](https://liberatedstocktrader.com/?p=24413)
- Ordinary bull flags: secondary reports of the updated data give a 44% break-even failure rate for upward breakouts and an average rise of 9%; another site says 55% of bull flags fail. One summary reports 82% reaching a half-height target and a 67% throwback rate; another says only 46% reach the full measured target. These came from search snippets and I could not attribute each number to a specific page or confirm it on Bulkowski's site. (snippet only, conflicting) — [Bulkowski, flags page (not readable, HTTP 403)](https://thepatternsite.com/flags.html); [Liberated Stock Trader](https://liberatedstocktrader.com/?p=24413); [DayTradingToolkit: bull flag failure modes](https://daytradingtoolkit.com/strategies/bull-flag-trading-strategy)
- Bulkowski defines the break-even failure rate as the share of patterns that fail to move at least 5% in the breakout direction. — [Bulkowski glossary](https://www.thepatternsite.com/glossary.html)
- Bulkowski notes that the "flag" part of a high and tight flag often is not a flag at all; the pattern is defined by the steep prior rise. (snippet) — [Bulkowski, HTF example](https://www.thepatternsite.com/HTFExample.html)

### Inferences
- These patterns are useful as "Elliott without the count" control bots: a bull flag after a pole is a wave 4 (or wave 2) pullback by another name; a measured move up (leg 1, correction, leg 2 ≈ leg 1) is an ABC or 1-2-3 structure; AB=CD is the C = A projection. Building them alongside the Elliott bots lets the league show whether the extra Elliott rules (hard rules, oscillator, degree) add anything over a plain pullback-in-trend rule.
- Bulkowski's statistics are not strategy returns. They measure the move from breakout to "ultimate high" (the highest price before a 20% decline), which requires hindsight to exit, and they exclude costs. A 9% average rise with a 44% failure rate does not tell you the expectancy of a rule with a real stop and target.
- Simple no-count variants worth coding: (a) first pullback after a 55-day-high breakout: buy the first close back above the 5-day high after a 3–8 day pullback that holds above the breakout level; (b) higher-low entry: confirmed zigzag low above the prior confirmed zigzag low, buy on confirmation, stop below the new low; (c) AB=CD long: buy when a decline from B equals the prior decline A in an uptrend; (d) measured move: after leg 1 and a 38–62% correction, buy the turn-up with target = correction low + leg 1.

### Gaps
- thepatternsite.com pages for flags and for "measured move up" returned HTTP 403, so Bulkowski's own current numbers (sample sizes, bull-market average rise, throwback rate, how often the second leg meets the leg 1 target, typical corrective retracement) are not verified here. The figures above should be re-checked against the site or the third edition of "Encyclopedia of Chart Patterns" before publication.
- No statistics were found for Sperandeo's "2B" / 1-2-3 trend change, the Ross hook, or AB=CD harmonic patterns. Unverified background: Sperandeo ("Trader Vic: Methods of a Wall Street Master") describes 1-2-3 and 2B rules without a published systematic test; Bulkowski's site has pages on AB=CD and measured moves with completion rates, which I could not open.
- No published statistics were found for "first pullback after breakout" or "higher low" entries from an independent source.

---

## 5. Testing a wave-count bot fairly

### Takeaway
The test must (1) act only on confirmed pivots at the confirmation bar's price, (2) compare each bot against random-entry twins that trade the same instruments on the same dates with the same holding rules, and (3) discount results for the number of parameter combinations tried. On about 115 listings over five years, a strict five-wave setup will produce only a few hundred trades per parameter set, so most single-bot results will not be statistically distinguishable from zero.

### Cited Findings
- Look-ahead is the dominant error in zigzag-based backtests: the tradeable win rate (entry on the confirmation bar) differs from the displayed win rate (entry at the pivot), and entries must be priced at confirmation. — [TradingView: Repainting Statistics, Displayed vs Tradeable Win Rate](https://th.tradingview.com/script/NkmqfEAK-Repainting-Statistics-Displayed-vs-Tradeable-Win-Rate/); [TradingView: ZigZag with Real-Time Confirmation Stats](https://it.tradingview.com/script/Mlb9H3VB-ZigZag-with-Real-Time-Confirmation-Stats/); [TrendSpider help](https://help.trendspider.com/articles/repainting-indicators-and-offsets)
- A causal implementation is feasible: ta4j computes each value from data up to that bar only and allows provisional (unconfirmed) swings to be excluded from trading rules. — [ta4j wiki](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)
- A worked example of a control design: the Phemex test bought only on the swing-confirmation day, compared against (a) all days and (b) the same statistic on randomly shuffled daily moves, and set its required margin (five percentage points) before looking. It also lists the weaknesses a bot league should fix: no fees, overlapping windows, small sample (43 signals), one-directional market. — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)
- Realised sample sizes in that test: a 20% close-based zigzag on 29 crypto perpetuals over about 2.75 years gave 793 swings (roughly 10 swings per coin per year); only 118 ended in the 38.2–61.8% zone and only 43 were tradeable up-trend zone pullbacks. A 10% zigzag on Bitcoin gave 28 swings and one qualifying signal. — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)
- Forecast-grading precedent: CXO grades market calls on returns over 21, 63, 126 and 254 trading days after publication, requires 20 calls before assigning a grade, and warns that long-horizon forecasters yield too few independent observations to test. — [CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)
- Base rate to beat: about half of zigzag pullbacks retrace more than 100% of the prior swing on shuffled data, so "wave 2 held above the start" is true about half the time by chance. — [Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)

### Inferences
Walk-forward mechanics
- Process bars strictly in date order. On each bar: update the zigzag with that bar's close; if a pivot is newly confirmed, stamp it with today's index; evaluate setups using only pivots whose confirm index ≤ today; place orders for the next bar's open. Store the confirm index so that an audit can prove no pivot was used before it existed.
- Unit test for hindsight: run the detector on data truncated at day t and on the full series; every pivot and signal with confirm index ≤ t must be identical in both runs.
- Weekly bars: build from completed weeks only; a weekly signal is known after Friday's close (Sunday for crypto) and trades the next session.

Random-entry twins
- For each bot trade, draw a matched random trade: same instrument (or same asset class), entry on a random day from the same calendar year or the same market-regime bucket, same stop distance and target distance in ATR units (or same holding-period cap), same costs. Repeat 1,000+ times to get the null distribution of total return, win rate and expectancy; report the bot's percentile.
- A stronger second control: "same days, shuffled labels" is impossible for a single-signal bot, so use "structure-free twins": enter on any zigzag confirmation of a low regardless of Elliott rules, with identical exits. This isolates what the wave rules add beyond "buy a confirmed swing low".
- A third control: buy-and-hold of the same instrument over the bot's holding windows, to separate market drift from timing. Long-only bots in a rising market look good against cash for no reason connected to waves.
- Costs: subtract 0.3% per round trip for US listings and 1.0% for crypto from bot and twins alike, so the comparison is net.

Multiple testing
- Count the grid honestly. Example: zigzag threshold (4 values) × wave 2 retracement window (3) × Fibonacci tolerance (3) × trigger type (2) × stop choice (2) × volume filter on/off (2) × time frame (2) = 576 variants per setup, before counting setups and asset classes. At a 5% significance level about 29 of 576 pure-noise variants will "pass".
- Remedies, from simplest to best: fix one pre-registered parameter set per bot and keep the rest out of the league; apply a Bonferroni or Holm correction for the number of bots; compare the best bot against the distribution of the best of N random-entry bots (a max-statistic permutation test, the idea behind White's Reality Check); hold back the last 12–18 months as untouched out-of-sample and only report that.
- Neighbouring-parameter stability is a cheap sanity check: a real effect should survive a move from, say, a 6% to an 8% zigzag; an isolated spike is a fitting artefact.

Realistic sample sizes (my arithmetic; assumptions stated)
- Bar count: about 100 US listings × 5 years × 252 sessions ≈ 126,000 daily bars, plus 3 crypto × 5 × 365 ≈ 5,500; weekly, about 115 × 260 ≈ 30,000 bars.
- Swings: using the Phemex rate of roughly 10 swings per instrument-year for crypto at a 20% threshold as a guide, and assuming a threshold scaled to volatility gives a similar count for stocks (for example 6–8% on large caps), expect of the order of 115 × 5 × 10 ≈ 5,750 swings, about half of them up-legs.
- Setups: in the Phemex data about 15% of swings ended in the 38.2–61.8% zone and about 5% of all swings (43 of 793) became qualifying long signals. Applying 5–10% to 5,750 swings gives very roughly 300–600 W3-type signals over five years for one parameter set, and fewer for W5, which needs two more confirmed pivots and the overlap rule; a plausible range is 100–300. ABC completions in an uptrend should be of the same order as W3. Weekly bars will give roughly a fifth of these counts.
- Power: with a per-trade return standard deviation of, say, 8–10% and 300 trades, the standard error of the mean trade is about 0.5%; an edge smaller than about 1% per trade over the random twins cannot be detected at conventional significance, and after correcting for dozens of variants the detectable edge is about 1.5–2% per trade. With 100 trades the standard error is about 0.9%.
- Trades cluster in time (many stocks set up after the same market sell-off), so the effective number of independent observations is lower than the trade count; cluster by entry month when computing significance, or bootstrap by calendar block.
- Crypto alone (3 coins) cannot support any conclusion: Bitcoin at a 10% zigzag produced one qualifying signal in 2.75 years in the Phemex test. Pool crypto with the rest or report it descriptively only.

Reporting
- For each bot report: number of trades, win rate, average win, average loss, expectancy per trade net of costs, total return, maximum drawdown, time in market, percentile against random twins, and the number of variants tried.
- Paper-trading forward results from 18 December 2026 onward are the only fully clean out-of-sample evidence; expect of the order of 5–10 W3 signals per month across 115 listings at the rates above, so a meaningful forward sample will take a year or more.

### Gaps
- No academic paper was retrieved that specifies a testing protocol for automated wave counts specifically; the protocol above is assembled from general practice and the one worked example.
- Unverified background, not sourced this session: the standard references for data-snooping corrections are White (2000) "A Reality Check for Data Snooping", Hansen (2005) Superior Predictive Ability test, and Bailey & López de Prado's Deflated Sharpe Ratio; Aronson's book applies White's Reality Check and Monte Carlo permutation to 6,402 technical rules on the S&P 500 and reports that none was significant after correction. These should be verified and cited directly if used in the report.
- The swing-per-year and signal-rate assumptions come from a single crypto test in a falling market; actual counts for US large caps on daily bars are unknown until the detector is run. The first thing the engine should output is the real count of confirmed pivots and qualifying setups per parameter set.
- No source gives the typical delay, in bars or percent, between a pivot and its confirmation on daily stock data; this determines how much of wave 3 is left after a turn-up entry and should be measured directly.
