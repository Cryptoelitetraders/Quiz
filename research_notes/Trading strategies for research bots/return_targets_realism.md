# Is 10% a month (GBP 1,000/month on GBP 10,000) a realistic trading target? Evidence and maths

Research date: 16 December 2026. Target being tested: 10%/month = 120%/yr simple = **213.8%/yr compounded** (1.10^12 = 3.138x). Own calculations are marked "(computed)". They assume lognormal returns, no fat tails, no costs and a Sharpe ratio known in advance, so real-world results would be worse, not better.

## 1. Long-run benchmark returns and current risk-free rates

### Takeaway
Over 126 years, US stocks returned about 9.8%/yr nominal (6.6% real). Developed markets returned 8.5%/yr in USD, and cash now pays about 4%. The 10%-a-month target is roughly 20x the long-run equity return and about 50x the cash rate.

### Cited Findings
- **US asset classes, 1900-2025 (Dimson, Marsh, Staunton; UBS Global Investment Returns Yearbook 2026):**
  - Equities 9.8%/yr nominal and 6.6%/yr real.
  - Bonds 4.6% nominal and 1.6% real.
  - Bills 3.4% nominal and 0.5% real.
  - Inflation 2.9%/yr.
  - USD 1 in US equities grew to USD 124,854 nominal (USD 3,296 real) by end-2025.
  - [UBS GIRY 2026 public summary (PDF)](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
- **Developed vs emerging, 1900-2025:** the developed-market equity index returned 8.5% p.a. and emerging markets 6.9% p.a. (USD). From 1960 to 2025, EM returned 10.9% vs 9.6% for DM. — [UBS GIRY 2026 summary](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
- **Equities outperformed everywhere:** equities beat bonds, bills and inflation in all 21 Yearbook countries with continuous histories since 1900. — [UBS GIRY 2026 summary](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf); [WealthBriefing coverage](https://www.wealthbriefing.com/html/article.php/equities-have-beaten-bonds-since-1900--ubs-yearbook-)
- **Risk of the benchmark:**
  - The average standard deviation of local real equity returns across 20 countries was about 23.4%/yr (1900-2025).
  - "Since 1900, equities and bonds have on several occasions lost more than 70% in real terms", although a 60:40 blend "has never declined more than 50%".
  - US equity market concentration at end-2025 was the highest for at least 100 years.
  - [UBS GIRY 2026 summary](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
- **Factor premiums (for strategy design):**
  - The momentum factor premium was 7.7% p.a. in the US over 1900-2025, the strongest and most persistent factor.
  - However, "22% of the country-decades saw negative premiums, even over entire decades."
  - US low-volatility premium 5.8%, value 2.6%, size 1.9% p.a. (all years).
  - [UBS GIRY 2026 summary](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
- **S&P 500 vs Berkshire, 1965-2025:** the S&P 500 with dividends compounded at 10.5%/yr (46,061% cumulative). — [Motley Fool, Jan 2026](https://www.fool.com/investing/2026/01/09/warren-buffett-stock-99-outperformed-sp-500-1965/?.tsrc=rss); [iTiger summary of 2025 letter](https://www.itiger.com/news/1192750522)
- **US risk-free rate:** on 9 Dec 2026 the FOMC unanimously raised the fed funds target range by 25bp to **4.00-4.25%**. This was the second hike of 2026, after a September move. — [Federal Reserve press release, 9 Dec 2026](https://federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm); [Central Banking](https://www.centralbanking.com/node/7978186)
- **UK risk-free rate:**
  - The BoE cut Bank Rate to 3.75% in Dec 2025 and held it at 3.75% in Feb 2026, signalling further cuts.
  - It then reversed and raised Bank Rate to **4.00%** at the Nov 2026 meeting (8-1 vote; one member wanted 4.25%).
  - The next decision is due 17 Dec 2026.
  - [BoE Feb 2026](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/february-2026); [BoE Nov 2026](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/november-2026?latest=1); [Morningstar on Dec 2025 cut](https://global.morningstar.com/en-gb/economy/bank-england-cuts-uk-interest-rates-375)

### Inferences
- A risk-free UK cash position of GBP 10,000 at about 4% earns about GBP 400/yr (about GBP 33/month) (computed). This is the hurdle any paper strategy must beat before it adds value.
- A long-run equity-like 8-10% nominal return on GBP 10,000 is about GBP 800-1,000 per **year** (GBP 67-83/month) (computed). The GBP 1,000/month target is about 12-15x that.
- Compounding exposes the target:
  - 10%/month turns GBP 10,000 into about GBP 31k after 1 year, GBP 309k after 3 years, GBP 3.0m after 5 years and GBP 927m after 10 years (computed).
  - For comparison, Buffett's 19.7%/yr for 61 years is a 58,000x multiple, which 10%/month would match in about 9.6 years.

### Gaps
- The DMS world-index (rather than US/DM) annualised figures for 1900-2025 could not be extracted from the public summary.
- No sourced Sharpe ratio for the long-run equity index was found. Using the cited figures (equity minus bills, divided by about 20% volatility) gives roughly 0.3-0.4 (computed, approximate).
- The BoE 17 Dec 2026 decision was not yet published at the time of research.

## 2. The best long track records: Medallion, Berkshire, Druckenmiller, Soros

### Takeaway
The best audited records in history are Medallion (about 39% net, about 66% gross arithmetic average, closed and capped at about $10bn), Druckenmiller (about 30%/yr), Soros (about 20%/yr) and Buffett (19.7%/yr). **None averaged 120%/yr, let alone 214%.** Medallion, the best of all, made roughly a third of the target net of fees and needed leverage and a capacity cap.

### Cited Findings
- **Renaissance Medallion, 1988-2018:**
  - USD 100 grew to USD 398.7m gross, a **63.3% compound gross annual return**.
  - The average annual return was **66.1% gross and 39.2% net**.
  - Fees were 5% management and 44% performance.
  - Cornell (2019/2020) calls it "the ultimate counterexample" to market efficiency and found no convincing risk-based explanation.
  - [Cornell, "Medallion Fund: The Ultimate Counterexample?" (SSRN 3504766, via Scribd)](https://www.scribd.com/document/470291821/SSRN-id3504766-pdf); [Institutional Investor](https://www.institutionalinvestor.com/article/b1k2fymby99nj0/Famed-Medallion-Fund-Stretches-Explanation-to-the-Limit-Professor-Claims)
- **The 39% is an arithmetic average and should not be compounded naively:** compounding 39% over 31 years would give about USD 25m, not the reported figures. — [Quantt, Medallion fund history](https://www.quantt.co.uk/resources/medallion-fund-history); [arXiv 2405.10917](https://arxiv.org/pdf/2405.10917v2)
- **Capacity:** Medallion has been closed to outside capital since 1993. Simons judged that the fund could not effectively manage more than about $10bn and returned outside investors' money (per Zuckerman's *The Man Who Solved the Market*, 2019). — [WealthManagement review of Zuckerman](https://www.wealthmanagement.com/alternative-investments/jim-simons-built-the-best-hedge-fund-ever); [Quantt](https://www.quantt.co.uk/resources/medallion-fund-history)
- **Leverage:** Zuckerman: "An overlooked key is ample and cheap leverage." — [Advisor Perspectives, Dec 2019](https://www.advisorperspectives.com/articles/2019/12/09/was-renaissances-success-luck-or-skill-and-was-it-behind-trumps-victory)
  - No source found gives Medallion's exact leverage ratio (see Gaps).
- **Best year:** in 2008 Medallion gained about 80% after its 5%/44% fees (Institutional Investor); a paper's table lists 82.38% net. — [Institutional Investor, "Medallion glitters"](https://www.institutionalinvestor.com/index%2ephp/article/2btfzeeqv0cygj4fzbrpc/premium/medallion-glitters); [Of Dollars and Data](https://ofdollarsanddata.com/the-greatest-money-making-machine-of-all-time/)
- **Even Medallion holders did not earn 63%:** the fund sometimes refused new money, including reinvested gains, so the compounded gross number is not an achievable investor return. — [Quantt](https://www.quantt.co.uk/resources/medallion-fund-history)
- **Berkshire Hathaway, 1965-2025:**
  - **19.7%/yr** compounded growth in per-share market value vs 10.5% for the S&P 500 (6,099,294% vs 46,061% cumulative).
  - The 1965-2024 figure was 19.9% vs 10.4%, so the long-run CAGR is slowly falling as the company grows.
  - [Motley Fool](https://www.fool.com/investing/2026/01/09/warren-buffett-stock-99-outperformed-sp-500-1965/?.tsrc=rss); [iTiger](https://www.itiger.com/news/1192750522); [Dave Manuel, year-by-year table](https://www.davemanuel.com/2026/12/05/warren-buffett-berkshire-vs-sp-500-every-year-since-1965/)
- **Stanley Druckenmiller (Duquesne):**
  - About 30%/yr average with no losing calendar year, from 1981 (or 1986, depending on source) until he closed the fund in 2010.
  - There were intra-year drawdowns, including about -5% when he announced retirement in 2010.
  - Returns were about 11% in 2008 and 10% in 2009.
  - [Bloomberg Billionaires profile](https://www.bloomberg.com/billionaires/profiles/stanley-f-druckenmiller); [Benzinga](https://benzinga.com/news/24/05/38686502/hedge-fund-legend-druckenmiller-shares-his-top-secrets-for-30-returns); [Wikipedia](https://www.wikipedia.org/wiki/Stanley%20Druckenmiller)
- **Soros Quantum Fund:**
  - About **20%/yr average over four decades**.
  - Sharp off years included about +3.5% the year after the 1992 sterling trade, -1.5% in 1996 and -1.72% in 2002.
  - Under Druckenmiller, Quantum averaged about 40%/yr NAV gains in 1989-1993.
  - An older source cites more than 30%/yr for 1969-2004, which conflicts with the 20% four-decade figure because the window and methodology differ.
  - [Wikipedia, Soros Fund Management](https://en.wikipedia.org/wiki/Soros_Fund_Management); [SourceWatch](https://sourcewatch.org/index.php/Quantum_Fund); [FundingUniverse history](https://www.fundinguniverse.com/company-histories/soros-fund-management-llc-history)

### Inferences
- The ceiling for sustained, large-capital, audited performance appears to be about 20-40%/yr net, for the very best people in history.
  - Medallion's roughly 66% gross arithmetic average is the single exception.
  - It depended on PhD-level research teams, proprietary data, leverage, short holding periods and a hard capacity cap.
- A target of 214%/yr compounded is about 5x Medallion's net average and about 11x Buffett's CAGR.
- Even a single 80%+ year was Medallion's second-best ever.

### Gaps
- There is no public primary source for Medallion's leverage ratio or Sharpe ratio. Zuckerman's book reports leverage figures, but they were not verified here.
- No audited year-by-year Druckenmiller data was found; figures come from press profiles.
- The Soros figure varies by window (20% over four decades vs more than 30% over 1969-2004).

## 3. Hedge fund and CTA industry averages, 2010-2026

### Takeaway
Professional managers with large teams average high single digits to low teens in a good year. 2025's HFRI +12.6% was the best year since 2009, and CTAs made about 9% in 2025 after a weak 2024. Dispersion is huge: the top decile made +62.7% in 2025 while the bottom decile lost 12.8%.

### Cited Findings
- **HFRI Fund Weighted Composite 2025:**
  - **+12.6%** for the year, the strongest calendar year since 2009, with December +1.6% (the eighth straight monthly gain).
  - HFR's January 2026 industry report gives +12.5%.
  - Strategy returns: Equity Hedge +17.3%, Event-Driven +11.0%, Macro +7.2%, Relative Value +7.5%.
  - Top-decile FWC constituents gained +62.7% and the bottom decile lost -12.8%.
  - [HFR commentary](https://www.hfr.com/media/market-commentary/hfri-surges-to-strongest-annual-gain-since-2009-as-risks-opportunities-evolve/); [Hedgeweek](https://hedgeweek.com/news/hedge-funds-post-strongest-annual-gains-since-2009-says-hfr); [HFR, $5tn industry capital](https://www.hfr.com/media/market-commentary/global-hedge-fund-industry-capital-surges-past-historic-5-trillion-milestone/)
- **The 2010s:**
  - Hedge funds entered 2015 after six straight years of trailing US stocks. — [Swedroe/ETF.com](https://www.etf.com/node/94185.md)
  - In 2013 hedge funds made 9.4% vs 32.4% for the S&P 500; in 2016, 5.6% vs about 11%. — [AQR, "The Hedgie in Winter"](https://www.aqr.com/Insights/Perspectives/The-Hedgie-in-Winter)
  - Average hedge fund alpha fell from 3.8%/yr before the 2008 financial crisis to -0.2%/yr after it. — [Darden study (2019)](https://finance.darden.virginia.edu/wp-content/uploads/2019/08/Hedge-Fund-Alpha_09.29.2019.pdf)
- **CTAs and managed futures:**
  - In 2025 the SG CTA Index was +8.98% (Discretionary sub-index +11.44%, Quantitative +4.77%). — [The Full FX, "CTAs End 2025 on a Positive Note"](https://thefullfx.com/ctas-end-2025-on-a-positive-note/) (secondary source, not SG's own data)
  - The SG Trend Index fell 10.48% in H1 2025, wiping out its 2024 gain of 2.6%. — [Alternatives Watch, June 2025](https://www.alternativeswatch.com/2025/06/02/trend-following-hedge-funds-endure-more-pain-societe-generale-indices/)
  - Late-2025 manager results ranged "from double digit returns to double digit losses". — [Institutional Investor](https://www.institutionalinvestor.com/article/premium/cta-performance-splinters-late-surge-lifts-some-not-all)
  - All three SG benchmarks finished 2025 positive, but none delivered strong-trend-regime "breakout" performance. — [Top Traders Unplugged](https://www.toptradersunplugged.com/?p=20381)

### Inferences
- Industry-average hedge fund returns since 2010 appear to sit in the low-to-high single digits in most years. Double digits are reached only in exceptional years like 2025, and these are professional, staffed operations.
- The 2025 top decile's +62.7% shows that very high single-year returns occur among thousands of funds. The same dispersion means a randomly chosen fund is about as likely to be near the bottom as the top, and a high single year says little about the next.

### Gaps
- No official HFRI annualised return for 2010-2019 or 2010-2025 was found. HFRI 2024 and 2026 year-to-date figures were not retrieved.
- Official SG CTA and SG Trend full-year 2025 figures were not obtained from SG directly. BarclayHedge CTA index long-run figures were not retrieved.

## 4. Retail traders' outcomes

### Takeaway
Base rates are brutal:
- Under 1% of Taiwanese day traders reliably beat the market net of fees.
- 97% of Brazilian day traders who persisted 300+ days lost money, and only 1.1% earned more than the minimum wage.
- 74-89% of EU retail CFD accounts lose money.
- About 14% of prop-firm challenge accounts pass and about 7% ever get a payout.
- US retail options traders lost over USD 5bn including costs during 2019-2021.

### Cited Findings
- **Taiwan day traders (Barber, Lee, Liu & Odean, *Journal of Financial Markets* 2014, "The cross-section of speculator skill"):**
  - "Less than 1% of the day trader population is able to predictably and reliably earn positive abnormal returns net of fees."
  - The top 500 traders, ranked on past performance, went on to earn 61.3 bps/day before fees and 37.9 bps/day after fees.
  - Aggregate day-trader performance is negative.
  - [IDEAS/RePEc](https://ideas.repec.org/a/eee/finmar/v18y2014icp1-24.html); [Working paper PDF](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)
- **A related Barber et al. draft ("Learning Fast or Slow"):** 97% of day traders can expect to lose money; predictably profitable traders are under 3% of day traders and under 10% of day-trading volume. — [PUC-Rio seminar PDF](https://www.econ.puc-rio.br/uploads/adm/seminarios/Learning_fast_or_slow_180606.pdf)
- **Brazil day traders (Chague, De-Losso & Giovannetti, "Day Trading for a Living?", 2019/2020):**
  - The study covered all 19,646 people who began day trading mini-Ibovespa futures in 2013-2015.
  - Of those who persisted more than 300 days (about 1,551), **97% lost money**.
  - **Only 1.1% earned more than the Brazilian minimum wage** (about US$16/day), and only 0.5% earned more than a bank teller's starting salary. An earlier version says 0.4%, about US$54/day.
  - There was no evidence of learning.
  - [SSRN 3423101](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101); [IDEAS/RePEc](https://ideas.repec.org/p/fgv/eesptd/525.html); [Quantpedia summary](https://quantpedia.com/retail-day-trading-is-an-uphill-battle/)
- **EU CFDs (ESMA, March 2018):**
  - National regulators' analyses found **74-89% of retail accounts typically lose money**, with average losses per client of EUR 1,600 to EUR 29,000.
  - This led to leverage limits, negative-balance protection and mandatory firm-specific loss-percentage warnings.
  - [ESMA press release](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-CFDS-protect-retail-investors); [FCA statement](https://www.fca.org.uk/news/statements/fca-statement-esma-temporary-product-intervention-retail-cfd-binary-options)
- **Prop-firm challenges:**
  - In FPFX Tech's dataset of more than 300,000 accounts and 100,000 traders across 10 prop firms, **14% passed an evaluation and 7% received a payout**.
  - FTMO does not publish an official pass rate. Third-party estimates put FTMO's 2-step pass rate at about 9-12% (unverified).
  - Pass rates differ greatly depending on whether attempts or people are counted (for example 17% vs 52% at one firm).
  - [Trader's Second Brain](https://traderssecondbrain.com/guides/prop-firm-statistics); [Track360, 2026 stats](https://track360.io/blog/prop-trading-industry-statistics-2026); [The Prop Firm Guide](https://thepropfirmguide.com/prop-firm-statistics/); [TradeInformer on FTMO finances](https://tradeinformer.com/prop-weekly/what-ftmo-tells-us-about-prop-firm-finances)
- **US retail options (Bryzgalova, Pavlova & Sikorskaya, *Journal of Finance* 78(6), 2023):**
  - Retail traders favour cheap weekly options with an average bid-ask spread of 12.6%, and lose money on average.
  - Estimated losses were **USD 1.14bn** (10-day holding period) from Nov 2019 to June 2021, plus **USD 4.13bn in trading costs**.
  - In 2021, brokers received USD 2.4bn in payment for order flow on options vs USD 1.3bn on equities.
  - [LBS repository (JF PDF)](https://lbsresearch.london.edu/id/eprint/2827/1/The%20Journal%20of%20Finance%20-%202023%20-%20BRYZGALOVA%20-%20Retail%20Trading%20in%20Options%20and%20the%20Rise%20of%20the%20Big%20Three%20Wholesalers.pdf); [LBS summary](https://www.london.edu/faculty-and-research/academic-research/r/retail-trading-in-options-and-the-rise-of-the-big-three-wholesalers)

### Inferences
- The traders most likely to chase about 10%/month (day traders, CFD, options and prop-challenge traders) are exactly the groups with 75-99% failure rates.
- Prop-firm challenges commonly ask for roughly 8-10% profit targets over a challenge period with tight drawdown limits. These challenge rules were not sourced in this research and should be checked on the firms' sites. Fewer than 1 in 7 attempts pass, and about 1 in 14 accounts ever get paid, which suggests that 10% in a month, once, under risk limits, is already hard.

### Gaps
- Prop-firm statistics come from third-party aggregators, not audited firm disclosures. No FTMO-published 2023-2026 pass or payout numbers were found.
- The UK FCA's own 2016-2019 loss-rate figures (often quoted as about 76-82%) were not verified in this research.
- No post-2021 replication of the options-loss study was retrieved.

## 5. Trading competitions (US Investing Championship)

### Takeaway
Contest winners do post 150-2,000%+ years. These are survivors chosen after the fact from hundreds of entrants running extremely volatile, concentrated or leveraged books, and leaderboards hide deep drawdowns. They show what the right tail of luck plus skill looks like, not a repeatable base rate.

### Cited Findings
- **Mark Minervini** won the 1997 USIC with **155%**, and won again in 2021 (a field of 338 traders). — [Press release (Newswire)](https://www.newswire.ca/news-releases/stock-trader-wins-u-s-investing-championship-a-second-time-breaks-record-843989249.html)
- **Oliver Kell** made **941%** in 2020 (under-$1M division), described as the best ever in the contest at that time. — [Patch](https://patch.com/maine/portland-me/oliver-kell-10-wins-national-investment-contest-posting-nearly-tenfold-returns)
- **Goverdhan Gajjala** made **+805.1%** in 2023 (under-$1M division), the second-highest in contest history at the time. — [BusinessWire, 2023 final results](https://www.businesswire.com/news/home/20240126217806/en)
- **2025 results:** press releases report division winners ranging from +252.3% (a $1M+ stock division) to +2,115.1% (a $20,000+ "enhanced growth" division). A +969.8% gain is also reported for a $1M+ division. The divisions allow different instruments, so the figures are not comparable. — [BusinessWire, Feb 2026](https://www.businesswire.com/news/home/20260202090143/en); [Bolsamanía/press release](https://www.bolsamania.com/nota-de-prensa/mercados/j-law-sets-two-year-record-with-1499-return-in-us-investing-championship--21854364.html)
- **Hidden drawdowns:** "Up 960% in November, Third by December: What the Championship Leaderboard Hides" — analysis of month-to-month swings in USIC leaders. — [Complete Trader's Edge](https://completetradersedge.com/usic-leaders-drawdown-monthly-standings/)
- **Larry Williams' 11,376% (1987)** was in the separate Robbins World Cup futures contest, not the USIC (single secondary source). — [Complete Trader's Edge](https://completetradersedge.com/us-investing-championship/)

### Inferences
- Contests reward maximum volatility, because only first place matters. In the Monte Carlo below, a Sharpe 1.0 strategy at 100% volatility has about a 27% chance of a 214%+ year, but about a 73% chance of a 50%+ drawdown within that year (computed).
- Entrants who blow up mostly do not appear in the press releases. Repeat winners are rare (Minervini, 24 years apart).

### Gaps
- No data was found on the distribution of all entrants' returns or their dropout and blow-up rates. Official USIC standings were not checked directly.

## 6. The maths: Sharpe x volatility, Kelly, volatility drag, ruin and losing years

### Takeaway
Expected excess return is roughly Sharpe x volatility, and the maximum achievable long-run growth rate (at full Kelly) is about cash + Sharpe²/2. With a very good Sharpe of 1.0, the best possible median growth is about 70%/yr, and that comes with 100% volatility and near-certain 50%+ drawdowns. So **120-214%/yr is mathematically unreachable at any leverage unless the Sharpe is at least about 1.2-1.5**. At sane volatility (15-30%), it needs a Sharpe of 3.8-7.4, which is Medallion-tier or beyond.

### Cited Findings
- **Fractional Kelly:**
  - At full Kelly, the probability of ever suffering a 50% drawdown is 50%.
  - At half Kelly it drops to 12.5%, while long-run growth falls by only 25%.
  - [Path-dependent drawdown risk paper, PMC 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9955835)
- Fractional Kelly is the best-known practical method for limiting drawdown risk. Boyd et al. propose a risk-constrained Kelly that beats fractional Kelly at the same drawdown risk. — [Busseti, Ryu & Boyd, Stanford, "Risk-Constrained Kelly Gambling"](https://web.stanford.edu/~boyd/papers/pdf/kelly.pdf)
- For practitioner formulas, see Thorp (2006), "The Kelly criterion in blackjack, sports betting and the stock market". — [Thorp 2006 (PDF)](https://www.Gwern.net/doc/statistics/decision/2006-thorp.pdf); [Kelly criterion overview](https://en.wikipedia.org/wiki/Kelly_criterion)
- See also MacLean, Thorp & Ziemba, "Good and bad properties of the Kelly criterion". — [Berkeley-hosted PDF](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf)

### Inferences (all computed; standard continuous-time lognormal model, cash 4%)
- **Relationships used:**
  - Arithmetic expected return = cash + Sharpe x volatility.
  - Geometric (compound) growth is about arithmetic return minus volatility²/2. This "volatility drag" costs about 2pp/yr at 20% volatility, 4.5pp at 30%, 12.5pp at 50%, 50pp at 100% and 112pp at 150%.
  - Kelly-optimal volatility equals the Sharpe ratio. The maximum growth rate is cash + Sharpe²/2, in log terms.
- **Sharpe required for each target, by volatility:**

  | Target (compound) | Minimum Sharpe at any leverage (vol = Sharpe) | Vol 10% | Vol 15% | Vol 20% | Vol 30% | Vol 50% | Vol 100% |
  |---|---|---|---|---|---|---|---|
  | 214%/yr (10%/month) | 1.49 at 149% vol | 11.1 | 7.4 | 5.6 | 3.8 | 2.5 | 1.6 |
  | 120%/yr | 1.22 at 122% vol | 7.5 | 5.1 | 3.9 | 2.65 | 1.75 | 1.25 |
  | 25%/yr | 0.61 at 61% vol | 1.9 | 1.3 | 1.0 | 0.76 | 0.62 | 0.68 |
  | 15%/yr | 0.45 at 45% vol | 1.06 | 0.75 | 0.60 | 0.49 | 0.45 | 0.60 |

  For context, the equity market's long-run Sharpe is roughly 0.3-0.4 (see section 1). A Sharpe of 1.0 sustained for years is considered excellent.
- **Probability of a year below cash, by Sharpe (normal approximation):**

  | Sharpe | Losing year | Losing month | 3-year period below cash |
  |---|---|---|---|
  | 0.3 | 38% | 47% | 30% |
  | 0.5 | 31% | 44% | 19% |
  | 1.0 | 16% (about 1 year in 6) | 39% | 4% |
  | 2.0 | 2.3% | 28% | ~0 |

  Even an excellent strategy loses money in about 4 of every 10 months, so a "+10% every month" target is incompatible with any real return distribution.
- **Drawdown risk under Kelly:** the probability of ever falling to a fraction x of peak is x^(2/c - 1), where c is the Kelly fraction. This matches the PMC figures (50% at full Kelly, 12.5% at half Kelly).
  - Full Kelly: 50% chance of ever halving; 70% chance of ever hitting a 30% drawdown.
  - Half Kelly: 12.5% chance of halving; 34% chance of a 30% drawdown; 75% of maximum growth.
  - Quarter Kelly: 0.8% chance of halving; 8% chance of a 30% drawdown; 44% of maximum growth.
- **Monte Carlo (8,000 paths, daily steps, Sharpe assumed known and constant):**

  | Sharpe | Vol | Median CAGR | P(year ≥120%) | P(year ≥214%) | P(losing year) | Median max drawdown (1y) | P(≥50% drawdown, 1y / 5y) |
  |---|---|---|---|---|---|---|---|
  | 0.5 | 15% | 11% | 0% | 0% | 24% | 12% | 0% / 0.2% |
  | 0.5 | 60% | 18% | 15% | 5% | 39% | 44% | 35% / 95% |
  | 0.5 | 100% | 5% | 23% | 14% | 48% | 65% | 83% / 100% |
  | 1.0 | 15% | 19% | 0% | 0% | 12% | 10% | 0% / 0% |
  | 1.0 | 30% | 35% | 5% | 0.2% | 17% | 21% | 0.4% / 7% |
  | 1.0 | 60% | 60% | 29% | 12% | 22% | 39% | 22% / 81% |
  | 1.0 | 100% | 71% | 40% | 27% | 30% | 59% | 73% / ~100% |
  | 2.0 | 30% | 82% | 27% | 3% | 2.5% | 17% | 0% / 0.3% |
  | 2.0 | 60% | 190% | 67% | 45% | 4% | 32% | 7% / 36% |

  Reading the table:
  - With realistic Sharpe ratios (0.5-1.0), the only way to hit 120-214% in a given year is to run 60-150% volatility. That turns the target into a lottery ticket with a 22-83% chance of a 50%+ drawdown within a year, and near-certainty over 5 years.
  - At Sharpe 0.5, levering beyond about 50% volatility lowers the median outcome, because volatility drag dominates.
- **Multiple-testing warning for 100 bots:** the expected best of 100 independent standard-normal draws is about 2.5. So among 100 zero-skill bots, the luckiest would show an annualised Sharpe of about 2.5 over one year, and about 1.45 annualised over three years, by chance alone. A leaderboard of 100 bots will always produce an apparent "star".

### Gaps
- Real return distributions have fat tails and volatility clustering, so actual drawdown and ruin probabilities at high leverage would be worse than this lognormal model.
- Trading costs, slippage and financing costs for leverage are not included.

## 7. A realistic target for a GBP 10,000 diversified, long-only, unleveraged paper account, and what it takes to aim higher

### Takeaway
A credible target for a diversified, long-only, unleveraged account built from documented factor and trend strategies is **about 8-12%/yr base case, with 15-20%/yr as an ambitious stretch**. That is GBP 65-170/month **on average**, with losing months about 40% of the time and losing years plausibly 1 in 4 to 1 in 6. Aiming at 25%+ needs leverage, concentration, options or crypto weighting, each of which raises drawdown and ruin risk sharply.

### Cited Findings
- **Anchors for "credible":**
  - US equities: 9.8%/yr nominal since 1900. — [UBS GIRY 2026](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
  - HFRI composite: +12.6% in its best year since 2009. — [HFR](https://www.hfr.com/media/market-commentary/hfri-surges-to-strongest-annual-gain-since-2009-as-risks-opportunities-evolve/)
  - Buffett: 19.7%/yr over 61 years. — [Motley Fool](https://www.fool.com/investing/2026/01/09/warren-buffett-stock-99-outperformed-sp-500-1965/?.tsrc=rss)
  - Druckenmiller: about 30%/yr. — [Bloomberg](https://www.bloomberg.com/billionaires/profiles/stanley-f-druckenmiller)
- **Documented premiums are modest and unreliable over a decade:** the US momentum premium was 7.7% p.a. and low-volatility 5.8% p.a., but 22% of country-decades had negative factor premiums. — [UBS GIRY 2026](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
- **Diversification helps:** global rather than domestic equity investing raised Sharpe ratios in most of 32 markets (1974-2025, currency-hedged), and a 60:40 portfolio never fell more than 50% since 1900. — [UBS GIRY 2026](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)
- **Options are a poor route to higher returns for retail:** average bid-ask spreads on weekly options were 12.6%, and USD 5bn+ was lost including costs. — [Bryzgalova et al. 2023](https://lbsresearch.london.edu/id/eprint/2827)
- **Leverage via CFDs:** 74-89% of retail accounts lose money. — [ESMA 2018](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-CFDS-protect-retail-investors)

### Inferences
- **Base case (about 8-12%/yr):** a long-only, diversified, unleveraged portfolio has roughly 12-20% volatility and a Sharpe of about 0.3-0.6. That gives an expected 8-12%/yr, a median max drawdown of about 12-20% in any given year, occasional 30-50% crashes, and about a 25-30% chance of a losing year (computed from section 6).
- **Ambitious-but-credible (15-20%/yr):** this needs a sustained Sharpe of about 0.6-1.0 at 15-20% volatility, which is top-quartile professional territory (Buffett-like over decades). It is plausible in good years; sustaining it is rare.
- **25-40%/yr:** this needs either a Sharpe above 1.3 at 15% volatility (exceptional), or about 1.5-2x leverage on a Sharpe 0.7-1.0 book at 30-40% volatility. Simulations suggest a 7%+ five-year chance of a 50% drawdown even at Sharpe 1 (much more at Sharpe 0.5).
- **120-214%/yr:** this requires Sharpe 2+ at 60%+ volatility, or a gamble at 100%+ volatility. No institutional track record in history has sustained it. Retail attempts (CFDs, options, day trading, prop challenges) fail 75-99% of the time.
- **What to change, and the cost of each:**
  - Leverage (2-3x): return scales linearly, volatility drag scales with the square, and margin calls and ruin probability rise steeply.
  - Concentration (fewer than 10 positions): higher idiosyncratic volatility with no extra expected return unless the stock-picking has real skill.
  - Options: spreads of about 12.6% and negative average retail outcomes.
  - Crypto weighting: much higher volatility, and therefore much larger volatility drag and drawdowns (crypto volatility figures not sourced here).
- **Website framing suggestion:**
  - Report the target as an annual return versus benchmarks (UK cash about 4%, global equity index).
  - Show a monthly range, not a fixed GBP 1,000. For example, "target 10-15%/yr = about GBP 85-125/month average; expect individual months between about -8% and +8%" (computed from 15-20% volatility: monthly s.d. about 4.3-5.8%).
  - Track Sharpe and max drawdown alongside return.

### Gaps
- No single sourced study was found of the expected net return of a multi-strategy, long-only, unleveraged retail portfolio after costs. The 8-12% base case is built from DMS and factor-premium data, not a direct study.
- Backtest-overfitting literature (for example Bailey & López de Prado) was not retrieved, but is relevant to bots that mine many strategies.
- No sourced crypto volatility or return statistics were collected.

## 8. Running costs of 100 AI research bots vs the GBP 1,000/month target

### Takeaway
At $0.50-1.50 per run, 100 bots run daily cost **$1,500-4,500/month, about GBP 1,130-3,380**. That is 11-34% of the GBP 10,000 account **per month**, which is more than the profit target itself and roughly 10-40x the realistic monthly return on GBP 10,000. On a paper account the costs are real and the profits are hypothetical.

### Cited Findings
- The cost inputs ($0.50-1.50 per bot run, 100 bots, daily) are the brief's assumptions, not externally sourced.
- The return benchmarks used below are sourced above: cash about 4% ([BoE Nov 2026](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/november-2026?latest=1)) and long-run equities about 9.8% nominal ([UBS GIRY 2026](https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf)).

### Inferences (computed; assumes USD/GBP about 1.33)

**Monthly bot costs:**

| Cost per run | 30 runs/month (daily) | 21 runs/month (trading days only) | 30-day cost as % of GBP 10k account per month |
|---|---|---|---|
| $0.50 | $1,500 ≈ GBP 1,128 | $1,050 ≈ GBP 789 | 11.3% |
| $1.00 | $3,000 ≈ GBP 2,256 | $2,100 ≈ GBP 1,579 | 22.6% |
| $1.50 | $4,500 ≈ GBP 3,383 | $3,150 ≈ GBP 2,368 | 33.8% |

- **To break even on costs alone**, the GBP 10k account must make about 8-34%/month (about 95-400%/yr simple). To also net GBP 1,000 profit, it needs about 18-44%/month.
- **What realistic returns earn on GBP 10k:**

  | Annual return | Per year | Per month |
  |---|---|---|
  | 10% | GBP 1,000 | ~GBP 83 |
  | 15% | GBP 1,500 | ~GBP 125 |
  | 20% | GBP 2,000 | ~GBP 167 |

  These cover only about 2-15% of the monthly bot bill.
- **Capital needed to make GBP 1,000/month from returns alone:** GBP 150k at 8%/yr, GBP 120k at 10%, GBP 80k at 15%, GBP 60k at 20%.
- **Capital needed to also cover GBP 2,256/month of bot costs (mid case):** about GBP 391k at 10%, GBP 260k at 15% or GBP 195k at 20%.
- **Ways to make the economics work:**
  - Run far fewer bots, for example 5-10 strategy families.
  - Run them weekly instead of daily (most documented factor and trend strategies rebalance monthly).
  - Cache shared research.
  - Use cheaper models for routine scans.
  - Evaluate on annual risk-adjusted return rather than a monthly GBP target.
- **Statistical caution:** 100 bots on one GBP 10k account will mostly trade overlapping, correlated signals, so the diversification benefit is far smaller than "100 strategies" suggests. Also, the best-looking bot after a few months will largely reflect luck (see the multiple-testing point in section 6).

### Gaps
- Actual per-run model and API pricing was not verified here. The $0.50-1.50 range is from the brief.
- The GBP/USD rate at December 2026 was not sourced; 1.33 is an assumption.
- No data was found on how many of 100 LLM research bots would generate genuinely independent signals.
