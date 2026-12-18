# Volume leads the tests; waves follow

Elliott wave, Fibonacci and volume can all be written as exact bot rules, but the independent evidence ranks them in the opposite order to their fame: volume has modest academic support, the depth of a pullback matters while the specific Fibonacci lines do not, and no controlled test found shows a mechanical Elliott wave rule beating chance. The three hard Elliott rules (wave 2 never passes the start of wave 1, wave 3 is never the shortest, wave 4 does not enter wave 1's ground) are still valuable to a bot, because they give precise "this count is wrong" price levels that work as stops and skip-filters. On Fibonacci, tests on the Dow from 1915 to 2003 and on thousands of stock corrections from 1974 to 2015 found no extra turning points at 38.2% or 61.8%; the levels that do show a small effect are 50% and 100%, which are not Fibonacci numbers. On volume, unusually heavy volume has been followed by slightly higher returns over the next month, sharp falls on heavy volume in large US stocks have tended to bounce, and momentum winners with quiet volume have lasted longer, but every effect is small (about 0.25% to 0.5% over 20 days before costs) against iMoneyPilot's 0.3% and 1.0% round trips. The practical plan is therefore to bolt each idea onto an existing bot as a filter or exit, because a filter only removes trades and adds no cost, and to run every add-on beside a twin bot without it. Volume add-ons go first (the share dip bots, the weekly oversold bot, the momentum bots), pullback depth and wave position second, and stand-alone wave trades last. Our own five-year tests found that most refinements changed nothing, so the honest expectation is that one or two of these add-ons will earn a place and the rest will tie with their twins.

## The wave rulebook is three hard rules and many habits

The source for everything in this section is Frost and Prechter's *Elliott Wave Principle*, read through Elliott Wave International's own course text in a third-party copy ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)). The basic shape is five waves in the direction of the larger trend followed by three waves against it, eight in all, and the same shape repeats at every size. The book separates rules, which "govern all waves to which they apply", from guidelines, which are "typical, yet not inevitable". The authors say they found only one case in many years where a rule appeared to be broken, and that analysts who routinely break the rules "are practicing some form of analysis other than that guided by the Wave Principle" ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)).

### Hard rules: any one failure kills the count

| Rule (for a rise; turn upside down for a fall) | What it means as a price level |
|---|---|
| Wave 2 never retraces more than 100% of wave 1 | Price at or below the start of wave 1 cancels the count. This is the stop for a wave 3 trade |
| Wave 3 always travels beyond the end of wave 1 | No new high above wave 1's top means it is not a wave 3 |
| Wave 3 is never the shortest of waves 1, 3 and 5 (measured in percentage terms first) | If wave 3 is shorter than wave 1, wave 5 must stay shorter than wave 3, which gives a ceiling for wave 5 |
| Wave 4 does not enter the price ground of wave 1 (in an impulse) | Price back at wave 1's top during wave 4 cancels the count. This is the stop for a wave 5 trade |
| Wave 4 never retraces more than 100% of wave 3 | Automatically true if the previous rule holds |
| Wave 3 is itself always a five-wave impulse; waves 1 and 5 are five-wave moves | Needs a smaller-scale count to check |
| Corrections are never fives | A five-wave move against the trend is only part of a correction, never the end of it |

The overlap rule is stated as absolute for ordinary "cash" markets. The book allows that leveraged futures can show rare, brief overlap, and the wedge-shaped diagonal is the one five-wave pattern where wave 4 "almost always" overlaps wave 1 ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)). When an apparent wave 4 overlaps wave 1, or an apparent wave 3 is the shortest, the book's instruction is to relabel, almost always as a series of first and second waves with an extended third still to come.

### Motive patterns: the five-wave moves

| Pattern | Where it appears | Inner structure | Wave 4 into wave 1? | What it says |
|---|---|---|---|---|
| Impulse | Waves 1, 3, 5, A, C | 5-3-5-3-5 | Forbidden | The normal trend move; fits a parallel channel |
| Extension | Usually wave 3 in stocks; wave 5 in commodity bull markets | One wave stretched into five clear sub-waves, so the whole counts as nine | Forbidden | "The vast majority" of impulses extend in one, and only one, wave |
| Truncated fifth | Wave 5 | Five sub-waves | n/a | Wave 5 fails to pass wave 3's end; often after a very strong third; warns of a sharp reversal |
| Ending diagonal | Wave 5 or C | 3-3-3-3-3, converging wedge | Expected | The move has gone "too far too fast"; usually fully retraced to where the wedge began |
| Leading diagonal | Wave 1 or A | 5-3-5-3-5 wedge | Expected | Rare; speed slows in its fifth sub-wave, unlike a run of first and second waves, which speeds up |

All quotations and placements are from the course text ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)). The finer rules for diagonals (wave 3 shorter than wave 1 and wave 5 shorter than wave 3 in a contracting wedge; waves 2 and 4 usually retracing about 66% to 81%) come from a paraphrased copy of the book's appendix and should be checked against a printed edition before anyone hard-codes them ([rules summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)).

### Corrective patterns: the three-wave moves

