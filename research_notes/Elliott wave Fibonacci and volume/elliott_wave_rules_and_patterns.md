# Elliott Wave Principle: rules, guidelines and patterns (trader's cheat sheet notes)

Source key (used throughout):

- **[EWP-course]** = Elliott Wave International's "Elliott Wave Tutorial / course", a 69-page PDF whose text is taken almost word for word from Frost & Prechter, *Elliott Wave Principle: Key to Market Behavior* (chapters 1-3). I downloaded and read the full text; all passages in quotation marks marked [EWP-course] are verbatim from it. URL: https://c.mql5.com/3/130/Elliot_Waves.pdf (a third-party copy; the original is on elliottwave.com, which I could not fetch in full).
- **[EWI-personality]** = elliottwave.com page "Wave Personality" (same text as the book's section): https://www.elliottwave.com/?p=8491
- **[Rules-summary]** = a study-notes site reproducing the "Summary of Rules and Guidelines for Waves" appendix from later editions of Frost & Prechter: https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave . CAUTION: I only obtained this as a paraphrase from the fetch tool, not verbatim, and it is a third-party copy. The wording is not quotable; the content matches what I know of the book's appendix, but numbers taken only from here are flagged "(Rules-summary, paraphrased)".
- **[Wikipedia]** = https://en.wikipedia.org/wiki/Elliott_wave_principle
- **[StockCharts]** = https://chartschool.stockcharts.com/table-of-contents/market-analysis/elliott-wave-analysis-articles/introduction-to-elliott-wave-theory
- **[Commodities]** = study-notes copy of the book's commodities section: https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/6.-stocks-and-commodities/6.2-commodities
- **[LuxAlgo-NEoWave]** = https://www.luxalgo.com/library/concept/neowave-logic/ (secondary, vendor glossary)

Terminology needed to read the rules: "actionary" waves move with the trend of one larger degree (labels 1, 3, 5, A, C, E, W, Y, Z); "reactionary" waves move against it (2, 4, B, D, X). "Motive" mode = five-wave structure; "corrective" mode = three-wave structure or variation. All bull-market statements invert for bear markets. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

---

## 1. What are the three inviolable rules of an impulse (exact Frost & Prechter wording, cash vs. futures caveat)?

### Takeaway
Frost & Prechter state the rules in three short paragraphs: wave 2 never retraces more than 100% of wave 1; wave 3 is never the shortest of waves 1, 3 and 5 (and always travels beyond the end of wave 1); and in an impulse wave 4 does not enter wave 1's price territory. The overlap rule is stated as absolute only for non-leveraged cash markets; futures can show rare, short-term (daily/intraday) overlap, and diagonals are the structural exception.

### Cited Findings
- Verbatim, rule group 1 (applies to ALL motive waves, i.e. impulses and diagonals): "Within motive waves, wave 2 never retraces more than 100% of wave 1, and wave 4 never retraces more than 100% of wave 3. Wave 3, moreover, always travels beyond the end of wave 1. The goal of a motive wave is to make progress, and these rules of formation assure that it will." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Verbatim, rule 2: "Elliott further discovered that in price terms, wave 3 is often the longest and never the shortest among the three actionary waves (1, 3 and 5) of a motive wave. As long as wave 3 undergoes a greater percentage movement than either wave 1 or 5, this rule is satisfied. It almost always holds on an arithmetic basis as well." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Verbatim, rule 3 with the cash/futures caveat: "In an impulse, wave 4 does not enter the territory of (i.e., "overlap") wave 1. This rule holds for all non-leveraged "cash" markets. Futures markets, with their extreme leverage, can induce short term price extremes that would not occur in cash markets. Even so, overlapping is usually confined to daily and intraday price fluctuations and even then is extremely rare." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Additional structural rule in the same passage: "the actionary subwaves (1, 3 and 5) of an impulse are themselves motive, and subwave 3 is specifically an impulse." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Definition of rule vs. guideline: "A rule is so called because it governs all waves to which it applies. Typical, yet not inevitable, characteristics of waves are called guidelines." and "A rule should never be disregarded. In many years of practice with countless patterns, the authors have found but one instance above Subminuette degree when all other rules and guidelines combined to suggest that a rule was broken. Analysts who routinely break any of the rules detailed in this section are practicing some form of analysis other than that guided by the Wave Principle." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- The diagonal exception: "diagonal triangles are the only five-wave structures in the direction of the main trend within which wave four almost always moves into the price territory of (i.e., overlaps) wave one." Note the wording is "almost always", not "always". — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- What to do when a rule fails: if the apparent wave 4 overlaps wave 1, or the apparent wave 3 is shorter than both 1 and 5, "neither is an acceptable labeling... it must be relabeled... In fact, it is almost always to be labeled as shown in Figure 1-8, implying an extended wave (3) in the making" (i.e. relabel as 1-2, i-ii: a series of first and second waves). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Popular secondary sources restate the same three rules: "Wave 2 never retraces more than 100% of wave 1", "Wave 3 cannot be the shortest of the three impulse waves", "Wave 4 never enters the price territory of wave 1". — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle); [StockCharts](https://chartschool.stockcharts.com/table-of-contents/market-analysis/elliott-wave-analysis-articles/introduction-to-elliott-wave-theory)
- A software manual (eSignal Advanced GET) is reported to allow "a 10% to 15% overlap" in futures. I saw this only as a search-result snippet, not on the page itself; it is that vendor's tolerance, not a Frost & Prechter figure. — [eSignal manual ch. 9](https://www.esignal.com/publicdocs/eSignal_Manual_ch9.pdf)
- The later-edition rule summary adds one more impulse rule: waves 1, 3 and 5 are never all extended (Rules-summary, paraphrased). — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)

