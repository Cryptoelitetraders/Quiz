# Fibonacci retracements, extensions and projections: ratios, Elliott wave relationships, and the independent evidence

Reader notes on sourcing (apply throughout):
- "Read in full" = I extracted and read the paper text. "Abstract/snippet only" = I could not open the full text and the finding should be treated as lower confidence.
- Frost & Prechter quotations come from a third-party web mirror of the *Elliott Wave Principle* ratio-analysis chapter (the elliottwave.com original was not fetched). Wording matches the book as far as I can tell, but it is a mirror.
- No source found reports results net of trading costs for a Fibonacci strategy. Where a study ignores costs I say so.

## 1. What are the ratios and where does each come from? Which are true Fibonacci ratios?

### Takeaway
Only 23.6%, 38.2%, 61.8%, 161.8%, 261.8% and 423.6% are direct powers of the golden ratio (phi = 1.618); 78.6%, 88.6% and 127.2% are square/fourth roots of those, and 50% and 100% are not Fibonacci numbers at all (50% comes from Dow Theory and Gann). The ratios are arithmetic properties of a number sequence; nothing in their derivation says markets should respect them.

### Cited Findings
- Golden ratio: the ratio of consecutive Fibonacci numbers F(n+1)/F(n) converges to 1.618 (solution of x = 1 + 1/x) — [Bhattacharya & Kumar 2006](http://aeconf.com/Articles/May2006/aef070109.pdf)
- 61.8%: "A number divided by the next highest number approximates 0.6180" (= 1/1.618) — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)
- 38.2%: "A number divided by another two places higher approximates 0.3820"; also 1 − 0.618 = 0.382 (= 0.618 squared) — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)
- 23.6%: "A number divided by another three places higher approximates 0.2360" (= 0.618 cubed) — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)
- 50%: "not based on a Fibonacci number"; it stems from Dow Theory's assertion that the Averages often retrace half their prior move — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)
- Gann divided price moves into eighths and thirds (0.333, 0.375, 0.5, 0.625, 0.667), which sit very close to the Fibonacci levels; the 50% line on Fibonacci arcs/fans is described as "the Gann level of 50%" — [Bhattacharya & Kumar 2006](http://aeconf.com/Articles/May2006/aef070109.pdf)
- 161.8%, 261.8%, 423.6%: phi = 1.618034, phi squared = 2.618034 (ratio of numbers two places apart), phi cubed = 4.236068; their inverses are 0.618034 and 0.381966 — [Batchelor & Ramyar, "Magic numbers in the Dow"](https://openaccess.city.ac.uk/id/eprint/16276/)
- Each level from 23.6% up is about 0.618 times the next one in the chain 23.6 / 38.2 / 61.8 / 100 / 161.8 / 261.8 / 423.6 — [Bhattacharya & Kumar 2006](http://aeconf.com/Articles/May2006/aef070109.pdf)
- 78.6%: Frost & Prechter mention a "zigzag retracement of 78.6%" after a leading diagonal and tie it to a square-root function of phi (0.786 = square root of 0.618) — [EWP ratio-analysis chapter (mirror)](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- Practitioner ratio lists in the academic literature: "0.382, 0.786, 1, 1.5, 1.618, 2 and 2.618"; Murphy (2000) asserts 0.5 and 0.618 are the key retracement ratios — [Batchelor & Ramyar](https://openaccess.city.ac.uk/id/eprint/16276/)
- Popular charting sets include 23.6%, 38.2%, 50%, 61.8% and 78.6% — [Gurrib, Nourani & Bhaskaran 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)

### Inferences
- Classification table (arithmetic, checkable on a calculator):

| Level | Derivation | True Fibonacci ratio? |
|---|---|---|
| 23.6% | 0.618^3 (number / number three places higher) | Yes |
| 38.2% | 0.618^2 = 1 − 0.618 | Yes |
| 50% | one half (Dow / Gann) | No |
| 61.8% | 1 / 1.618 | Yes (the golden ratio) |
| 78.6% | square root of 0.618 | Derived, not a sequence ratio |
| 88.6% | fourth root of 0.618 (harmonic patterns) | Derived |
| 100% | equality / full retrace | No |
| 127.2% | square root of 1.618 | Derived |
| 161.8% | phi | Yes |
| 261.8% | phi^2 | Yes |
| 423.6% | phi^3 | Yes |

- With 7 to 10 lines drawn across one swing, plus a tolerance band around each, a large share of the price range is "near a Fibonacci level" by construction. This matters for interpreting the evidence in section 5.

### Gaps
- I did not find a primary practitioner source stating the 127.2% = square root of 1.618 derivation; it is standard arithmetic and common in harmonic-pattern material, but treat the attribution as unsourced.
- Some platforms use 76.4% (= 1 − 0.236) instead of 78.6%; not sourced here.

## 2. How are retracement, extension, projection and time-zone tools calculated from swing points?

### Takeaway
All price tools are one formula with different anchor points: level = anchor ± ratio × (length of a reference swing). Retracements use two points and ratios below 100%; extensions use the same two points with ratios above 100%; projections ("trend-based extension", Miner's "alternate price projection") use three points; time zones count Fibonacci numbers of bars forward from one pivot.

### Cited Findings
- Retracement, as implemented in a published study: support = swing low + level × (swing high − swing low); resistance = swing high − level × (swing high − swing low), for levels 23.6%, 38.2%, 50%, 61.8%, 78.6% — [Gurrib, Nourani & Bhaskaran 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- Swing-point choice is a real problem: Gurrib et al. first used trend-change points, found the ranges too narrow, and switched to highest/lowest price within a trend period defined by the slope of a 50-day regression — [Gurrib et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- Batchelor & Ramyar test two families: "retracements" (ratio of a move to the immediately preceding opposite move) and "projections" (ratio of a move to the previous move in the same direction), each computed four ways: price level, log price, percentage change, and duration in days — 16 ratio series in total. They note practitioners disagree on whether to measure in points, logs or percent — [Batchelor & Ramyar](https://openaccess.city.ac.uk/id/eprint/16276/)
- Miner's terminology: internal retracements at 38.2%, 50%, 61.8%, 78.6%; external retracements (beyond 100% of the prior swing) commonly 127%, 162%, 262%; alternate price projections (APP) most often 62%, 100%, 162% — [Miner, High Probability Trading Strategies, glossary (O'Reilly)](https://www.oreilly.com/library/view/high-probability-trading/9780470181669/18_glossary.html)
- Fibonacci time zones: pick a significant swing high/low as anchor; vertical lines fall a Fibonacci number of periods later (…21, 34, 55, 89, 144, 233). The first five or so zones cluster too tightly to use; zones are "potential reversal points" needing confirmation, and accuracy degrades as intervals lengthen — [StockCharts ChartSchool, Fibonacci Time Zones](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-time-zones)
- Fibonacci arcs and fans: draw a trend line between two extremes, then arcs centred on the second extreme (or fan lines from the first) crossing at 38.2%, 50% and 61.8%; arc positions depend on chart scaling — [Bhattacharya & Kumar 2006](http://aeconf.com/Articles/May2006/aef070109.pdf)
- Frost & Prechter treat time ratios as "far less common" than price ratios — [EWP ratio-analysis chapter (mirror)](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)

### Inferences
- Working formulas for a long-only uptrend, with A = swing low, B = swing high, C = pullback low (these restate the cited definitions in one notation):
  - Retracement level r: price = B − r × (B − A). Example A = 100, B = 150: 38.2% = 130.90, 50% = 125.00, 61.8% = 119.10, 78.6% = 110.70.
  - Extension (two-point, "external retracement") e > 1: price = B − e × (B − A) for a downside overshoot, or for an upside target after a pullback from B to C: price = C + e × (B − C). 127.2% and 161.8% are the usual values.
  - Projection (three-point, "trend-based extension" / APP) p: price = C + p × (B − A). Example C = 125: 61.8% = 155.90, 100% = 175.00, 161.8% = 205.90. This is the tool that gives "wave 3 = 1.618 × wave 1" and "wave C = wave A".
  - Time zone: bar index = anchor bar + {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144 …}.
- On assets that move several hundred percent (BTC, ETH, SOL), arithmetic and log-scale retracements differ materially: the 61.8% level of a move from 10 to 100 is 44.4 on an arithmetic scale but about 24.1 on a log scale. Sources do not agree on which is "correct", which is itself a degree of freedom for the analyst.

### Gaps
- StockCharts does not say whether the anchor bar counts as bar 0 or bar 1 for time zones.
- No primary source fetched for TradingView's exact "trend-based Fib extension" definition; the three-point formula above is the standard one and matches Miner's APP.

## 3. What Fibonacci relationship is typically quoted for each Elliott wave, and are there published frequency statistics?

### Takeaway
The canonical guidelines (Frost & Prechter) are: wave 2 retraces 50–61.8% of wave 1, wave 4 retraces about 38.2% of wave 3, wave 3 is commonly 1.618× wave 1, wave 5 equals wave 1 (or 0.618× it) when wave 3 extends, and wave C equals wave A (or 1.618×/0.618× it). The only published frequency table I found is from the Advanced GET / eSignal manual, and it gives no sample size, market list or method, so it is lore with numbers attached rather than verifiable statistics.

### Cited Findings

Frost & Prechter guidelines (book wording, via mirror):
- "Sharp corrections tend more often to retrace 61.8% or 50% of the previous wave"; "sideways corrections tend more often to retrace 38.2% of the previous impulse wave" (sharp = typically wave 2, sideways = typically wave 4) — [EWP ratio-analysis chapter (mirror)](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- A leading-diagonal wave 1 "is typically followed by a zigzag retracement of 78.6%" — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- Motive waves "tend to be related by Fibonacci mathematics, whether by equality, 1.618 or 2.618"; "when wave 3 is extended, waves 1 and 5 tend towards equality or a .618 relationship" — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- "Wave 5's length is sometimes related by the Fibonacci ratio to the length of wave 1 through wave 3"; "unless wave 1 is extended, wave 4 often divides the price range of an impulse wave into the Golden Section" — the part after wave 4 is 0.382 of the total when wave 5 is not extended and 0.618 when it is — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- Zigzag: "the length of wave C is usually equal to that of wave A", but "not uncommonly 1.618 or .618 times the length of wave A" — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- Regular flat: A, B and C approximately equal. Expanded flat: "wave C is often 1.618 times the length of wave A", sometimes ending 0.618 × A beyond the end of A, rarely 2.618 × A; "wave B in an expanded flat is sometimes 1.236 or 1.382 times the length of wave A" — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- Triangles: "at least two of the alternate waves are typically related to each other by .618"; in an expanding triangle the multiple is 1.618 — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- Wave 4 "quite commonly spans a gross and/or net price range that has an equality or Fibonacci relationship to its corresponding wave 2" — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)
- These are guidelines, not rules; the book gives no frequencies for any of them — [same](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)

Advanced GET / eSignal manual (the one published frequency table; no sample size, markets, dates or method disclosed):
- Wave 2: "Only 12% held within a 38% retracement of Wave One"; "73% retraced between 50% and 60%" [the diagram brackets 50% to 62%]; "15% retraced below the 62% level" — [eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf)
- Wave 3 as a multiple of wave 1: shorter than wave 1 "only 2% of the time"; between 1.0× and 1.6× 15% of the time; between 1.6× and 1.75× 45% of the time; between 1.75× and 2.62× 30% of the time; greater than 2.62× 8% of the time. "The most common multiples are 1.62 and 2.62" — [eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf)
- Wave 4 retracement of wave 3: 24–30% only 15% of the time; 30–50% 60% of the time; 50–62% 15% of the time; more than 62% 10% of the time. Nominal targets 24%, 38% or 50%, with "24% and 38% … the most common ratios" — [eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf)
- Wave 5: if wave 3 is longer than 1.62× wave 1, wave 5 = 1.0×, 1.62× or 2.62× wave 1. If wave 3 is shorter than 1.62× wave 1, wave 5 tends to extend and = 0.62×, 1.0× or 1.62× the distance from the start of wave 1 to the top of wave 3. "Wave 5 usually ends inside the windows of 62% of 0–3 and equal to 0–3 added to the end of Wave 4" — [eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf)

Robert Miner (secondary summary table, not verified against the book):
- Wave 2: minimum 50%, maximum 78.6% retracement of wave 1 (primary targets 50%, 61.8%, 78.6%). Wave 4: minimum 38.2% retracement of wave 3. Wave 5: typically the 38.2% or 61.8% alternate price projection of the wave 1–3 range, maximum 100%; plus 127% and 162% external retracements of wave 4 — [Scribd summary table of Miner's wave targets](https://www.scribd.com/document/327354621/Eow-Table-Second-Version)
- Miner's zones are built from overlap: where an internal retracement and an alternate price projection fall close together, the overlap marks a narrower area where a correction might end — [Miner, ch. 4 (O'Reilly listing)](https://www.oreilly.com/library/view/high-probability-trading/9780470181669/10_chapter-04.html)

Harmonic patterns (Pesavento / Carney):
- Gartley: B at 0.618 of XA, D at 0.786 of XA. Bat: B at 0.382–0.50, D at 0.886 of XA. Crab: D at the 1.618 extension of XA — [unvetted summary page of Carney's ratios](https://evidencefinance.neocities.org/harmonics)
- A student study (HKUST independent project) on Gartley, butterfly, bat and crab across US stocks, forex and crypto concluded the patterns "occur infrequently in general, which results in low profitability" — [HKUST harmonic-pattern project](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/trading_harmonic_patterns/trading_harmonic_patterns.pdf) (snippet only; full text not read)
- A forum backtest of Carney's patterns reported some profitable results but ignored slippage, spreads and other costs — [EliteTrader thread](https://www.elitetrader.com/et/threads/harmonic-pattern-discovery-and-evaluation.388443/post-6246988)

### Inferences
- Cheat-sheet version of the consensus (guidelines, not rules):

| Wave | Usual Fibonacci relationship | Source strength |
|---|---|---|
| 2 | Retraces 50–61.8% of wave 1; up to 78.6% | F&P guideline; GET table says 73% land in the 50–62% band (unverifiable) |
| 3 | 1.618 × wave 1 from the end of wave 2; 2.618 × if extended | F&P guideline; GET table says 75% fall between 1.6× and 2.62× (unverifiable) |
| 4 | Retraces 23.6–38.2% of wave 3 (often sideways) | F&P guideline; GET table actually says 30–50% is the most common band (60%) |
| 5 | = wave 1, or 0.618 × wave 1; or 0.618 × (start of 1 to end of 3) added to the end of wave 4 | F&P guideline; GET |
| A-B-C zigzag | C = A; alternatives 0.618 × A or 1.618 × A | F&P guideline, no frequencies |
| Flat | B retraces about 100% of A (up to 123.6–138.2% in an expanded flat); C = A or 1.618 × A | F&P guideline, no frequencies |
| Triangle | Alternate legs related by 0.618 | F&P guideline, no frequencies |

- The GET table contradicts the popular "wave 4 = 23.6–38.2%" cheat-sheet line: by its own numbers a 38% target sits inside a 30–50% band that catches 60% of cases, and 25% of wave 4s retrace more than 50%.
- All of these statistics are conditional on a wave count that was itself chosen with the Fibonacci guidelines in mind (a count that fits the ratios is considered "better formed"), so the frequencies are partly circular. None can be treated as an out-of-sample hit rate.

### Gaps
- The commonly quoted "wave B retraces 38–79% of A in zigzags and 90–138% in flats" ranges were not found in a primary source in this pass; the flat figures (1.236/1.382) are in Frost & Prechter, the zigzag B range is unsourced here.
- No published frequency statistics found from Elliott Wave International, Constance Brown, Carolyn Boroden or Joe DiNapoli. Their books were not accessible; I cannot report their specific numbers and nothing suggests they publish sample-based hit rates.
- Miner's wave targets come from an unverified Scribd summary, not the book text.
- The GET statistics have no disclosed sample, period or market — I could not find the underlying research (attributed to Tom Joseph's Advanced GET work).

## 4. What are "confluence"/"clusters" and the "golden pocket"?

### Takeaway
A cluster is a narrow price band where several Fibonacci measurements from different swings (retracements plus projections) coincide; practitioners treat it as stronger than any single level. The "golden pocket" is the 0.618–0.65 retracement band, a crypto-community label from the late 2010s with no additional mathematics behind the 0.65 edge.

### Cited Findings
- Miner: when an internal retracement and an alternate price projection cluster near each other, the overlap identifies a narrower area where a correction might end — [Miner, ch. 4 (O'Reilly listing)](https://www.oreilly.com/library/view/high-probability-trading/9780470181669/10_chapter-04.html)
- Golden pocket = "the zone between the 0.618 and 0.65 levels of a Fibonacci retracement"; some traders use 0.66 or 0.666 as the outer bound. The 0.618 edge is mathematical; the "pocket" label spread through crypto communities and trading content in the late 2010s — [LuxAlgo concept library](https://www.luxalgo.com/library/concept/golden-pocket.md)
- It is described as "a very popular entry level if you assume bullishness" — [CoinGecko Learn](https://www.coingecko.com/learn/what-is-golden-pocket-golden-ratio-trading)
- Academic test relevant to "zones": Tsinaslanidis, Guijarro & Voukelatos (2022) drew zones around automatically identified Fibonacci levels in three equity markets and found the width of the zone is positively related to the probability of a bounce, while price behaviour inside Fibonacci zones did not differ statistically from non-Fibonacci zones — [Expert Systems with Applications, DOI 10.1016/j.eswa.2021.115893, repository record](https://riunet.upv.es/handle/10251/195083) (abstract only)
- In FX, six firms' published support/resistance levels agreed with each other only about 30% of the time on average (range 13–38% across firm pairs), and Osler did not find that levels agreed on by several firms were better at predicting intraday trend interruptions — [Osler 2000, FRBNY Economic Policy Review](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf)

### Inferences
- The Tsinaslanidis result is the key caution for clusters and golden pockets: a wider band catches more reversals simply because it covers more price, not because the Fibonacci label adds information. A "cluster" built from many swings and many ratios has the same property.
- 0.65 is not a Fibonacci-derived number. The pocket is effectively "61.8% plus a tolerance of about 3 points", which also happens to sit next to the Gann two-thirds level (66.7%).

### Gaps
- No statistical test of the golden pocket specifically (on BTC, ETH, SOL or anything else) was found; only anecdotal chart posts.
- Boroden's cluster rules (how many levels, how tight) were not accessible.
- Osler's "agreement" result is for intraday FX support/resistance in general, not Fibonacci clusters.

## 5. What does the evidence say? Do prices respect Fibonacci levels more than chance?

### Takeaway
The rigorous tests say no: on the Dow (1915–2003) and on thousands of trend corrections in US and German stocks (1974–2015), retracement sizes are smoothly distributed with no excess at 38.2% or 61.8%, while the non-Fibonacci 50% and 100% levels do show small, local, short-term clustering. The studies that report Fibonacci "working" are small, ignore costs, or cannot separate the Fibonacci level from an arbitrary one.

### Cited Findings

Batchelor & Ramyar, "Magic numbers in the Dow" (Cass Business School working paper, 2005/2006) — read in full:
- Sample: Dow Jones Industrial Average, 22,194 trading days, January 1915 – June 2003 (closes only to October 1928, daily high/low range thereafter) — [paper](https://openaccess.city.ac.uk/id/eprint/16276/)
- Method: turning points found with a rule-based algorithm adapted from Pagan & Sossounov (21-day window each side, minimum cycle 42 trading days, minimum phase 10 days unless the move exceeds 5%), giving 430 turning points; a qualified technical analyst confirmed the swings looked realistic. Median bull phase 9.5% over 50 days; median bear phase 9.7% over 42 days — [paper](https://openaccess.city.ac.uk/id/eprint/16276/)
- Ratios tested: retracements and projections, in bull and bear phases, measured as price level, log price, percent change and duration (16 series), against round ratios 0.5, 1, 1.5, 2 and Fibonacci ratios 0.382, 0.618, 0.786, 1.382, 1.618, 2.618, 4.236, with a ±0.025 band. Significance from 2,000 replications of a stationary block bootstrap (average block 20 days) — [paper](https://openaccess.city.ac.uk/id/eprint/16276/)
- Result: "only 15 of the 144 ratios exceed 0.90. This is only slightly more than the 14.4 that we would expect to observe under the null", and "there is no consistency in the type of ratio or Fibonacci number at which these few significant results occur". Robust to block lengths of 10 and 40 days and bands of ±0.01 and ±0.05 — [paper](https://openaccess.city.ac.uk/id/eprint/16276/)
- Conclusion: "the idea that round fractions and Fibonacci ratios occur in the Dow can be dismissed." This is a test of clustering, not a trading test, so costs are not relevant — [paper](https://openaccess.city.ac.uk/id/eprint/16276/)

Kempen (2016), "Fibonaccis Are Human (Made)", IFTA Journal — read in full:
- Sample: every stock in the then-current Dow 30, Nasdaq 100 and DAX 30, daily charts, January 4, 1974 – January 30, 2015; swings extracted by an automated MinMax process driven by MACD at three sensitivity settings (primary, secondary, tertiary trends) — [IFTA Journal 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf)
- Result: at 10% bin resolution no retracement level is statistically significant. At 1% and 0.1% resolution the 100% retracement is significant for secondary and tertiary trends and the 50% level for tertiary trends; "even with a resolution of 0.1% the Fibonacci retracements are not significant for any trend class … there is no empirical basis for excelling the Fibonacci retracements over any other retracements" — [IFTA Journal 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf)
- Interpretation offered: 50% and 100% effects look like self-fulfilling behaviour (they fade for longer trends, where a real market property would persist) — [IFTA Journal 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf)
- Follow-up: Kempen & Maier-Paape find retracement sizes in S&P 100 and Euro Stoxx 50 stocks (January 1989 – January 2016) follow an approximately log-normal distribution, i.e. smooth and single-peaked, with parameters roughly independent of scale — [arXiv 1605.03559](https://arxiv.org/abs/1605.03559)

Arthur Merrill (1977), *Filtered Waves*:
- Concluded there is "no reliably standard retracement"; summarised as extensive backtests over thousands of stocks finding 38%, 50% and 62% no likelier than any other retracement value — [Wikipedia, citing Merrill 1977](https://en.wikipedia.org/wiki/Fibonacci_retracement) (secondary; book not read)

Tsinaslanidis, Guijarro & Voukelatos (2022), Expert Systems with Applications — abstract only:
- Automatic retracement identification across three equity markets; bounce probability rises with zone width; behaviour in Fibonacci zones not statistically different from non-Fibonacci zones; "does not necessarily imply a profitable strategy, but may explain why Fibonacci retracements are widely used" — [repository record](https://riunet.upv.es/handle/10251/195083)

Bhattacharya & Kumar (2006), Annals of Economics and Finance 7(1): 185–196 — read in full:
- Sample: about 1,200 daily closes of the S&P 500, April 1, 1998 – March 31, 2003 — [paper](http://aeconf.com/Articles/May2006/aef070109.pdf)
- Method: hand-marked the seven largest drawdowns from the running maximum: 23.97%, 20.77%, 24.52%, 35.93%, 46.99%, 23.94%, 17.25%. They call four "remarkably close" to 23.6% and one close to 38.2%. They then correlate a 5/15 EMA difference with distance-to-nearest-Fibonacci-level: r = 0.3139, t = 11.36 — [paper](http://aeconf.com/Articles/May2006/aef070109.pdf)
- Authors' own caveat: "merely indicative and by no means conclusive empirical evidence". No trading rule, no returns, no costs — [paper](http://aeconf.com/Articles/May2006/aef070109.pdf)

Gurrib, Nourani & Bhaskaran (2022), Financial Innovation — read (first 100k characters):
- Sample: ten largest US energy stocks (KMI, XOM, CVX, COP, SLB, EOG, OXY, MPC, PSX, VLO) and four small "energy cryptos" (SNC, POWR, GRID, TSL); daily closes, November 21, 2017 – January 17, 2020; 543 observations per stock — [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- Rule: in an uptrend (positive 50-day regression slope) go long on a cross above the 23.6% level and exit on a cross below 61.8%; mirror-image shorts in downtrends; one share per trade; unrestricted shorting — [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- Results (Fibonacci only): total returns ranged from −770% (OXY) to +177% (COP); best stock Sharpe ratio 0.139 (COP), worst −0.470 (OXY). Buy-and-hold was negative for six of ten stocks and for all four cryptos (about −94% to −99%), so "beating buy-and-hold" is a low bar in this window. One crypto's result rests on very few trades — [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- Adding a 50-day price-crossover filter "did not result in superior total returns" and produced fewer or no trades — [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- Transaction costs are not mentioned; returns are per-share point sums; results are not long-only — [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)

Osler (2000), "Support for Resistance", FRBNY Economic Policy Review — read in full:
- Sample: support/resistance levels published daily by six FX firms, 1996–98, for dollar-mark, dollar-yen, dollar-pound; tested on one-minute quotes, 9 a.m.–4 p.m. New York, against 10,000 sets of artificial levels — [paper](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf)
- Result: rates bounced off arbitrary levels 56.2% of the time and off published levels 60.8% of the time; significant at 5% for all but three of sixteen firm-currency pairs; edge of 4.2 points (mark), 5.6 (yen), 4.0 (pound); predictive power lasted at least five business days — [paper](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf)
- More than 70% of the published levels ended in 0 and 96% ended in 0 or 5 — these were round numbers, not Fibonacci levels. The paper mentions the 50% rule and 38.2%/61.8% only as background — [paper](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf)
- No trading profitability or cost analysis — [paper](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf)
- Osler's follow-up links the effect to stop-loss and take-profit orders clustering at round numbers — [FRBNY Staff Report 125](https://fraser.stlouisfed.org/files/docs/publications/frbnysr/frbny_sr125.pdf) (search summary only)

Lower-quality / informal tests:
- HKUST student project on US Vanguard ETFs: Fibonacci retracement trading "might lead to unprofitable results, significantly underperforming the passive trading strategy" — [HKUST project](https://cse.hkust.edu.hk/~rossiter/independent_studies_projects/fibonacci_trading/fibonacci_trading.pdf) (snippet only; site blocked)
- Liberated Stock Trader backtest (2022 decline and recovery, Nasdaq 100 stocks and indexes, 102 instruments): Fibonacci levels failed to mark a turning point 63% of the time; 61.8% no more likely to hold than other levels (about 21%) — [Liberated Stock Trader](https://www.liberatedstocktrader.com/how-to-use-fibonacci-retracement/) (search summary; method lightly described)
- Bitcoin: no peer-reviewed test found. Available material is single-episode case studies and user scripts; one TradingView script author reports no Fibonacci level held more often than a random line in the same swing on crypto charts — [TradingView script page](https://www.tradingview.com/script/bsyWy3RX/) (anecdotal)

### Inferences
- Scorecard:

| Study | Market / period | Tests | Finding | Costs |
|---|---|---|---|---|
| Batchelor & Ramyar 2005/06 | DJIA 1915–2003, daily | Clustering of 144 ratio counts vs bootstrap | 15 significant vs 14.4 expected by chance: no effect | n/a |
| Kempen 2016 | Dow 30, Nasdaq 100, DAX 30 stocks, 1974–2015, daily | Histogram spikes at specific retracements | None at Fibonacci levels; small spikes at 50% and 100% in shorter trends | n/a |
| Merrill 1977 | Thousands of US stocks | Retracement frequencies | No standard retracement | n/a |
| Tsinaslanidis et al. 2022 | Three equity markets | Bounce probability in zones | Wider zone = more bounces; Fibonacci zones no different from others | Not a profit test |
| Bhattacharya & Kumar 2006 | S&P 500 1998–2003 | Seven hand-picked drawdowns | "Indicative" support; not a valid test | None |
| Gurrib et al. 2022 | 10 energy stocks, 4 small cryptos, 2017–2020 | Long/short level-cross rule | Beat a collapsing buy-and-hold; Sharpe ratios near zero or negative | Ignored |
| Osler 2000 | FX intraday 1996–98 | Published S/R vs random levels | 60.8% vs 56.2% bounce rate; levels were round numbers | Not tested |

- The pattern across studies: levels that many people watch for a non-Fibonacci reason (round numbers, 50%, 100% = the prior high or low) show a small, real, short-lived effect; levels that are distinctive to Fibonacci (38.2%, 61.8%, 78.6%, 161.8%) do not.
- Nothing here is specific to BTC, ETH or SOL on daily/weekly bars. The equity evidence is the closest proxy, and the only crypto study (Gurrib) uses illiquid micro-cap tokens that say little about majors.
- No study found shows a long-only Fibonacci rule on US large caps or ETFs beating buy-and-hold after costs.

### Gaps
- Lo, Mamaysky & Wang (2000) was not researched in this pass; it tests kernel-identified chart patterns (not Fibonacci levels) and is cited by both Batchelor & Ramyar and Bhattacharya & Kumar as the precedent for objective pattern tests. Its results are not reported here.
- Tsinaslanidis et al. full text (markets, dates, zone widths, bounce definition) not accessible; the task brief's 2021 "What makes trading strategies based on chart pattern recognition profitable?" title was not located — the relevant Fibonacci paper is the 2022 Expert Systems with Applications one.
- HKUST ETF study numbers (period, returns) not retrieved.
- No rigorous Bitcoin/Ethereum/Solana Fibonacci study exists that I could find.
- Batchelor & Ramyar test one index only; no replication on individual stocks or weekly bars was found beyond Kempen.

## 6. Does the depth of a pullback predict continuation, regardless of the Fibonacci label?

### Takeaway
Yes, in the one large dataset that measures it: the deeper the correction, the less likely the trend survives, and the relationship is smooth rather than stepped at Fibonacci levels. In Kempen's data a correction that has gone past roughly 43–47% of the prior leg is already more likely to break the trend than to resume it, and past two-thirds the trend breaks about 65% of the time.

### Cited Findings
All from Kempen (2016), Dow 30 / Nasdaq 100 / DAX 30 constituents, daily bars, 1974–2015, automated swing detection; "retracement" = size of the correction as a fraction of the preceding trend leg, and a retracement above 100% means the trend failed — [IFTA Journal 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf):
- Unconditional probability that a trend continues (correction ends before 100%): 58.7%.
- Corrections are deep on average: median 85%, mean 112% (115% for primary trends). Only 5% of corrections are 25% or smaller; 75% are 137% or smaller.
- Only 23% of corrections end before the 50% level; 86.6% reach at least 38.2% (81% for primary trends); only 33.0% end at or before 61.8%.
- "Already when passing the 43.3% level, the trend is more likely to break than to continue" (46.5% for primary trends).
- After a correction exceeds 66.67%, the probability that the trend breaks is 65.1%.
- Among trends that do continue: 83.9% of corrections are at least 33% deep (86.1% for primary trends), and 62.6% are 66.67% or shallower.
- The highest-density area for reversals is around the 50% retracement.
- Retracements in downtrends are larger on average than in uptrends (so rallies in bear markets retrace more than dips in bull markets) — [Kempen & Maier-Paape, arXiv 1605.03559](https://arxiv.org/abs/1605.03559)
- Practitioner version of the same idea (no statistics): "When Wave 2 is a shallow retracement (38.2%), Wave 3 tends to be extended" — quoted in a search summary of practitioner pages, exact page not confirmed; the same guideline set appears in [LuxAlgo, Fib wave relationships](https://www.luxalgo.com/library/concept/fib-wave-relationships.md) (lore, no statistics)
- Informal S&P 500 study (declines of 20%+ since 1950) reported stocks tended to be more bullish after reclaiming certain retracement levels; benchmark is subsequent returns, not random levels — [Schaeffer's Research 2020](https://schaeffersresearch.com/content/analysis/2020/05/13/fibonacci-levels-and-a-silver-lining-for-stocks) (search summary only)

### Inferences
- Useful reframing for a long-only trader: the information is in "how deep", not in "which Fibonacci line". Shallow pullbacks (under about 40% of the prior leg) are the minority but are associated with trend survival; a pullback that reaches the classic 61.8% "buy zone" has, in Kempen's data, already moved into territory where failure is more likely than continuation.
- This conflicts with the Elliott convention that wave 2 "normally" retraces 50–61.8%: by Kempen's numbers a correction that deep has worse than even odds. The two are reconcilable only because Elliott counts are applied selectively to moves that subsequently worked.
- Caveat on transferability: Kempen's swings come from a MACD-based algorithm, which produces deeper measured corrections (median 85%) than a discretionary chartist picking "obvious" swings. The direction of the effect should carry over; the exact thresholds (43%, 67%) should not be quoted as universal.
- It also means a stop "below the 78.6%" or "below the start of wave 1" is consistent with the data: the 100% level (the prior swing low) is the one level with measurable clustering.

### Gaps
- No equivalent depth-versus-continuation table found for ETFs or for BTC/ETH/SOL, or for weekly bars. This is straightforward to compute in-house: detect swings objectively, bucket pullback depth (0–23.6, 23.6–38.2, 38.2–50, 50–61.8, 61.8–78.6, 78.6–100), and measure the share that go on to exceed the prior high before breaking the prior low.
- Kempen's probabilities are for trend continuation, not profitability; no return or cost figures.
- The Schaeffer's study details were not read.

## 7. How do practitioners place entries, stops and targets around Fibonacci levels?

### Takeaway
The standard playbook is: wait for a pullback into the 50–61.8% zone (or the 0.618–0.65 golden pocket), require a confirmation signal rather than buying the line blind, place the stop beyond the next level or beyond the swing origin, and take profits at the prior high and at the 100% / 161.8% projections. None of the sources found attaches verified win rates or expectancy to these rules.

### Cited Findings
- Levels are alert zones, not triggers: "These retracement levels are not hard reversal points"; StockCharts' examples wait for confirmation (a hammer on high volume near the 62% level followed by a breakout; a gap down plus MACD crossing below its signal line), and list candlesticks, price patterns, momentum oscillators, moving averages and volume as confirmation tools — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)
- Depth labels used for setup selection: 23.6% = shallow ("flags or short pullbacks"); 38.2–50% = moderate; 61.8% = golden retracement — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)
- Golden pocket (0.618–0.65) is treated as an entry area on the assumption of a bullish trend; it marks where a decision is likely, not a guaranteed reversal — [CoinGecko Learn](https://www.coingecko.com/learn/what-is-golden-pocket-golden-ratio-trading); [LuxAlgo](https://www.luxalgo.com/library/concept/golden-pocket.md)
- Miner: build the entry zone from the overlap of an internal retracement (38.2/50/61.8/78.6%) with an alternate price projection (62/100/162%) — [Miner, ch. 4 (O'Reilly listing)](https://www.oreilly.com/library/view/high-probability-trading/9780470181669/10_chapter-04.html); targets from 100% and 162% projections and 127/162/262% external retracements — [Miner glossary](https://www.oreilly.com/library/view/high-probability-trading/9780470181669/18_glossary.html)
- Elliott-based targets: wave 3 at 1.62× (or 2.62×) wave 1 projected from the end of wave 2; wave 5 at 0.62× or 1.0× the 0–3 distance added to the end of wave 4; wave 2 entry zone 50–62% — [eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf)
- The one academically tested mechanical rule (enter on a cross above 23.6% in an uptrend, exit on a cross below 61.8%) produced near-zero or negative Sharpe ratios before costs — [Gurrib et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)
- The prior swing extreme (100% retracement) is the one level with measurable short-term clustering — [Kempen 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf)
- Stop-loss and take-profit orders cluster at round numbers, which helps explain why widely watched levels can act as support/resistance — [Osler, FRBNY Staff Report 125](https://fraser.stlouisfed.org/files/docs/publications/frbnysr/frbny_sr125.pdf)

### Inferences
- Typical long-only template implied by the sources (a description of practice, not a tested system):
  1. Identify an impulse leg up (candidate wave 1, or wave 3 for a wave-4 entry).
  2. Mark 38.2%, 50%, 61.8%, 78.6% of that leg. Wave-2-style entry zone: 50–61.8% (golden pocket 61.8–65%). Wave-4-style entry zone: 23.6–38.2% (GET's own table suggests 30–50% is more realistic).
  3. Wait for a trigger inside the zone (reversal bar, momentum turn, volume expansion on the bounce).
  4. Stop: below the 78.6% level (tighter) or below the leg's origin, the 100% level (the Elliott invalidation point, since wave 2 may not retrace beyond the start of wave 1).
  5. Targets: prior swing high first; then the 100% projection (new leg equals the old leg); then 161.8%.
- Reward/risk arithmetic on the worked example in section 2 (A = 100, B = 150): buying 119.10 (61.8%) with a stop just under 100 risks about 19 points for 31 points to the prior high (about 1.6 to 1) and about 81 points to the 161.8% projection measured from the 119.10 low (target 200.00, about 4.2 to 1). A stop under 78.6% (110.70) roughly halves the risk but sits inside the range where deep wave 2s are said to end.
- Combining sections 5–7: the defensible parts of the playbook are the ones that do not depend on Fibonacci numbers — trade with the trend, buy pullbacks rather than breakouts, use the prior swing low as invalidation, scale targets to the size of the prior leg, and demand confirmation. The specific ratios function as a consistent, pre-committed way of defining zones, not as levels the market has been shown to respect.

### Gaps
- The widely repeated "stop below 78.6% / below the start of wave 1; targets at 100% and 161.8%" rule set was not found stated in one primary practitioner source in this pass; it is assembled from the sources above and from common usage. Flag as practitioner convention.
- No source gives verified win rate, average win/loss or expectancy for any Fibonacci entry/stop/target template, with or without costs.
- Boroden's, Brown's and DiNapoli's specific entry/stop rules (e.g. DiNapoli's objective points at 0.618, 1.0 and 1.618 of the prior leg) were not accessible and are not reported.