| Pattern | Inner structure | Checkable test | Typical place |
|---|---|---|---|
| Zigzag (sharp) | 5-3-5 | B ends "noticeably" short of where A began; C normally ends beyond A's end. Double and triple zigzags occur | Wave 2 "frequently"; wave 4 rarely |
| Flat (sideways) | 3-3-5 | B returns to about the start of A. Regular: C ends slightly past A. Expanded: B goes beyond the start of A and C goes well past A; this is the common kind. Running: C falls short of A; so rare that labelling one early is "wrong nine times out of ten" | Wave 4 "frequently"; around extensions |
| Triangle | 3-3-3-3-3, labelled a-b-c-d-e | Five overlapping legs between converging lines (contracting) or diverging lines (expanding); volume and volatility usually shrink | Only before the final move: wave 4, wave B, or the last part of a combination |
| Combination (double or triple three) | W-X-Y(-X-Z) | Simple corrections joined sideways; never more than one zigzag and never more than one triangle, and a triangle only at the end | Extends a correction in time after the price target has been met |

Structures, quotes and placements are from the course text ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)). The numeric thresholds that are often quoted (B retraces at least 90% of A in a flat; B typically 38% to 79% of A in a zigzag) come only from the paraphrased appendix copy and carry the same warning ([rules summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)). A useful counting shortcut from the book: "a count of 9, 13 or 17 with few overlaps is likely motive, while a count of 7, 11 or 15 with numerous overlaps is likely corrective."

### Guidelines: habits that rank the valid counts

| Guideline | Statement |
|---|---|
| Alternation | If wave 2 is sharp, expect wave 4 to be sideways, and the reverse. Elliott called it nearly a law; Frost, Prechter and Bolton treat it as something to look for |
| Equality | Two of the three motive waves tend to be equal in size and time, especially waves 1 and 5 when wave 3 extends; failing that, a 0.618 relationship |
| Channel | Join the ends of waves 2 and 4, draw a parallel through the top of wave 3 (or wave 1 if wave 3 was near-vertical); the parallel estimates the end of wave 5 |
| Throw-over | Heavy volume as wave 5 nears the channel line warns of a brief break above it, confirmed by an immediate fall back inside |
| Depth | Corrections, especially fourth waves, tend to end within the range of the previous fourth wave of one smaller size |
| After a triangle | Wave 5 is often swift and travels about the width of the triangle's widest part |
| Right look | A count must look like the textbook picture; forcing misshapen patterns is "extremely dangerous" |

All from the course text ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)). The book gives no figures for how often any guideline holds.

### Personality and typical volume of each wave

| Wave | Mood | Behaviour | Typical volume (below Primary size, which covers daily and weekly swings) |
|---|---|---|---|
| 1 | Doubted; most still think the trend is down | About half are part of a base and are "heavily corrected" | "A subtle increase in volume and breadth" |
| 2 | "Thoroughly convinced that the bear market is back" | Often gives back most of wave 1 | "Low volume and volatility indicate a drying up of selling pressure" |
| 3 | Confidence returns; the trend is "unmistakable" | Breakouts, gaps, the broadest participation | "Usually generate the greatest volume and price movement" |
| 4 | Frustrating | Mostly sideways; laggards start to top | Not stated for wave 4 itself; triangles show "decreasing volume and volatility" |
| 5 | Optimism "extremely high" | Narrower, slower than wave 3 | "Lesser volume as a rule in a fifth wave as opposed to the third"; equal or greater volume signals a fifth-wave extension |
| A | Taken for a normal pullback | First real technical damage | Not stated |
| B | "Phonies… sucker plays, bull traps" | Narrow, unconfirmed | "Usually show a diminution of volume" |
| C | Fear takes over | "Persistent and broad", with most properties of a third wave | Not stated separately |