### Inferences
- Mechanical form for an UP impulse with pivots P0 (start), P1..P5 (wave ends); invert the inequalities for a down impulse:
  - R1: P2 > P0 (wave 2 low stays above the start of wave 1).
  - R2: P3 > P1 (wave 3 ends beyond the end of wave 1).
  - R3: P4 > P2 (wave 4 does not retrace more than 100% of wave 3; with R4 this is automatically true in an impulse).
  - R4 (impulse only): P4 > P1, i.e. the wave 4 low stays above the wave 1 high. Frost & Prechter say "does not enter the territory", so equality (touching) is best treated as a failure in cash data; for futures/leveraged/crypto perpetual data a programmer may add a small tolerance or test on closes, but that tolerance is the implementer's choice, not a book number.
  - R5: len3 is not the smallest of {len1, len3, len5}, where len = |end - start|. The book defines the test in PERCENTAGE terms first ("greater percentage movement than either wave 1 or 5"), so for long-term or high-volatility data compare percentage (log) lengths, with arithmetic as a secondary check. Wave 3 need not be the longest; it only cannot be the shortest. Note the rule can only be finally tested once wave 5 is complete; in real time, if wave 3 < wave 1, then wave 5 must stay shorter than wave 3, which gives a hard maximum price for wave 5.
- "Three rules" is the popular shorthand; the book's actual hard list for an impulse is a little longer (wave 4 not retracing 100% of wave 3, wave 3 passing the end of wave 1, subwave 3 being an impulse, subwaves 1 and 5 being motive).
- The book tests the rules on wave extremes (it uses hourly "actual print" data). It does not explicitly say "use wicks" vs. "use closes"; for candlestick data, using high/low extremes is the strict reading.

### Gaps
- I could not fetch the pages of the printed 1978 first edition or the current edition directly from elliottwave.com (site returned summaries only), so the quotes come from EWI's own tutorial text, which reproduces the book. Minor wording differences between editions are possible.
- No Frost & Prechter number exists for "how much futures overlap is tolerable"; the 10-15% figure is a software vendor's and unverified.

---

## 2. What are the motive patterns and their internal structures?

### Takeaway
There are two motive patterns: the impulse (5-3-5-3-5, no overlap) and the diagonal (wedge-shaped, overlap normal; ending diagonal 3-3-3-3-3 in wave 5 or C, leading diagonal 5-3-5-3-5 in wave 1 or A). Impulses vary by extension (one of waves 1, 3, 5 elongated, usually wave 3 in stocks) and truncation (wave 5 fails to pass the end of wave 3).

### Cited Findings
**Impulse**
- "There are two types of motive waves: impulses and diagonal triangles." "The most common motive wave is an impulse." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Basic count: one complete cycle = 5 waves up + 3 waves down = 8 waves; these subdivide into 34 waves of the next lower degree (21 + 13), then 144; so a motive wave is 5, then 21, then 89 waves and a correction 3, then 13, then 55. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf); [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Allowed subwave types (Rules-summary, paraphrased): wave 1 = impulse or (rarely) leading diagonal; wave 3 = impulse only; wave 5 = impulse or ending diagonal; wave 2 = zigzag, flat or combination (a triangle only "upon extremely rare occasions"); wave 4 = zigzag, flat, triangle or combination. — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave); [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Extension**
- "Most impulses contain what Elliott called an extension. Extensions are elongated impulses with exaggerated subdivisions. The vast majority of impulse waves do contain an extension in one and only one of their three actionary subwaves." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- An extended wave's subdivisions can be as large as the other four waves, "giving a total count of nine waves of similar size rather than the normal count of 'five'"; "a count of nine and a count of five have the same technical significance." Extensions within extensions give 13 or 17. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- "In the stock market, the most commonly extended wave is wave 3." "In the stock market, the third wave of an extended third wave is typically an extension as well." "Extended fifths are fairly uncommon except in bull markets in commodities." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Forecasting use: "if the first and third waves are of about equal length, the fifth wave will likely be a protracted surge... Conversely, if wave three extends, the fifth should be simply constructed and resemble wave one." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Truncated fifth ("failure")**
- "Elliott used the word 'failure' to describe a situation in which the fifth wave does not move beyond the end of the third. We prefer the less connotative term, 'truncation,' or 'truncated fifth.' A truncation can usually be verified by noting that the presumed fifth wave contains the necessary five subwaves... Truncation often occurs following an extensively strong third wave." Book examples: October 1962 and year-end 1976 in US stocks. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Ending diagonal (3-3-3-3-3)**
- "An ending diagonal is a special type of wave that occurs primarily in the fifth wave position at times when the preceding move has gone 'too far too fast,' as Elliott put it. A very small percentage of ending diagonals appear in the C wave position of A-B-C formations. In double or triple threes... they appear only as the final 'C' wave." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- "Ending diagonals take a wedge shape within two converging lines, with each subwave, including waves 1, 3 and 5, subdividing into a 'three'." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Diagonal rules shared with impulses: "no reactionary subwave fully retraces the preceding actionary subwave, and the third subwave is never the shortest." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Expanding diagonal: the original text found "one case in which the pattern's boundary lines diverged" and said "we do not include it as a valid variation"; the later-edition summary does list an expanding form (Rules-summary, paraphrased). This is an edition-to-edition difference. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf); [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Later-edition diagonal rules (Rules-summary, paraphrased): wave 2 never beyond the start of wave 1; wave 4 never beyond the end of wave 2; wave 3 goes beyond the end of wave 1; wave 4 ends within wave 1's price territory; in the contracting form wave 3 is shorter than wave 1, wave 5 shorter than wave 3, and wave 4 shorter than wave 2 (expanding form: each longer). Guideline: waves 2 and 4 each usually retrace about 66% to 81% of the preceding wave. — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Throw-over and aftermath: "fifth waves of diagonal triangles often end in a 'throw-over,' i.e., a brief break of the trendline connecting the end points of waves one and three... the pattern always ends with a spike of relatively high volume when a throw-over occurs." "A rising diagonal is bearish and is usually followed by a sharp decline retracing at least back to the level where it began. A falling diagonal by the same token is bullish." Diagonals can rarely truncate, "only by the slimmest of margins." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- "Fifth wave extensions, truncated fifths and ending diagonal triangles all imply the same thing: dramatic reversal ahead." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Leading diagonal (5-3-5-3-5)**
- "a variation on this pattern occasionally appears in the wave 1 position of impulses and in the wave A position of zigzags. The characteristic overlapping of waves 1 and 4 and the convergence of boundary lines into a wedge shape remain as in the ending diagonal triangle. However, the subdivisions are different, tracing out a 5-3-5-3-5 pattern." "This pattern was not originally discovered by R.N. Elliott." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- How to tell it from a 1-2, 1-2 start: "The main key to recognizing this pattern is the decided slowing of price change in the fifth subwave relative to the third. By contrast, in developing first and second waves, short term speed typically increases, and breadth... often expands." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Edition difference: the later summary says the actionary waves of a leading diagonal usually subdivide into zigzags but sometimes look like impulses, and that wave 5 of a leading diagonal always ends beyond wave 3 (Rules-summary, paraphrased); the original text says 5-3-5-3-5. — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)

### Inferences
- Summary table for a programmer:

| Pattern | Position | Subdivision | Wave 4 / wave 1 overlap | Shape test |
|---|---|---|---|---|
| Impulse | 1, 3, 5, A, C | 5-3-5-3-5 | Forbidden (cash) | Parallel channel |
| Ending diagonal | 5, C | 3-3-3-3-3 | Expected | Converging wedge: len3 < len1, len5 < len3, len4 < len2 |
| Leading diagonal | 1, A | 5-3-5-3-5 (later editions: often 3-3-3-3-3) | Expected | Converging wedge |
| Truncation | 5 | 5 subwaves | n/a | P5 does not exceed P3 |

- A truncated fifth cannot be told from a three-wave corrective bounce by pivots alone; the book's check is that it must subdivide into five waves, so a single-degree pivot list is insufficient to confirm one.
- In a contracting diagonal the "wave 3 never the shortest" rule plus the contraction requirement means wave 1 is the longest and wave 5 the shortest.

### Gaps
- The exact verbatim text of the later-edition appendix (the full rules list for diagonals) was only obtained in paraphrase. Anyone coding the diagonal rules should check the appendix in a current printed edition.
- No frequency statistics for how often each wave extends were found in a primary source; one search snippet claimed "about 80-85% of extensions occur in wave three" from an unidentified trader post, which I treat as unverified.

---

## 3. What are the corrective patterns and the rules for each?

### Takeaway
"Corrections are never fives." Four families: zigzags (5-3-5, sharp), flats (3-3-5, sideways: regular, expanded, running), triangles (3-3-3-3-3, a-b-c-d-e: contracting incl. barrier/running, and expanding) and combinations (double/triple threes W-X-Y(-X-Z)). The hard, checkable rules are few (zigzag: B never passes the start of A; flat: B retraces at least 90% of A; triangle: converging or diverging boundaries with five overlapping threes); the rest are tendencies.