Quotations are from the wave personality and volume sections ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf); [Elliott Wave International](https://www.elliottwave.com/?p=8491)). Two cautions matter for the bots. The descriptions were written for US stock indexes, so applying them to single shares or coins is an extension the book does not test. And the low volume in wave 4 that most cheat sheets show is an inference from the general statement that "late in a corrective phase, a decline in volume often indicates a decline in selling pressure", not a direct statement about wave 4.

## Fibonacci ratios are one formula with different anchors

Only some of the lines on a Fibonacci tool come from the Fibonacci sequence. The golden ratio, 1.618, is what consecutive Fibonacci numbers converge to; 61.8% is its inverse, 38.2% and 23.6% are the square and cube of 0.618, and 161.8%, 261.8% and 423.6% are powers of 1.618 ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements); [Batchelor and Ramyar](https://openaccess.city.ac.uk/id/eprint/16276/)). The 50% level "is not based on a Fibonacci number"; it comes from Dow Theory ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements)). The 78.6% level is the square root of 0.618, which Frost and Prechter mention after a leading diagonal ([ratio chapter, mirror copy](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)).

| Level | Where it comes from | True Fibonacci ratio? | Usual use |
|---|---|---|---|
| 23.6% | 0.618 cubed | Yes | Shallow pullback, flags |
| 38.2% | 0.618 squared | Yes | Wave 4 pullback |
| 50% | One half (Dow) | No | Middle of the wave 2 zone |
| 61.8% | 1 ÷ 1.618 | Yes | Wave 2 pullback; the "golden" level |
| 61.8–65% | 61.8% plus a tolerance | The 65% edge is not | "Golden pocket", a crypto-community label from the late 2010s ([LuxAlgo](https://www.luxalgo.com/library/concept/golden-pocket.md)) |
| 78.6% | Square root of 0.618 | Derived | Deep wave 2; last zone before the count fails |
| 100% | Equality | No | Wave C = wave A; wave 5 = wave 1; full retrace cancels the count |
| 161.8% | The golden ratio | Yes | Wave 3 target; long wave C |
| 261.8%, 423.6% | 1.618 squared and cubed | Yes | Extended wave 3 or 5 |

### The three formulas

Every price tool is the same sum: a starting price plus or minus a ratio times the length of a reference move. Take A as the swing low, B as the swing high and C as the low of the pullback that follows. A **retracement** uses two points: level = B − ratio × (B − A). A **projection** (TradingView's "trend-based Fib extension", Robert Miner's "alternate price projection") uses three: level = C + ratio × (B − A). An **extension** is a retracement with a ratio above 100% ([Gurrib and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186); [Miner glossary](https://www.oreilly.com/library/view/high-probability-trading/9780470181669/18_glossary.html)). With A at 100 and B at 150, the 38.2% retracement is 130.90, the 50% is 125.00, the 61.8% is 119.10 and the 78.6% is 110.70. If the pullback ends at C = 125, the projections are 155.90 (61.8%), 175.00 (100%) and 205.90 (161.8%). One choice changes the answer on anything that has multiplied in price: the 61.8% retracement of a move from 10 to 100 is 44.4 on an ordinary scale and about 24.1 on a log scale, and the sources do not agree on which is right, so the bots must fix one and say which (our recommendation is percentage terms, matching the book's instruction for the "wave 3 not shortest" rule).

### The typical relationship for each wave

| Wave | Frost and Prechter guideline | Advanced GET manual's figures (no sample, dates or method disclosed) |
|---|---|---|
| 2 | Sharp corrections "tend more often to retrace 61.8% or 50%"; 78.6% after a leading diagonal | 12% stop by 38%; 73% end between 50% and 62%; 15% go deeper |
| 3 | Related to wave 1 "by equality, 1.618 or 2.618", measured from the end of wave 2 | Shorter than wave 1 only 2% of the time; 45% between 1.6 and 1.75 times; 30% between 1.75 and 2.62 times |
| 4 | Sideways corrections "tend more often to retrace 38.2%" | Only 15% hold between 24% and 30%; 60% end between 30% and 50%; 25% go deeper than 50% |
| 5 | Equal to wave 1, or 0.618 of it, when wave 3 extends; otherwise 0.618 or 1.0 times the distance from the start of wave 1 to the top of wave 3, added to the end of wave 4 | Same targets |
| C of a zigzag | "Usually equal to that of wave A"; "not uncommonly 1.618 or .618 times" | Not given |
| Flat | A, B and C about equal; in an expanded flat C is "often 1.618 times" A and B is sometimes 1.236 or 1.382 times A | Not given |
| Triangle | At least two alternate legs related by 0.618 | Not given |

Sources: the ratio chapter ([mirror copy](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/4.-elliott-applied/4.1-ration-analysis-and-fibonacci-time-sequences)) and the eSignal manual ([eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf)). The manual's table is the only published frequency table found, and it cannot be checked. It also contradicts the usual cheat-sheet line for wave 4: by its own numbers the common range is 30% to 50%, not 23.6% to 38.2%. All such frequencies are partly circular, because a count that fits the ratios is judged "better formed" and so is more likely to be the count that gets recorded.

### Entry, stop and target templates

These templates describe common practice assembled from several sources; no source attaches a verified win rate to any of them ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/chart-analysis/fibonacci-retracements); [eSignal Manual ch. 10](https://www.esignal.com/publicdocs/eSignal_Manual_ch10.pdf); [ta4j Elliott module](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)).

| Trade | Entry zone | Trigger | Stop (the count is wrong) | Targets |
|---|---|---|---|---|
| Buy wave 2 for wave 3 | 50% to 61.8% of wave 1 (up to 78.6%) | A turn up inside the zone, or a close above wave 1's top | Start of wave 1 (hard rule); tighter version just under 78.6% | Wave 1's top; then end of wave 2 + 1.0 × wave 1; then + 1.618 × wave 1 |
| Buy wave 4 for wave 5 | 23.6% to 50% of wave 3, above wave 1's top | The 5/35 oscillator has fallen back to zero and turns up | Top of wave 1 (hard rule) | Wave 3's top; then end of wave 4 + 1.0 × wave 1 |
| Buy the end of an A-B-C pullback in an uptrend | Where C equals A measured from B's top (variant 1.618 × A) | A turn up | Below the C low | B's top; then the high before A |
| Leave a tired fifth wave | Price above wave 3's top | Oscillator peak and volume both lower than in wave 3 | n/a | Sell, or tighten the trailing stop |

On the worked example, buying the 61.8% level at 119.10 with a stop just under 100 risks about 19 points to make 31 to the old high (1.6 to 1) and about 81 to the 161.8% target at 200 (4.2 to 1). The wave 5 trade is the weak one on arithmetic: the stop at wave 1's top is far away and the first target, wave 3's top, is near, so many wave 5 set-ups fail a simple one-to-one reward test after costs. The "5/35 oscillator" is the Elliott oscillator from Tom Joseph's Advanced GET: the 5-bar simple average of price minus the 35-bar simple average, which "should pull back to the zero line to signify the end of the Wave 4" ([eSignal](https://kb.esignal.com/hc/en-us/articles/6362141209755-Advanced-GET-Studies-GET-Oscillator)).

## Volume reads effort: heavy with the trend, quiet against it

The classical writers agree on three ideas: rising volume in the direction of the trend confirms it, extreme volume after a long move marks a climax, and very low volume on a pullback shows the other side is exhausted. Their thresholds are conventions and the secondary sources disagree on the exact numbers.

| What you see | Classical reading | Who says so | What the evidence says |
|---|---|---|---|
| Breakout on high volume | Real buying; a third-wave signature | O'Neil wants volume 40–50% above the 50-day average ([Morales and Kacher](https://www.oreilly.com/library/view/trade-like-an/9780470616536/9780470616536_pocket_pivots_and_standard_breakout_buy.html)); Weinstein about twice the recent weekly average ([LuxAlgo](https://www.luxalgo.com/library/concept/weinstein-stage-analysis/)) | Weak help: +1.8 points of average gain, but failures and throwbacks nearly triple ([Bulkowski](https://www.thepatternsite.com/VolumeStudy.html)) |
| Breakout on low volume | Suspect | Same | Not clearly worse; fewer throwbacks |
| Pullback on low volume | Sellers drying up; end of wave 2 or 4 | Frost and Prechter; Wyckoff's "secondary test" ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/market-analysis/wyckoff-analysis-articles/the-wyckoff-method-a-tutorial)) | Untested directly |
| Sharp fall on very high volume | Selling climax, capitulation | Wyckoff | Supported at 1 to 20 days in large US stocks; the opposite in crypto (see the evidence section) |
| Months of decline on heavy volume | Distribution | — | Supported: heavy-volume losers keep lagging ([Lee and Swaminathan](https://www.johnhcochrane.com/s/lee_swaminathan_returns_volume_JF.pdf)) |
| New high on lower volume than the last advance | Tired fifth wave | Frost and Prechter | Untested directly |
| Rise on low volume / fall on low volume | "No demand" (weak) / "no supply" (strong) | Volume spread analysis ([TradingView](https://www.tradingview.com/education/wyckoffmethod)) | Untested |

### Exact indicator definitions

| Indicator | Definition | Status |
|---|---|---|
| Dollar volume | Close × shares (or coins) traded that bar | The measure used in the main academic study; comparable across prices |
| Relative volume, RVOL(n) | Today's volume ÷ the simple average of the previous n bars, not counting today. n = 50 for daily bars, 10 for weekly | Our convention; O'Neil uses 50 days, Bulkowski 30 |
| Volume rank (high-volume shock) | Today's dollar volume is in the top 10% of the listing's own last 50 trading days, that is, one of the 5 heaviest of 50; "low" is the bottom 10% | Published definition ([Gervais, Kaniel and Mingelgrin](https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/9901.pdf)) |
| Volume climax | RVOL(50) of 2 or more on a wide-range bar after a long move | Convention; no authoritative number found |
| Volume dry-up | RVOL(50) of 0.5 or less | Convention |
| On-balance volume (OBV) | Running total: add the day's volume if the close is up, subtract it if down. Only the direction of the line matters | Standard ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/on-balance-volume-obv)) |
| Accumulation/distribution line | Multiplier = [(close − low) − (high − close)] ÷ (high − low); add multiplier × volume to a running total | Standard ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/accumulation-distribution-line)) |
| Chaikin money flow (20) | Sum of multiplier × volume over 20 bars ÷ sum of volume over 20 bars | Standard ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/chaikin-money-flow-cmf/)) |
| Money flow index (14) | An RSI weighted by volume: typical price (high + low + close) ÷ 3, times volume, split into up days and down days over 14 bars; index = 100 − 100 ÷ (1 + up sum ÷ down sum) | Standard ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/money-flow-index-mfi)) |
| Force index (13) | (Close − previous close) × volume, smoothed with a 13-bar exponential average | Standard ([StockCharts](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/force-index)) |
| Pocket pivot | An up-close day whose volume is larger than any down day's volume in the previous 10 sessions | Published practitioner rule ([LuxAlgo](https://www.luxalgo.com/library/concept/pocket-pivot/)) |
| Up/down volume ratio (50) | Volume on up-close days ÷ volume on down-close days over 50 bars | Our convention |

### Volume through the eight waves, as a bot can check it

The wave-by-wave picture in the personality table reduces to four comparisons a program can make on any labelled swing sequence: average volume in wave 3 is the highest of waves 1, 3 and 5; waves 2 and 4 have lower average volume than the advances beside them; volume touches a local low near the end of wave 2 or wave 4 ("a low point in volume often coincides with a turning point"); and wave 5 has lower volume than wave 3 unless it is extending. A wedge that ends with a throw-over "always ends with a spike of relatively high volume" ([EWI course text](https://c.mql5.com/3/130/Elliot_Waves.pdf)). At Primary size and above the fifth-wave rule reverses, because volume grows with the number of participants over years, so the bots should apply it only to swings of weeks and months.

Two data points matter before volume goes into any rule. For Bitcoin, Ether and Solana the bots should use Coinbase's own volume and nothing aggregated from offshore venues: a study of 29 exchanges found wash trading averaged over 70% of reported volume on unregulated exchanges and none on regulated ones ([Cong and others](https://nber.org/papers/w30783)), and Bitwise told the US regulator in 2019 that about 95% of reported Bitcoin volume was fake ([MIT Technology Review](https://www.technologyreview.com/2019/03/26/1206/nearly-all-bitcoin-trades-are-fake-apparently/)). And volume must be measured against the listing's own recent history, as the academic studies do, never as a raw number. Our own additions, not sourced: crypto weekends are structurally quieter, so crypto comparisons should use seven-day totals; and US half-day sessions, quarterly expiry days and earnings days distort volume and should be flagged.

## The evidence favours depth and volume over counts and ratios

### Elliott wave: no controlled test shows an edge

No independent study found shows a mechanically defined Elliott wave rule beating a random or buy-and-hold benchmark after costs. The favourable papers do not meet the standard a bot needs. D'Angelo and Grimaldi report that one currency pair "could be forecasted with great accuracy" from 2009 to 2015, with no statistics, benchmark or costs visible ([journal page](https://ccsenet.org/journal/index.php/ibr/article/view/68095)). The pattern-recognition papers show that software can find shapes that look like Elliott waves, which says nothing about whether those shapes predict returns ([Volna and others](https://www.bohrium.com/paper-details/multi-classifier-based-on-elliott-wave-s-recognition/813237138085642241-913)). Against that, a 2023 university project found Elliott patterns "did not have statistically significant predictive power for daily exchange rates" ([Nazarbayev University](https://nur.nu.edu.kz/handle/123456789/7226)), although its full text is restricted.

The most useful single test for our purposes is a 2026 study by the exchange Phemex on 29 crypto contracts: of 793 swings, **50.3% retraced more than the whole prior move, against 49.7% when each coin's daily moves were shuffled at random**; 14.9% of pullbacks ended in the 38.2% to 61.8% zone against 15.3% shuffled; and buying those zone pullbacks on the day the swing was confirmed won 39.5% of the time over ten days against 44.7% for all days. It is vendor content, ignores fees, rests on only 43 signals and covers a falling market ([Phemex Academy](https://phemex.com/academy/does-elliott-wave-theory-work-in-crypto)). Its base rate is still worth remembering: about half of all candidate wave 2 pullbacks will break the start of wave 1 by chance alone.

The best-known practitioner record is poor. As tracked by the Hulbert Financial Digest and collected by CXO Advisory, the trading portfolio of Prechter's newsletter showed an annualised loss of 18.1% over the 20 years to September 2005; followers who went short on his signals lost 99.2% over 15 years while the market gained 398.6%, whereas followers who simply moved to cash gained 135.2% ([CXO Advisory](https://www.cxoadvisory.com/individual-gurus/robert-prechter/)). The record was top-rated in the two years around the 2008 crash. The figures are second-hand and end in 2010. For a long-only bot the cash version is the relevant one, and it suggests the realistic prior is "roughly the market's return with less time invested", not a large edge.

The critics' central objection is subjectivity. David Aronson called the principle "as popularly practiced… not a legitimate theory, but a story", because loose guidelines and nested waves let an analyst fit any history; Mandelbrot called wave prediction "a very uncertain business" ([Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)). The fair reply, and the reason the bot league is worth running, is that code removes the subjectivity: once the swing rule and tolerances are frozen, the count can fail. The cost is that a frozen count is not what a skilled analyst does by eye, so a null result will be a result about that code, not a final verdict on the method.

### Fibonacci: the famous levels are no likelier than their neighbours

The rigorous tests say prices do not respect Fibonacci levels more than chance. Batchelor and Ramyar examined 430 turning points in the Dow from 1915 to 2003 and tested 144 combinations of ratio and measurement against randomised versions of the same data: **15 were significant where 14.4 would be expected by luck**, and they concluded "the idea that round fractions and Fibonacci ratios occur in the Dow can be dismissed" ([Batchelor and Ramyar](https://openaccess.city.ac.uk/id/eprint/16276/)). Kempen measured every correction in the Dow 30, Nasdaq 100 and DAX 30 shares from 1974 to 2015 and found "no empirical basis for excelling the Fibonacci retracements over any other retracements"; the only levels with a detectable spike were 100% and, in the shortest trends, 50% ([IFTA Journal 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf)). A 2022 paper found that wider zones catch more bounces simply because they cover more price, and that behaviour inside Fibonacci zones did not differ from other zones ([Tsinaslanidis and others](https://riunet.upv.es/handle/10251/195083), abstract only). The one trading-rule study, on ten energy shares and four small tokens over two years, produced reward-to-risk scores near zero or negative before costs ([Gurrib and others](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752186)). The studies that claim support rest on seven hand-picked falls ([Bhattacharya and Kumar](http://aeconf.com/Articles/May2006/aef070109.pdf)). There is real evidence that widely watched levels matter a little: published currency support and resistance levels turned prices 60.8% of the time against 56.2% for arbitrary levels, but those were round numbers, not Fibonacci levels ([Osler](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf)). No rigorous test on Bitcoin, Ether or Solana was found.

What does carry information is depth. In Kempen's data a trend survived its correction 58.7% of the time overall; **once a correction passed about 43% of the prior leg the trend was more likely to break than to resume, and beyond two-thirds it broke 65.1% of the time** ([IFTA Journal 2016](https://www.ifta.org/assets/docs/d_ifta_journal_16.pdf)). The relationship is smooth, with no steps at 38.2% or 61.8%. This sits awkwardly with the Elliott convention that wave 2 normally retraces 50% to 61.8%: a pullback that deep already has worse than even odds, and the two views agree only because counts are recorded for the moves that went on to work. Kempen's swings come from an automatic method that measures deeper corrections than a chartist would draw (median 85%), so the direction should carry over to our data but the exact thresholds should not be treated as universal. The defensible parts of the Fibonacci playbook are the ones that do not depend on the numbers: trade with the trend, buy pullbacks, use the prior swing low as the "wrong" level, and scale targets to the size of the prior leg.

### Volume: small, real effects whose sign depends on the horizon

Volume has the best academic support of the three, and it is modest. Gervais, Kaniel and Mingelgrin studied New York shares from 1963 to 1996: shares with a top-10% volume day outperformed those with a bottom-10% day by 0.50% over the next 20 days among large companies, about 0.25% on the buy side alone, and "the effect is even stronger when the unusually high or low trading activity is not accompanied by extreme returns". The authors themselves say the returns "are probably not directly exploitable" after costs ([Gervais, Kaniel and Mingelgrin](https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/9901.pdf)). The effect was later found across 41 countries ([Kaniel, Ozoguz and Starks](https://ideas.repec.org/a/eee/jfinec/v103y2012i2p255-279.html)). Published effects of this kind typically shrink by more than half once they are known ([McLean and Pontiff](https://Www.Gwern.net/doc/economics/2016-mclean.pdf)).

For dips, the short-horizon evidence leans toward "heavy-volume falls bounce" in large US shares. Campbell, Grossman and Wang's model, in which market makers demand a reward for absorbing forced selling, predicts that a fall on heavy volume is more likely to be followed by a rise, and they find the pattern in indexes and large shares ([Campbell, Grossman and Wang](https://papers.ssrn.com/abstract=297335)). In S&P 500 shares from 1993 to 2017, large daily moves on abnormally high volume reversed over the next 2, 5 and 20 days, while those on low volume kept drifting ([Kudryavtsev](https://ideas.repec.org/a/now/jnlrbe/105.00000109.html)). Two studies point the other way for large shares at a weekly horizon ([Cooper](https://ideas.repec.org/a/oup/rfinst/v12y1999i4p901-35.html); [Financial Analysts Journal 1994](https://rpc.cfainstitute.org/en/research/financial-analysts-journal/1994/evidence-that-trading-volume-sustains-stock-price-changes)), and in crypto, reversal profits were larger after low-volume moves than high-volume ones ([Bianchi, Babiak and Dickerson](https://ideas.repec.org/a/eee/jbfina/v142y2022ics0378426622001418.html)). Only abstracts were read for most of these, so effect sizes are unknown.

Over months the sign flips. Lee and Swaminathan found that among past losers, quiet ones recovered (over 1% a month) while heavily traded ones kept lagging (−0.21% to +0.41% a month); among past winners, quiet ones beat heavily traded ones by 2% to 6% a year after the first year; and "buying high volume winners does not enhance the performance of the price momentum strategy" ([Lee and Swaminathan](https://www.johnhcochrane.com/s/lee_swaminathan_returns_volume_JF.pdf)). So "capitulation volume" is a days-to-weeks idea, and for anything held for months the better-supported reading is that quiet is good and heavy is a warning.

For breakouts, Bulkowski's sample of over 8,000 chart patterns found heavy-volume upward breakouts gained 37.6% against 35.8% to the eventual high, but failed to gain 10% in 14% of cases against 5%, and pulled back to the breakout level 57% of the time against 18%. His own verdict: "My feeling is that volume is not important" ([Bulkowski](https://www.thepatternsite.com/VolumeStudy.html)). His figures assume a perfect exit and no costs. Finally, no study was found that measures volume by Elliott wave. The wave-by-wave volume picture is description without published numbers.

| Tool | What is supported | What is not | Verdict for the bots |
|---|---|---|---|
| Elliott wave | The hard rules give clean "wrong" levels; code removes subjectivity | Any tested edge from counting; the short-selling record | Use as a filter and a stop framework; test stand-alone trades last |
| Fibonacci | Depth of pullback predicts trend survival; 50% and 100% show small effects | 38.2%, 61.8% and other levels as special; clusters and the golden pocket | Use depth buckets and the 100% level; treat the ratios as a consistent ruler, not as magnets |
| Volume | Heavy-volume shock, small one-month premium; heavy-volume falls bounce short term in large shares; quiet winners last longer | Breakout volume as a gate; any effect in the three coins; volume by wave | Test first, as filters, in both directions |

## Nine add-ons, each against a twin, with volume first

### Shared definitions the bots need

Every rule below uses only bars that have finished. A signal on a bar's close buys at the next bar's open; costs are 0.3% a round trip for US listings and 1.0% for coins, charged to the bot and its twin alike. "ATR(14)" is the average range of the last 14 bars. Weekly bars are built from completed weeks only.

**Swings without hindsight.** A swing high or low is only known after price has moved away from it, and charting tools that redraw their last swing "repaint by design"; a test that buys at the low itself is buying at a point identified only later ([Lemonn](https://lemonn.co.in/blog/knowledge-hub/zig-zag-indicator/); [TradingView script note](https://it.tradingview.com/script/Mlb9H3VB-ZigZag-with-Real-Time-Confirmation-Stats/)). The bots therefore use a confirmed-swing rule, in the manner of the open-source ta4j Elliott module, which sizes its swing threshold by ATR(14) and uses each value only from data up to that bar ([ta4j](https://ta4j.github.io/ta4j-wiki/Elliott-Wave-Indicators.html)). The rule: after a confirmed low, track the highest close since; on the first bar that closes at least K × ATR(14) below that highest close, the high becomes a confirmed swing high, stamped with two dates, the date of the high and the date it was confirmed. Then track the lowest close since; the first close at least K × ATR(14) above it confirms the low. K is 3 on daily bars and 2 on weekly bars. A bot may use a swing only from its confirmation date onward, and the move since the last confirmed swing is the "live leg", measured to today's close. The K values are our design choice; K of 2 and 4 (daily) are run only as a stability check. The built-in proof of no hindsight is to run the detector on history cut off at any date and on the full history: every swing confirmed before that date must be identical in both.

**Wave position.** The base low is the lowest confirmed swing low of the last 104 weeks (weekly bots) or 250 days (daily bots). The up-leg number is one plus the number of confirmed swing highs since the base low: leg 1 is a possible wave 1, leg 2 a possible wave 3, leg 3 a possible wave 5, leg 4 or more is "late". A leg-3 label also requires the hard rules: the latest confirmed low is above the first confirmed high (no overlap), and the second up-leg was at least as long in percentage terms as the first (a practical stand-in for "wave 3 not the shortest" while wave 5 is unfinished). If either fails the position is "unclear".

**Pullback depth.** Depth = (top of the last up-leg − today's close) ÷ (top of the last up-leg − the confirmed low it started from), in percentage terms. The top is the highest close since that low.

**Volume measures.** Dollar volume, relative volume and the top-10%-of-50 volume rank are as defined in the volume table. Coins use Coinbase volume in seven-day totals.

### Ranked list

| Rank | Add-on | Bot it attaches to | Kind | Why it ranks here |
|---|---|---|---|---|
| 1 | Heavy-volume dip | Share dips · economy check; deep oversold shares; index RSI(2) | Entry filter | Best short-horizon evidence; 1,952 and 953 past trades give the fastest answer |
| 2 | Quiet decline | Weekly oversold turn-up | Entry filter | Evidence at the right holding period; attaches to the engine |
| 3 | Quiet winners | Stock momentum, patient 12-month and 6-month | Entry filter | Direct published result on momentum and volume |
| 4 | Pullback depth | Share dips; deep oversold shares | Entry filter | Depth is the part of Fibonacci with evidence |
| 5 | Breakout volume and wave position | Weekly new-high trend | Entry filter | Mixed evidence on volume; wave position untested |
| 6 | A-B-C count | Weekly oversold turn-up | Entry filter | Pure Elliott rule; no outside evidence |
| 7 | Tired fifth | Weekly new-high trend; momentum; crypto trend | Exit overlay | Lore only; exits were what mattered in earlier tests |
| 8 | Wave 3 breakout | New stand-alone bot | New entry | The classic Elliott trade; tested against a no-count twin |
| 9 | Coinbase volume on breakouts | Crypto trend, 20-day and 50-day high | Entry filter | Thin evidence and too few trades to conclude |

**1. Heavy-volume dip.** Base bots: "Share dips · economy check" (+0.17% a trade over 1,952 trades in our five-year replay, against −0.16% for random shares on the same days), the deep-oversold share rule (+0.24% over 953 trades) and index RSI(2) below 5 (+0.49% over 63 trades). Rule: take the base bot's signal only if the signal day's dollar volume is one of the 5 heaviest of the listing's last 50 trading days. Run three bots side by side: the base, "heavy only", and "not heavy only". Exits are unchanged. The published work predicts "heavy only" earns more per trade; the two contrary studies predict the reverse, which is why both arms run. The index version has too few trades to judge and is reported for interest only.

**2. Quiet decline.** Base bot: the weekly oversold turn-up (weekly RSI(14) back above 35 after being below 30, no stop, sold by regime; +4.70% a trade over 391 trades against +2.99% for twins). Three separate arms, each a twin of the base. Quiet half-year: take the signal only if average weekly dollar volume over the last 26 weeks is no higher than the average of the 52 weeks before that. Drying up: take it only if average weekly volume in the 4 weeks to the signal is below the 4 weeks before those (the Elliott reading of a correction's end). Climax seen: take it only if at least one week since RSI first fell below 30 had volume at least twice its prior 10-week average (the Wyckoff reading). The Lee and Swaminathan result favours the first arm; it measured turnover against other shares, and we measure against the share's own past, so this is an adaptation.

**3. Quiet winners.** Base bots: the patient 12-month and 6-month momentum bots (about +6% a trade against +3.2% to +3.7% for random shares bought the same day). Rule: on each selection day compute, for every candidate, average daily dollar volume over the last 126 days ÷ the average over the 252 days before. "Quiet" bot: take only candidates at or below the day's middle value. "Busy" bot: take only those above it. The published result predicts the quiet bot's winners last longer, which suits the patient exit.

**4. Pullback depth.** Base bots: the two share dip bots in add-on 1. At the signal close compute depth on daily confirmed swings. Run four buckets as separate bots: under 38.2%, 38.2% to 61.8%, 61.8% to 100%, and over 100% (the close is below the low the up-leg started from, so by the wave 2 rule the up-leg is cancelled). Kempen's data predict results worsen steadily with depth; Fibonacci lore predicts the 38.2% to 61.8% bucket is best. If the result is a smooth slope with no bump in the middle bucket, depth has value and the ratios do not.

**5. Breakout volume and wave position.** Base bot: the weekly new-high trend (weekly close at a 52-week high above a rising 30-week average, trailing exit of 3 weekly ATR; +3.82% a trade against +2.06%, "probably" better than twins). Volume arm: take the signal only if the breakout week's volume is at least 1.5 times its prior 10-week average (stability check at 2.0, Weinstein's figure). Wave arm: label each signal by up-leg number on weekly swings and run "legs 1 and 2 only" (possible wave 1 or 3) beside "leg 3 or later". Elliott predicts legs 1 and 2 leave more room; Bulkowski's numbers predict the volume arm brings slightly larger gains with more early pullbacks, which a 3-ATR trailing exit should survive.

**6. A-B-C count.** Base bot: the weekly oversold turn-up. At the signal, count the confirmed down-legs on weekly swings since the highest close of the last 52 weeks, treating the decline into the signal as the last down-leg. One down-leg is a possible wave A only; two is a possible finished A-B-C; three is a five-wave decline, which by the rule "corrections are never fives" means lower prices after a bounce. Run "two down-legs only" beside the base, and report results for all three buckets. A second arm adds the Fibonacci test: with two down-legs, the second is between 0.618 and 1.618 times the first in percentage terms.

**7. Tired fifth.** This is an exit overlay for the trend bots. Condition, checked each bar on an open position: the up-leg number is 3 or more; price is above the previous confirmed swing high; the highest 5/35 oscillator reading in the live leg is below the highest reading in the previous up-leg; and average volume in the live leg is below average volume in the previous up-leg. Action in the overlay bot: tighten the trailing exit from 3 ATR to 2 ATR (a second variant sells at the next open). The same condition, used at entry, makes a "skip tired signals" twin. In our five-year replay the momentum bots made money with patient exits and not with tighter ones, so tightening is as likely to cost money as to save it; the test will say.

**8. Wave 3 breakout.** A new daily bot on shares and funds. Conditions: a confirmed low L0 and a confirmed high H1 after it; the pullback from H1 has not closed below L0; the deepest close of the pullback retraced 38.2% to 78.6% of the rise from L0 to H1; and today is the first close above H1. A volume arm also requires breakout-day volume in the top 10% of the last 50 days. Stop: a close below the pullback low (variant: below L0, the hard-rule level). Target: pullback low + 1.618 × (H1 − L0), with a 26-week time limit. The breakout trigger means only L0 and H1 need to be confirmed swings, so the entry cannot repaint. Its twin is a "no-count" bot that buys any first close above the last confirmed swing high with the same stop, target and time limit; the gap between them is what the wave and Fibonacci conditions add. A wave 5 version is not proposed, because of its poor reward-to-risk arithmetic and the two extra confirmed swings it needs.

**9. Coinbase volume on breakouts.** Base bots: the kept crypto trend bots (20-day and 50-day highs). Rule: take the signal only if Coinbase dollar volume over the last 7 days is at least 1.25 times the average 7-day total of the prior 4 weeks. With 59 to 65 trades per bot in five years, and an edge that has been flat since mid-2024, this can only be reported descriptively.

### How each add-on is judged

A filter can look good simply by trading less, so each add-on needs two comparisons: against its base bot, and against a "random-thinning" twin that drops the same number of the base bot's signals at random, repeated many times. An add-on is kept only if it beats both, in both halves of the five years, and if its neighbouring settings (K of 2 or 4, the alternative thresholds named above) point the same way. The settings above are fixed before the test is run. Counting every arm, the list is more than 30 bots; at the usual one-in-twenty standard, one or two of them will pass by luck, so anything kept goes on probation in the live paper league, as the earlier kept bots did.

Sample size limits what can be learned, and the following is our arithmetic, not a published figure. With about 300 trades and typical trade-to-trade variation, a difference smaller than about 1% a trade cannot be told from luck; with the 1,000 to 2,000 trades of the dip bots, the detectable difference falls to a few tenths of a percent, which is why the dip add-ons rank first. Trades cluster after market sell-offs, so the true number of independent observations is lower than the count. The first output of the engine should be a plain table of how many confirmed swings and qualifying signals each rule produces, before any profit figure is looked at.

## TradingView is for your eye; the bots compute their own signals

The TradingView chart embedded in iMoneyPilot can show volume bars and offers Fibonacci retracement and extension tools and Elliott wave drawing tools, so you can check any bot's call the way you would check your own count. It is a display window: the chart loads in your browser from TradingView and does not hand prices, volume or your drawings to the iMoneyPilot server. The bots therefore have to work out every swing, depth, wave position and volume reading themselves from the daily price and volume data the nightly run already downloads, using the definitions above.

Three habits make the by-eye check fair. Each bot call should print the swing points it used, with both dates (when the high or low occurred and when it was confirmed) and the levels it calculated, so you can anchor the Fibonacci tool on exactly the same bars. For coins, set the chart to the Coinbase symbol so the volume matches what the bot saw. And treat automatic Elliott scripts on TradingView with care: one popular pattern script states that its signals are confirmed only after the swing length has passed and that it may repaint ([TradingView script](https://www.tradingview.com/script/Jjjct8vV/)), which means its history can look cleaner than anything a bot could have traded.

## Conclusion

The most useful thing Elliott wave gives a rule-based bot is not a forecast but a discipline your own practice already uses: every count names the price at which it is wrong. Translated into code, that becomes three things the evidence can live with, namely a stop at the level where the swing structure fails, a measure of how deep a pullback has gone, and a measure of how old a trend is. Fibonacci survives as the ruler for the second of these, with the ratios acting as consistent, pre-committed bucket edges, and the test in add-on 4 will show directly whether the 38.2% to 61.8% bucket is special on our own listings or whether results simply slide with depth, as the large studies predict.

Volume changes the picture more than the wave count does, because its meaning turns over with the holding period: heavy volume is a reason to buy a three-day dip and a reason to distrust a six-month decline or a year-long winner. That single distinction maps cleanly onto the split the bot league already has between quick trades and long holds, and it is the part of this work most likely to move results. What remains unknown is large: nothing here has been tested on funds or on the three coins, nobody has measured volume by wave, and the published volume effects are old, small and measured before costs. The twin tests are how those gaps get closed.