### Cited Findings
**General**
- "The single most important rule that can be gleaned from a study of the various corrective patterns is that corrections are never fives. Only motive waves are fives. For this reason, an initial five-wave movement against the larger trend is never the end of a correction, only part of it." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Two styles: "Sharp corrections angle steeply against the larger trend. Sideways corrections, while always producing a net retracement of the preceding wave, typically contain a movement that carries back to or beyond its starting level." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Categories verbatim: "Zigzags (5-3-5; includes three types: single, double, and triple); Flats (3-3-5; includes three types: regular, expanded, and running); Triangles (3-3-3-3-3; four types: three of the contracting variety (ascending, descending, and symmetrical) and one of the expanding variety (reverse symmetrical); Double threes and triple threes (combined structures)." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Zigzag (5-3-5)**
- "A single zigzag in a bull market is a simple three-wave declining pattern labeled A-B-C. The subwave sequence is 5-3-5, and the top of wave B is noticeably lower than the start of wave A." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Rules (Rules-summary, paraphrased): wave A is an impulse or leading diagonal; wave C is an impulse or (ending) diagonal; wave B is any corrective pattern; wave B never moves beyond the start of wave A. Guidelines: C is often about equal in length to A and almost always ends beyond the end of A; B typically retraces about 38% to 79% of A. — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Double/triple zigzags: "Occasionally zigzags will occur twice, or at most, three times in succession, particularly when the first zigzag falls short of a normal target... each zigzag is separated by an intervening 'three'." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Position: "Within impulses, second waves frequently sport zigzags, while fourth waves rarely do." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Flat (3-3-5)**
- "A flat correction differs from a zigzag in that the subwave sequence is 3-3-5... the B wave reaction... terminates near the start of wave A. Wave C, in turn, generally terminates just slightly beyond the end of wave A rather than significantly beyond as in zigzags." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Regular flat: "wave B terminates about at the level of the beginning of wave A, and wave C terminates a slight bit past the end of wave A." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Expanded flat (Elliott's "irregular"): "wave B of the 3-3-5 pattern terminates beyond the starting level of wave A, and wave C ends more substantially beyond the ending level of wave A." It is "far more common" than the regular flat. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Running flat: "wave B terminates well beyond the beginning of wave A as in an expanded flat, but wave C fails to travel its full distance, falling short of the level at which wave A ended." Warning: "There are hardly any examples of this type of correction in the price record. Never label a correction prematurely this way, or you'll find yourself wrong nine times out of ten." If the supposed B subdivides in five, "it is more likely the first wave up of the impulse of next higher degree." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Rules (Rules-summary, paraphrased): wave A is never a triangle; wave C is an impulse or diagonal; wave B always retraces at least 90% of wave A. Guidelines: B usually retraces 100% to 138% of A; C is usually 100% to 165% of A. Classification notes: B beyond about 105% of A with C ending beyond A = expanded flat; B beyond 100% of A with C not reaching the end of A = running flat. — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Position and context: "Flat corrections usually retrace less of preceding impulse waves than do zigzags. They participate in periods involving a strong larger trend and thus virtually always precede or follow extensions... Within impulses, fourth waves frequently sport flats, while second waves do so less commonly." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Triangle (3-3-3-3-3)**
- "Triangles contain five overlapping waves that subdivide 3-3-3-3-3 and are labeled a-b-c-d-e. A triangle is delineated by connecting the termination points of waves a and c, and b and d. Wave e can undershoot or overshoot the a-c line, and in fact, our experience tells us that it happens more often than not." Usually accompanied by "decreasing volume and volatility." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Types in the original text: contracting (symmetrical, ascending, descending) and the rarer expanding ("reverse symmetrical"). Running triangle: "it is extremely common for wave b of a contracting triangle to exceed the start of wave a." "all triangles, including running triangles, effect a net retracement of the preceding wave at wave e's end." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Later editions replace ascending/descending with "barrier" triangle: like a contracting triangle except waves B and D end at essentially the same level (Rules-summary, paraphrased). — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Subwaves: "most of the subwaves in a triangle are zigzags, but sometimes one of the subwaves (usually wave c) is more complex... In rare cases, one of the sub-waves (usually wave e) is itself a triangle, so that the entire pattern protracts into nine waves." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Contracting triangle rules (Rules-summary, paraphrased): at least four of the five waves are zigzags or zigzag combinations; wave C never moves beyond the end of wave A, wave D never beyond the end of wave B, wave E never beyond the end of wave C, so the A-C and B-D lines converge; no more than one subwave is complex. Guideline: about 60% of the time wave B does not end beyond the start of wave A (i.e. roughly 40% are running triangles). — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Expanding triangle rules (Rules-summary, paraphrased): waves C, D and E each move beyond the end of the preceding same-direction wave (lines diverge); waves B, C and D each retrace at least 100% but no more than 150% of the preceding wave; guideline 105% to 125%. — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)
- Position rule: "triangles nearly always occur in positions prior to the final actionary wave in the pattern of one larger degree, i.e., as wave four in an impulse, wave B in an A-B-C, or the final wave X in a double or triple zig-zag or combination." A second-wave triangle occurs only "upon extremely rare occasions." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Post-triangle thrust: "when a triangle occurs in the fourth wave position, wave five is sometimes swift and travels approximately the distance of the widest part of the triangle... In powerful markets, there is no thrust, but instead a prolonged fifth wave." Also: the time at which the triangle's boundary lines reach their apex often coincides with a market turning point. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Combinations (double and triple threes), W-X-Y(-X-Z)**
- "A double or triple three, then, is a combination of simpler types of corrections, including the various types of zigzags, flats and triangles. Their occurrence appears to be the flat correction's way of extending sideways action." "The reactionary waves, labeled X, can take the shape of any corrective pattern but are most commonly zigzags." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Notation: Elliott wrote A-B-C-X-A-B-C; Frost & Prechter introduced W, Y, Z so "the entire pattern is counted 'W-X-Y (-X-Z)'"; each A/B/C inside is two degrees smaller than the whole correction. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Constraints: "there never appears to be more than one zigzag in a combination. Neither is there more than one triangle." Combinations "sport triangles only as the final wave in a double or triple three." "double threes and triple threes are horizontal in character." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Purpose: in a double/triple zigzag the repetition is needed "to create an adequately sized price retracement"; in a combination "the doubling or tripling appears to occur mainly to extend the duration of the corrective process after price targets have been substantially met." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Counting shortcut: "A count of 9, 13 or 17 with few overlaps, for instance, is likely motive, while a count of 7, 11 or 15 with numerous overlaps is likely corrective." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- "Orthodox" tops and bottoms: the end of a pattern can differ from the price extreme (truncated fifth; start of wave A of an expanded flat lies below the B-wave high; a double three's orthodox low is the end of Y even if W was lower). Measurements should use orthodox ends. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Which actionary waves are corrective in structure ("actionary corrective"): waves 1, 3, 5 of an ending diagonal; wave A of a flat; waves A, C, E of a triangle; W, Y (and Z) of doubles and triples. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Completeness claim: "Under the Wave Principle, no other formations than those listed here will occur." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

### Inferences
- Mechanical classification of a three-swing correction of an UP move (A down from P0 to PA, B up to PB, C down to PC), using r = (PB - PA) / (P0 - PA), the fraction of A retraced by B:
  - r < 0.90 and PB < P0: zigzag candidate (requires A to be a five). Typical r 0.38 to 0.79; C normally ends below PA.
  - r >= 0.90: flat candidate (requires A to be a three). r about 0.90 to 1.05 with PC slightly below PA: regular flat. r > about 1.05 (PB > P0) and PC below PA: expanded flat. PB > P0 and PC above PA: running flat (rare; treat as last resort).
  - Five overlapping threes with PC not beyond PA, PD not beyond PB, PE not beyond PC: contracting triangle; PB beyond P0 makes it a running triangle; B and D ends level makes it a barrier triangle; each leg exceeding the previous same-direction leg makes it expanding.
- The zigzag/flat split strictly depends on whether wave A is a five or a three, which a single-degree swing list cannot show; the 90% B-wave retracement test is the practical proxy.
- A three-wave decline that is followed by a new high may be W of a larger combination rather than a finished correction; a correction can only be judged complete in hindsight or by a five-wave move in the trend direction.

### Gaps
- Verbatim text of the later-edition appendix for corrective patterns was not obtained (paraphrase only), so the percentage figures (90%, 100-138%, 100-165%, 105%, 38-79%, 100-150%, 60%) should be checked against a printed edition before being hard-coded.
- I found conflicting secondary statements on whether wave B of a flat may be a triangle; the primary text read here does not settle it.

---

## 4. What are the guidelines (alternation, equality, channeling, depth of corrections, throw-over, extension frequency)?

### Takeaway
Guidelines are tendencies used to rank the valid counts, never to invalidate one: wave 2 and wave 4 alternate in form (sharp vs. sideways); the two non-extended motive waves tend to be equal; impulses fit a parallel channel that projects the ends of waves 4 and 5; corrections tend to end within the span of the previous fourth wave of one lesser degree; heavy volume at the channel line warns of a throw-over; wave 3 usually extends in stocks and wave 5 in commodity bull markets.

### Cited Findings
**Alternation**
- "If wave two of an impulse is a sharp correction, expect wave four to be a sideways correction, and vice versa." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Checkable definitions: "Sharp corrections never include a new price extreme, i.e., one that lies beyond the orthodox end of the preceding impulse wave. They are almost always zigzags (single, double or triple); occasionally they are double threes that begin with a zigzag. Sideways corrections include flats, triangles, and double and triple corrections. They usually include a new price extreme." Summary: "one of the two corrective processes will contain a move back to or beyond the end of the preceding impulse, and the other will not." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Status: Bolton, quoted by the authors: "The writer is not convinced that alternation is inevitable... but there are frequent enough cases to suggest that one should look for it rather than the contrary." Elliott himself "went further in stating that, in fact, alternation was virtually a law of markets." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Exceptions and extensions of the idea: "Diagonal triangles do not display alternation between subwaves 2 and 4. Typically they are both zigzags." Alternation also applies within corrections (flat wave A, then zigzag wave B, and vice versa; simple then complex) and to extensions ("Typically the first is short, the third is extended, and the fifth is short again"). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Wave equality**
- "two of the motive waves in a five-wave sequence will tend toward equality in time and magnitude. This is generally true of the two non-extended waves when one wave is an extension, and it is especially true if the third wave is the extension. If perfect equality is lacking, a .618 multiple is the next likely relationship." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Measurement basis: above Intermediate degree, state equality in percentage terms; at Intermediate degree or less, arithmetic terms usually suffice. Example: year-end 1976 rally, wave 1 = 35.24 points in 47 market hours, wave 5 = 34.40 points in 47 market hours. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Channeling**
- Step 1 (projects wave 4): "When wave three ends, connect the points labeled '1' and '3,' then draw a parallel line touching the point labeled '2'... This construction provides an estimated boundary for wave four." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Step 2 (projects wave 5): "If the fourth wave ends at a point not touching the parallel, you must reconstruct the channel... First connect the ends of waves two and four. If waves one and three are normal, the upper parallel most accurately forecasts the end of wave five when drawn touching the peak of wave three... If wave three is abnormally strong, almost vertical, then a parallel drawn from its top may be too high... a parallel to the baseline that touches the top of wave one is then more useful." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Scale: use semilog for long-term (large-degree) charts and arithmetic for hourly/short-term; "If the price development at any point does not fall neatly within two parallel lines on the scale... you are using, switch to the other scale." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Throw-over**
- "if a fifth wave approaches its upper trendline on declining volume, it is an indication that the end of the wave will meet or fall short of it. If volume is heavy as the fifth wave approaches its upper trendline, it indicates a possible penetration of the upper line, which Elliott called 'throw-over.'" Throw-overs "are confirmed by an immediate reversal back below the line" and are sometimes preceded by a "throw-under" by wave 4 or wave 2 of 5. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Depth of corrective waves**
- "corrections, especially when they themselves are fourth waves, tend to register their maximum retracement within the span of travel of the previous fourth wave of one lesser degree, most commonly near the level of its terminus." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Modification: "if the first wave in a sequence extends, the correction following the fifth wave will have as a typical limit the bottom of the second wave of lesser degree." Flats and triangles after extensions may "barely fail to reach into the fourth wave area"; zigzags that are second waves can cut down into the area of the second wave of lesser degree. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- After a fifth-wave extension: "when the fifth wave of an advance is an extension, the ensuing correction will be sharp and find support at the level of the low of wave two of the extension." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Extension frequency: stocks vs. commodities**
- Stocks: "In the stock market, the most commonly extended wave is wave 3." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Commodities: "commodities most commonly develop extensions in fifth waves within Primary or Cycle degree bull markets"; "Commodity bull market extensions, moreover, often appear following a triangle in the fourth wave position"; "triangles in commodity bull markets of a large degree often precede extended blowoffs"; and "in commodities, primary bull and bear markets at times overlap each other." The book attributes the difference to commodity fifth waves being driven by fear (inflation, drought, war) rather than hope. — [Commodities](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/6.-stocks-and-commodities/6.2-commodities)
- Wave 1 is the least commonly extended wave (Rules-summary, paraphrased). — [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)

**Volume guidelines the count depends on (detail left to the volume researcher)**
- "In normal fifth waves below Primary degree, volume tends to be less than in third waves. If volume in an advancing fifth wave of less than Primary degree is equal to or greater than that in the third wave, an extension of the fifth is in force." "Late in a corrective phase, a decline in volume often indicates a decline in selling pressure." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**The "right look"**
- "The overall appearance of a wave must conform to the appropriate illustration... A long wave three with the end of wave four terminating well above the top of wave one must be classified as a five-wave sequence." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Fibonacci-dependent guidelines (pointer only)**
- Commonly quoted: wave 2 typically retraces no more than 61.8% of wave 1; wave 3 often about 1.618 x wave 1; wave 4 typically retraces less than 38.2% of wave 3. These are guidelines, not rules. — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)

### Inferences
- Channel in code: base line through (t2, P2) and (t4, P4); upper line parallel through (t3, P3), or through (t1, P1) if wave 3 was near-vertical; the wave 5 target is where price meets the upper line. Before wave 4 exists: line through P1 and P3, parallel through P2 gives the wave 4 target.
- Alternation in code: flag wave 2 as "sharp" if it made no price extreme beyond the end of wave 1 during its course and "sideways" if it did (or if it is a flat/triangle/combination); score the count higher if waves 2 and 4 differ. A simple proxy is depth and duration: wave 2 deep and short, wave 4 shallow and long.
- The "previous fourth wave" guideline needs two degrees of labelling (the subwaves of the wave being corrected), so a detector must keep nested pivots.

### Gaps
- No primary-source statistics on how often each guideline holds (e.g. percentage of impulses showing alternation). The "about 60% of contracting triangles are not running" figure is the only frequency number found, and it comes from the paraphrased summary.

---

## 5. What is the typical "personality" of each wave?

### Takeaway
Each wave has a recognisable mood, breadth and volume signature: wave 1 doubted, wave 2 fearful on low volume, wave 3 strong, broad and highest-volume, wave 4 sideways and frustrating, wave 5 optimistic but with narrower breadth and lower volume, A dismissed as a pullback, B a narrow "phony" rally, C broad and devastating. Frost & Prechter present this as a guideline for choosing between counts that are all valid under the rules.

### Cited Findings
All quotations below are from the "Wave Personality" section — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf); same text at [EWI-personality](https://www.elliottwave.com/?p=8491).

| Wave | Sentiment / news | Breadth and momentum | Volume |
|---|---|---|---|
| 1 | "about half of first waves are part of the 'basing' process and thus tend to be heavily corrected by wave two." "Plenty of short selling is in evidence as the majority has finally become convinced that the overall trend is down." The other half rise from large bases or extreme compression and "are dynamic and only moderately retraced." | "technically more constructive" than prior bear rallies | "often displaying a subtle increase in volume and breadth" |
| 2 | "investors are thoroughly convinced that the bear market is back to stay." "often retrace so much of wave one that most of the advancement up to that time is eroded away" | "downside non-confirmations and Dow Theory 'buy spots'" | "low volume and volatility indicate a drying up of selling pressure" |
| 3 | "Third waves are wonders to behold. They are strong and broad, and the trend at this point is unmistakable. Increasingly favorable fundamentals enter the picture as confidence returns." | "breakouts, 'continuation' gaps, volume expansions, exceptional breadth... runaway price movement." "Virtually all stocks participate in third waves." Third of a third = "the most volatile point of strength in any wave sequence." | "usually generate the greatest volume and price movement and are most often the extended wave" |
| 4 | "predictable in both depth... and form, because by alternation they should differ from the previous second wave." "More often than not they trend sideways, building the base for the final fifth wave move." | "Lagging stocks build their tops and begin declining during this wave"; "sets the stage for non-confirmations and subtle signs of weakness during the fifth wave" | (not specified in this section; triangles elsewhere are "usually associated with decreasing volume and volatility") |
| 5 | "optimism runs extremely high, despite a narrowing of breadth." Example: two weeks after the year-end 1976 fifth wave, advisory services showed the lowest percentage of bears on record (4.5%) even though that wave failed to make a new high. | "always less dynamic than third waves in terms of breadth. They usually display a slower maximum speed of price change as well"; "the stock market has no history of reaching maximum acceleration at a peak." | "look for lesser volume as a rule in a fifth wave as opposed to the third" (below Primary degree, unless the fifth extends) |
| A | "the investment world is generally convinced that this reaction is just a pullback pursuant to the next leg of advance. The public surges to the buy side despite the first really technically damaging cracks in individual stock patterns." | "A five-wave A indicates a zigzag for wave B, while a three-wave A indicates a flat or triangle." | (not specified) |
| B | "'B' waves are phonies. They are sucker plays, bull traps, speculators' paradise..." "If the analyst can easily say to himself, 'There is something wrong with this market,' chances are it's a 'B' wave." | "often involve a focus on a narrow list of stocks, are often 'unconfirmed' by other averages, are rarely technically strong, and are virtually always doomed to complete retracement by wave C." | "'B' waves of Intermediate degree and lower usually show a diminution of volume, while 'B' waves of Primary degree and greater can display volume heavier than that which accompanied the preceding bull market" |
| C | "usually devastating in their destruction... there is virtually no place to hide except cash. The illusions held throughout waves A and B tend to evaporate and fear takes over." | "They are third waves and have most of the properties of third waves." "'C' waves are persistent and broad." Advancing C waves in bear-market rallies "can be mistaken for the start of a new upswing, especially since they unfold in five waves." | (third-wave-like; not separately specified) |
| D (triangles) | "as phony as 'B' waves" | narrow participation | "'D' waves in all but expanding triangles are often accompanied by increased volume" |
| E (triangles) | "appear to most market observers to be the dramatic kickoff of a new downtrend... They almost always are accompanied by strongly supportive news"; psychology "as emotional as that of fifth waves" | "tendency of 'E' waves to stage a false breakdown through the triangle boundary line" | (not specified) |

- Purpose: "As waves are in the process of unfolding, there are times when several different wave counts are perfectly admissible under all known Elliott rules. It is at these junctures that a knowledge of wave personality can be invaluable." "The personality of each wave type is usually manifest whether the wave is of Grand Supercycle degree or Subminuette." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- "Besides the personality of 'B' waves, that of third waves produces the most valuable clues to the wave count as it unfolds." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Popular summary: wave 5 often shows momentum-indicator divergence; wave C is typically at least as large as wave A. — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)

### Inferences
- Machine-usable proxies: wave 3 should carry the highest volume and the highest momentum reading (e.g. oscillator peak) of the five; wave 5 should make a price extreme on lower volume and lower momentum (divergence) than wave 3; wave 2 lows should show lower volume than wave 1's start. A candidate "wave 3" with the weakest volume/momentum of the three advances is suspect even if it passes the price rules. "Breadth" applies to indexes; for a single stock or coin, volume and momentum are the only available proxies.
- The book's personality descriptions are written for the US stock market; the fear-driven fifth-wave behaviour in commodities means the "wave 5 is weaker than wave 3" proxy is less reliable there.

### Gaps
- The book gives no typical-volume statement for waves 4, A and C in this section. No quantitative thresholds exist in the primary source; all personality traits are qualitative.

---

## 6. What are the wave degrees and labelling notation?

### Takeaway
Elliott named nine degrees, Grand Supercycle down to Subminuette; degree is relative (defined by form and position, not by fixed price or time lengths). Notation alternates Roman numerals, Arabic numerals and letter case, with circles and parentheses marking the levels.

### Cited Findings
- Verbatim list, largest to smallest: Grand Supercycle, Supercycle, Cycle, Primary, Intermediate, Minor, Minute, Minuette, Subminuette. "Elliott discerned nine degrees of waves, from the smallest wiggle on an hourly chart to the largest wave he could assume existed." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Notation as used in the book's own example sentence: "Minute wave v of Minor wave 1 of Intermediate wave (3) of Primary wave [5] of Cycle wave I of Supercycle wave (V) of the current Grand Supercycle"; Primary-degree labels are "normally denoted by circles" (shown as square brackets in plain text). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Degree is relative: "wave degree is not based upon specific price or time lengths. Waves are dependent upon form, which is a function of both price and time. The degree of a form is determined by its size and position relative to component, adjacent and encompassing waves." "the precise degree is usually irrelevant to successful forecasting since it is relative degree that matters most." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Rough durations given by Wikipedia (indicative only): Grand Supercycle multi-century; Supercycle multi-decade (about 40-70 years); Cycle one to several years (or decades under an extension); Primary a few months to two years; Intermediate weeks to months; Minor weeks; Minute days; Minuette hours; Subminuette minutes. — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Book example of Cycle-degree labelling of US stocks: 1932-1937 wave I, 1937-1942 wave II, 1942-1966 wave III, 1966-1974 wave IV, 1974-? wave V. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Simple three-level convention on StockCharts: I, II... for the larger degree; 1-5 and A-B-C for the next; i-v and a-b-c for the next. — [StockCharts](https://chartschool.stockcharts.com/table-of-contents/market-analysis/elliott-wave-analysis-articles/introduction-to-elliott-wave-theory)
- Combination labels W, X, Y, Z and triangle labels a-b-c-d-e as described in section 3. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

### Inferences
- The standard full table (consistent with the book's example sentence above, but the table image itself was not retrievable, so treat the rows not covered by that sentence as from my background knowledge, unverified in this session):

| Degree | Motive (with trend) | Corrective |
|---|---|---|
| Grand Supercycle | circled I, II, III, IV, V | circled a, b, c |
| Supercycle | (I) (II) (III) (IV) (V) | (a) (b) (c) |
| Cycle | I II III IV V | a b c |
| Primary | circled 1 2 3 4 5 | circled A B C |
| Intermediate | (1) (2) (3) (4) (5) | (A) (B) (C) |
| Minor | 1 2 3 4 5 | A B C |
| Minute | circled i ii iii iv v | circled a b c |
| Minuette | (i) (ii) (iii) (iv) (v) | (a) (b) (c) |
| Subminuette | i ii iii iv v | a b c |

- For software, degree is best stored as an integer nesting level; names are only display labels, since the book says degree has no fixed time length.

### Gaps
- The book's notation table is an image and was not captured; the full table above should be checked against a printed edition (especially which degrees use circles and the case of corrective letters).
- Later EWI material adds degrees below Subminuette (Micro, Submicro etc.) and above Grand Supercycle; I did not verify those names in a source.

---

## 7. What are the most common labelling mistakes and the standard checks for an invalid count?

### Takeaway
A count is wrong the moment price breaks a rule (the "invalidation level"); among counts that survive, the preferred one satisfies the most guidelines and an alternate count is always kept. The classic errors are forcing counts that break a rule, calling a three a five (or a five a three), mislabelling a series of 1-2s, labelling running flats too readily, and starting the count from a price extreme that is not the orthodox end.

### Cited Findings
- Method is elimination: "By knowing what Elliott rules will not allow, one can deduce that whatever remains must be the most likely course for the market." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Ranking valid counts: "At any time, two or more valid wave interpretations are usually acceptable by the rules of the Wave Principle... Among the valid alternatives, the analyst will generally regard as preferred the interpretation that satisfies the largest number of guidelines." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Built-in invalidation: "a pattern identified as having been completed is either over or it isn't... If the market moves beyond what the apparently completed pattern allows, the conclusion is wrong, and any funds at risk can be reclaimed immediately." "In the event that the market violates the expected scenario, the alternate count immediately becomes the investor's new preferred count." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: accepting a rule-breaking middle wave. Overlapping wave 4 or a shortest wave 3 must be relabelled, almost always as a developing extended third (1-2, i-ii). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: forcing a five into a three (or vice versa). "Although any five-wave sequence can be forced into a three-wave count by labeling the first three subdivisions as one wave 'A'..., it is incorrect to do so. The Elliott system would break down if such contortions were allowed." And: "we have found it extremely dangerous to allow our emotional involvement with the market to let us accept wave counts that reflect disproportionate wave relationships or misshapen patterns." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: treating a five-wave counter-trend move as a completed correction. "an initial five-wave movement against the larger trend is never the end of a correction, only part of it." Conversely, "A clear-cut three-wave rally following the minor low rather than the necessary five gives the signal, since a three-wave rally is the sign of an upward correction." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: confusing a leading diagonal with a series of first and second waves (check: speed slows in the fifth subwave of a diagonal; speed and breadth increase in nested 1-2s). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: labelling running flats prematurely: "you'll find yourself wrong nine times out of ten." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: counting from the wrong start. "Assuming falsely that a particular price extreme is the correct starting point for wave labeling can throw analysis off for some time" (orthodox tops/bottoms). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: reading corrections too early. "it can be difficult at times to fit corrective waves into recognizable patterns until they are completed and behind us." When no count is clearly preferred, wait: "sweep it under the rug until the air clears" (Bolton). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Mistake: subjectivity. "If the analyst does not believe what he sees, he is likely to read into his analysis what he thinks should be there for some other reason. At this point, his count becomes subjective." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Data-quality caveat: bar charts "can be misleading"; the authors use hourly close/actual print data; rules presume an accurate, free-market price record. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- External criticism that maps onto these mistakes: critics (Aronson, Mandelbrot) argue that loose guidelines and nested degrees let practitioners fit any price history and revise counts after the fact. — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)

### Inferences
- Invalidation checklist ("when is a count wrong") for an assumed UP impulse; any single failure kills the count:
  1. Price trades at or below the start of wave 1 while wave 2 is assumed in progress.
  2. Wave 3 fails to exceed the end of wave 1.
  3. Wave 3 ends up the shortest of 1, 3, 5 in percentage terms (in real time: if wave 3 < wave 1, wave 5 exceeding wave 3's length kills the count).
  4. Wave 4 trades into wave 1's price range (cash data), unless the whole structure is a wedge-shaped diagonal in wave 1/A or 5/C position.
  5. Wave 3 does not subdivide as an impulse; wave 1 or 5 does not subdivide as a five (or as a diagonal in the allowed positions).
  6. An assumed completed correction is a five, or an assumed zigzag has B beyond the start of A, or an assumed flat has B retracing less than 90% of A, or an assumed contracting triangle has C beyond A, D beyond B or E beyond C.
  7. A triangle is placed anywhere other than wave 4, wave B, final X, or last component of a combination (wave 2 only as a rare exception: treat as very low probability).
  8. An ending diagonal is placed anywhere other than wave 5 or C; a leading diagonal anywhere other than wave 1 or A.
  9. A combination contains two zigzags (other than a double/triple zigzag) or two triangles, or a triangle that is not the last component.
- Soft warnings (lower the score, do not invalidate): no alternation between waves 2 and 4; wave 4 much deeper than the previous lesser-degree fourth wave; a count needing a truncation or a running flat; all three motive waves appearing extended; wave 3 with the lowest volume/momentum; subwaves of the "same degree" wildly different in size or duration (the "right look").
- Because the practical stop-loss levels in Elliott trading are exactly rules 1, 3 and 4 above, a cheat sheet can present them as "invalidation levels": the wave 1 start (during wave 2), the wave 1 end (during wave 4), and the maximum wave 5 length when wave 3 < wave 1.

### Gaps
- Frost & Prechter do not publish a ranked list of "most common mistakes"; the list above is assembled from warnings scattered through their text. I found no primary-source data on error frequency.

---

## 8. Who are the main sources and where do they differ?

### Takeaway
The canon is Elliott's own writings (1938, 1939, 1946), codified and modernised by Frost & Prechter (1978), who separated rules from guidelines and added the leading diagonal, W-X-Y-Z notation, truncation terminology and wave personality. Neely's NEoWave (1990) hardens many guidelines into rules and adds new patterns; evidence gathered here on Neely, Williams and Balan is thin and mostly secondary.

### Cited Findings
**R.N. Elliott (1871-1948)**
- American accountant; developed the model in the 1930s. *The Wave Principle* was published in 1938; a series of articles in *Financial World* followed in 1939; his most comprehensive work, *Nature's Laws: The Secret of the Universe*, in 1946. Charles Collins helped introduce the theory to Wall Street; Hamilton Bolton promoted it in the 1950s-60s and introduced it to A.J. Frost. — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- "Elliott isolated thirteen patterns of movement, or 'waves,' that recur in market price data and are repetitive in form, but are not necessarily repetitive in time or amplitude." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Elliott tied the principle to the Fibonacci sequence in *Nature's Law* ("he referred specifically to the Fibonacci sequence as the mathematical basis for the Wave Principle"). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)

**Frost & Prechter, *Elliott Wave Principle: Key to Market Behavior* (first published 1978; Wikipedia cites the 10th edition, 2005)**
- Where they changed or added to Elliott, per their own text:
  - "Failure" renamed "truncation". — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - "Irregular" flat renamed "expanded" flat, because it is "far more common than 'regular' flats". — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - Leading diagonal: "not originally discovered by R.N. Elliott". — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - W-X-Y-Z notation replaces Elliott's A-B-C-X-A-B-C, which "improperly indicated the degree". — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - Combinations: "Elliott indicated that the entire formations could slant against the larger trend, although we have never found this to be the case." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - Alternation: Elliott called it "virtually a law"; Frost & Prechter and Bolton treat it as a guideline. — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - Wave personality: "a substantial expansion of the Wave Principle". — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
  - Fourth-wave support: Prechter's 1976 letter notes "Elliott suggests that fourth wave declines usually hold above the previous fourth wave decline of lesser degree... I have found, however, that this rule is not steadfast." — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf)
- Differences between editions of Frost & Prechter themselves: early text rejects the expanding diagonal and lists ascending/descending triangles and a 5-3-5-3-5 leading diagonal; the later rule summary includes an expanding diagonal, the "barrier" triangle, and leading diagonals whose actionary waves are usually zigzags (Rules-summary, paraphrased). — [EWP-course](https://c.mql5.com/3/130/Elliot_Waves.pdf); [Rules-summary](https://silverpipss-organization.gitbook.io/learn/elliott-wave-principle/all-lessons/2.-motive-waves/summary-rules-and-guidlines-for-wave)

**Glenn Neely, *Mastering Elliott Wave* (1990), "NEoWave"**
- Neely argues the orthodox principle is outdated: "Markets have evolved, but Elliott has not." — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)
- Per a vendor glossary (secondary): NEoWave keeps the wave premise but adds "quantified requirements for how waves relate in price and time"; it "hardens" many orthodox guidelines (such as alternation and channeling) into requirements whose violation kills the count; it adds post-pattern confirmation logic (a completed pattern implies how far and how fast the next move must go, otherwise the count is abandoned); it plots specific data points rather than standard bars; and it adds patterns absent from the orthodox catalogue, including the "neutral triangle" and the seven-legged "diametric" correction. Acceptance outside the NEoWave community is limited and independent evidence that it outperforms orthodox counting is thin. — [LuxAlgo-NEoWave](https://www.luxalgo.com/library/concept/neowave-logic/)

**Bill Williams (1932-2019), *Trading Chaos* (1995)**
- American trader and author on trading psychology, technical analysis and chaos theory. — [Wikipedia: Bill Williams (trader)](https://en.wikipedia.org/wiki/Bill_Williams_(trader))

**Critics**
- Mandelbrot called wave prediction "a very uncertain business"; David Aronson called the principle as practised "not a legitimate theory, but a story". — [Wikipedia](https://en.wikipedia.org/wiki/Elliott_wave_principle)

### Inferences
- For a cheat sheet and for code, Frost & Prechter is the right single reference: it is the only source here with an explicit rule/guideline split, and most vendor software descends from it.
- If a stricter, more mechanical rule set is wanted, NEoWave is the natural candidate, but its specific numeric rules were not verified in this session and should not be quoted from these notes.

### Gaps
- NEoWave specifics (monowaves, rule of similarity and balance, time-equality rules, the 2-4 trendline-break confirmation, terminal impulse, exact percentages) were NOT found in a reliable source in this session; sources conflicted on whether NEoWave imposes strict time rules (LiteFinance says no rigid time constraints; LuxAlgo says time is among the hardened rules). Neely's own book or neowave.com needs to be consulted.
- Bill Williams: I found no reliable source in this session for his Elliott-specific method. From background knowledge only (unverified): he used a 5/34 moving-average oscillator (later the "Awesome Oscillator") to identify the wave 3 peak and wave 5 divergence, and the Market Facilitation Index for volume.
- Robert Balan, *Elliott Wave Principle Applied to the Foreign Exchange Markets* (1989): no description of its content was found. From background knowledge only (unverified): it adapts the rules to 24-hour currency markets.
- Elliott's original 1938 and 1946 texts were not read directly; statements about them are as reported by Frost & Prechter and Wikipedia.
- The exact first-publication details of Frost & Prechter (1978, New Classics Library) are from the task brief and general knowledge; Wikipedia's page cites only the 2005 10th edition.
