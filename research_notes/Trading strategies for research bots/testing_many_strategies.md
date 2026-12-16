# Evaluating ~100 Trading Strategies at Once Without Fooling Yourself (multiple testing, backtest overfitting, live-trade sample sizes, promotion/retirement rules for iMoneyPilot research bots)

Context for the report writer: iMoneyPilot runs ~100 paper-trading bots. Each bot posts "calls" scored as a win if price hits the target before the stop within a time limit. That is the "triple-barrier" labelling scheme (profit-taking barrier, stop-loss barrier, vertical time barrier) described in López de Prado's *Advances in Financial Machine Learning* (2018), ch. 3. Purged/embargoed CV is in ch. 7 and CPCV in ch. 12 ([AFML table of contents](https://toc.uni.li/FLMF049641.pdf)). Numbers marked "computed" are the researcher's own calculations, done in Python/scipy with the formulas cited next to them. They are not quoted from a paper. Where a computation reproduces a published number, that is noted.

---

## 1. Multiple testing in finance: HLZ t > 3 hurdle, Harvey-Liu haircut Sharpe ratios, White's Reality Check, Hansen's SPA, Romano-Wolf StepM, FDR (Benjamini-Hochberg)

### Takeaway
With 100 bots, about 5 bots with zero edge will clear p < 0.05 by luck, and there is a 99.4% chance that at least one will (computed). A 100-bot platform therefore needs a multiplicity-adjusted bar. Harvey, Liu & Zhu argue a new factor needs t > 3.0. Bonferroni across 100 tests needs one-sided z ≈ 3.29. Benjamini-Hochberg FDR at q = 10% needs p ≤ 0.001 for the single best bot and p ≤ k·0.001 for the k-th best. Bootstrap "data-snooping" tests (White RC, Hansen SPA, Romano-Wolf StepM) handle correlated bots properly.

### Cited Findings
**Harvey, Liu & Zhu (2016), "…and the Cross-Section of Expected Returns," *Review of Financial Studies* 29(1): 5–68**
- They catalogue 316 published factors and note this "likely underrepresents the factor population." They introduce a multiple-testing framework with historical cutoffs from 1967 onward. Conclusion: "A new factor needs to clear a much higher hurdle, with a t-statistic greater than 3.0. We argue that most claimed research findings in financial economics are likely false." — [HLZ, RFS 2016 (PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF); [OUP](https://academic.oup.com/rfs/article/29/1/5/1843824)
- The paper uses three p-value adjustments: Bonferroni and Holm (which control the family-wise error rate, FWER) and Benjamini-Hochberg-Yekutieli (BHY, which controls the false discovery rate, FDR). Example of the benchmark: Fama-MacBeth's 1973 CAPM beta t-stat of 2.57 "comfortably exceeded the usual cutoff of 2.0." — [HLZ PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF)

**Harvey & Liu (2015), "Backtesting," *Journal of Portfolio Management*, Fall 2015: the haircut Sharpe ratio**
- Common practice is to discount backtested Sharpe ratios by 50%. The authors say "the 50% haircut is only a rule of thumb" and show "the multiple testing haircut is nonlinear": large Sharpe ratios get small haircuts, and marginal ones get large haircuts (sometimes a 50% haircut is "too punitive"). — [Harvey & Liu, JPM 2015 (PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Method: (1) convert SR to a t-ratio (annual SR × √years, i.e. t = SR_monthly·√T for monthly data). (2) Get the single-test p-value pS. (3) Adjust for N tests. Under independence, pM = 1 − (1 − pS)^N. More generally use Bonferroni, Holm or BHY with a correlation adjustment. (4) Invert the adjusted p-value back to a t-ratio, then to the "haircut Sharpe ratio" (HSR). — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Worked example (paper): 20 years of monthly returns (T = 240) with an annual SR of 0.75 gives pS ≈ 0.0008. With N = 200 tests, pM = 0.15, which gives an adjusted annual SR of 0.32, a haircut of about 60%. — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF). (Computed check: t = 3.354, pS = 0.0009, pM = 0.17, HSR = 0.31, haircut = 59%. This matches the paper within rounding.)
- Second worked example (their Matlab `Haircut_SR`): annual SR 1.0 over 120 months, monthly autocorrelation 0.1, 100 tests, average correlation 0.4 between strategies. Autocorrelation-corrected SR = 0.912. Under BHY the adjusted SR = 0.438, a 52.0% haircut. — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Profit hurdle example (`Profit_Hurdle`): 20 years, 10% annual volatility, 300 tests, 5% significance, average correlation 0.4. Required mean return = 0.621%/month under BHY and 0.670%/month averaged across methods. — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Formulas as given: Bonferroni p_adj = min(M·p, 1). For example, with M = 10 strategies, p = 0.05 becomes 0.5. Holm: p(i)_adj = min[max_{j≤i} (M − j + 1)·p(j), 1]. BHY: step-up from the largest p-value, with constant c(M) = Σ_{j=1..M} 1/j, which makes it valid under arbitrary dependence. Original BH uses c(M) = 1, valid under independence or positive dependence. "BHY leads to two more discoveries, compared to Holm, and Holm leads to one more discovery, compared to Bonferroni" in their 6-strategy example. — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Correlation adjustment: they use HLZ's structural model, a mixture in which a strategy has a zero mean with probability p0 and true means are drawn from an exponential distribution. p0 rises with correlation, e.g. p0 = 0.444 at ρ = 0.2 and 0.485 at ρ = 0.4. — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Harvey & Liu add that "a live trading strategy (not a holdout sample of historical data) is a cleaner way to evaluate a strategy's viability." — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)

**Bootstrap data-snooping tests (they handle correlated strategies directly)**
- White (2000), "A Reality Check for Data Snooping," *Econometrica* 68(5): 1097–1126. Tests whether the *best* of K strategies beats a benchmark once the search is accounted for. It bootstraps the distribution of the maximum performance statistic. — [White 2000](https://doi.org/10.1111/1468-0262.00152)
- Hansen (2005), "A Test for Superior Predictive Ability," *JBES* 23(4). It studentizes and recenters the RC so that adding poor or irrelevant strategies does not destroy power, which is a known weakness of the RC. — [Hansen 2005](https://doi.org/10.1198/073500105000000063)
- Romano & Wolf (2005), "Stepwise Multiple Testing as Formalized Data Snooping," *Econometrica* 73(4): 1237–1282 (StepM). It identifies *which* strategies beat the benchmark while controlling FWER, rather than only asking whether the best one does. — [Romano & Wolf 2005](https://doi.org/10.1111/j.1468-0262.2005.00615.x)
- Hansen, Lunde & Nason (2011), "The Model Confidence Set," *Econometrica* 79(2): 453–497. Produces the set of models that contains the best one at a given confidence level. — [MCS](https://doi.org/10.3982/ECTA5771)
- Ready-made implementation: the Python `arch` package's multiple-comparison module offers bootstrap procedures that control FWER, citing White (2000), Hansen (2005), Romano & Wolf (2005) and Hansen-Lunde-Nason (2011). — [arch docs: multiple comparisons](https://arch.readthedocs.io/en/latest/multiple-comparison/multiple-comparisons.html); [arch background/references](https://arch.readthedocs.io/en/latest/multiple-comparison/background.html)
- Benjamini & Hochberg (1995), the original FDR step-up procedure, *JRSS-B* 57(1). — [BH 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)

**2025–2026 work**
- López de Prado, Lipton & Zoonekynd, "How to Use the Sharpe Ratio" (SSRN Oct 2025, revised Mar 2026; ADIA Lab). They propose an inference framework covering sampling variance, non-normality and multiple testing, including the Deflated Sharpe Ratio. Their Monte Carlo experiments report that the corrected methods give more reliable inference than classical t-tests and standard multiple-testing adjustments. Code: github.com/zoonek/2025-sharpe-ratio. — [SSRN 5520741](https://papers.ssrn.com/abstract=5520741); [ADIA Lab summary](https://www.adialab.ae/research-series/how-to-use-the-sharpe-ratio)
- An arXiv paper (2026) on "implementation risk" argues that a strategy can pass every multiple-testing correction yet show materially different Sharpe ratios depending on the backtest engine. On this view, statistical overfitting and implementation differences are separate sources of unreliability. — [arXiv 2603.20319](https://arxiv.org/pdf/2603.20319)

### Inferences
- **Computed thresholds for M = 100 bots:**
  - One-sided Bonferroni at family α = 5%: per-bot α = 0.0005, so z (or t) ≥ 3.29 (two-sided 3.48). This is close to the HLZ t > 3 hurdle.
  - BH at q = 10%: sort the per-bot p-values ascending and find the largest k with p(k) ≤ k·q/M. Thresholds: rank 1 ≤ 0.001, rank 2 ≤ 0.002, rank 5 ≤ 0.005, rank 10 ≤ 0.01, rank 20 ≤ 0.02. Promote every bot ranked up to that k.
  - BHY (arbitrary dependence, which suits correlated bots): divide those thresholds by c(100) = Σ1/j ≈ 5.19.
- **Recommendation for iMoneyPilot:**
  - Use BH (q ≈ 10%) as the "watch-list / promising" flag. FDR tolerates some false positives, which suits a research leaderboard.
  - Use Holm/Bonferroni or Romano-Wolf StepM (FWER) for anything promoted to real capital or marketed as "proven."
  - Count *all* variants ever tried as tests, including retired bots and parameter tweaks, not just the 100 currently live.
- Haircuts are nonlinear. So show users a haircut Sharpe or deflated metric next to the raw one rather than applying a flat 50% discount.

### Gaps
- The HLZ RFS paper's exact count of how many of the 316 factors fail the new hurdle was not extracted in this session.
- The counter-literature (e.g. Jensen, Kelly & Pedersen 2023, "Is There a Replication Crisis in Finance?", *Journal of Finance*, which argues most factors replicate under a Bayesian view) was not verified here.
- The full text of the López de Prado-Lipton-Zoonekynd 2025/26 paper was not read. Its claims rest on the abstract and the ADIA summary.

---

## 2. Backtest overfitting: PBO/CSCV, Deflated Sharpe Ratio, Minimum Track Record Length, expected maximum Sharpe from N trials, live decay of bank strategies

### Takeaway
The best of N zero-skill strategies has a positive expected Sharpe that grows roughly like √(2 ln N). The Deflated Sharpe Ratio sets the significance bar at that expected maximum and corrects for skew, kurtosis and track length. PBO/CSCV directly estimates how often the in-sample winner falls below the median out of sample. Empirically, the median Sharpe of bank "alternative beta" strategies fell 73% from backtest to live.

### Cited Findings
**Expected maximum Sharpe ratio (Bailey & López de Prado 2014, Appendix 1; "False Strategy" logic)**
- For N independent trials whose estimated SRs are ~Normal with mean E[SR] and variance V[SR]:
  `E[max SR] ≈ E[SR] + √V[SR] · ((1 − γ)·Φ⁻¹(1 − 1/N) + γ·Φ⁻¹(1 − 1/(N·e)))`
  Here γ ≈ 0.5772 (Euler-Mascheroni), Φ⁻¹ is the inverse standard normal CDF and e is Euler's number. — [Bailey & López de Prado, "The Deflated Sharpe Ratio," JPM 2014 (PDF)](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- "As the number of independent trials (N) grows, so will grow the expected maximum of {SR}… even if there is no investment skill associated with this strategy class." — [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)

**Probabilistic and Deflated Sharpe Ratio**
- Probabilistic Sharpe Ratio (PSR) is the probability that the true SR exceeds a benchmark SR*, given the sample length and the first four moments:
  `PSR(SR*) = Φ( (SR̂ − SR*)·√(T − 1) / √(1 − γ̂₃·SR̂ + ((γ̂₄ − 1)/4)·SR̂²) )`
  SR̂ is non-annualized (per-observation), γ̂₃ is skewness and γ̂₄ is kurtosis (non-excess, so Normal = 3). — [Bailey & López de Prado, "The Sharpe Ratio Efficient Frontier," *Journal of Risk* 2012 (PDF)](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf); [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- DSR = PSR evaluated at SR* = SR̂₀, where SR̂₀ = √V[{SR̂ₙ}]·((1−γ)Φ⁻¹(1−1/N) + γΦ⁻¹(1−1/(Ne))). V is the variance of SR estimates across trials and N is the number of *independent* trials. "DSR is a PSR where the rejection threshold is adjusted to reflect the multiplicity of trials." Its inputs are the selected SR, T, skew, kurtosis, N and V[SR] across trials. — [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- Worked example (paper): a Treasury auction-seasonality strategy has annualized SR 2.5 on 5 years of daily data (T = 1250), with N = 100 trials, V[SR] = 0.5, skew = −3 and kurtosis = 10. The investor declines it because there is "only a 90% chance that the true SR… is greater than zero." With N = 46 trials, DSR would have been 0.9505, enough for 95%. With Normal returns, the 95% bar would hold up to N = 88. — [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf). (Computed replication: SR̂₀ = 0.1132 daily, DSR = 0.9004; N = 46 gives 0.9505; Normal returns at N = 88 give 0.9505. This exactly matches the paper.)
- Effective number of trials when trials are correlated: given M correlated trials with average correlation ρ̄, interpolate `N̂ = ρ̄ + (1 − ρ̄)·M`, so that ρ̄ → 1 gives N̂ = 1 and ρ̄ → 0 gives N̂ = M. The authors caution that average correlation is ill-conditioned when M exceeds T. They suggest clustering or information-theoretic alternatives. — [DSR paper, Appendix 3](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- When to stop testing: they point to optimal stopping (the "secretary problem," 1/e law). — [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)

**Minimum Track Record Length (MinTRL)**
- `MinTRL = 1 + [1 − γ̂₃·SR̂ + ((γ̂₄ − 1)/4)·SR̂²] · (Z_α / (SR̂ − SR*))²`, measured in observations (not years), with SR in per-observation units. It grows when SR̂ is small, skew is negative, tails are fat or confidence is high. — [Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf)
- Examples (paper): a 2.73-year track record is needed for an annualized SR of 2 to be judged > 1 at 95% (daily IID Normal). Weekly data needs 2.83 years and monthly 3.24 years. Monthly returns with the HFR hedge-fund index's skew and kurtosis need 4.99 years. — [Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf). (Computed replication: 2.73 years daily and 3.24 years monthly.)
- PSR example: an annualized SR of 1.59 over 2 years of monthly data passes at 95% under Normality but fails once the fund's negative skew and kurtosis are included. Three years of the same performance would pass. The authors note the hedge-fund practice of requiring ≥ 3-year track records, and that the asymptotics need > 30 observations. — [Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf)

**Probability of Backtest Overfitting (PBO) via Combinatorially Symmetric Cross-Validation (CSCV)**
- Definition: PBO = the probability that the configuration selected as best in-sample underperforms the *median* of the N configurations out of sample. — [Bailey, Borwein, López de Prado & Zhu, "The Probability of Backtest Overfitting" (rev. Feb 2015; *Journal of Computational Finance* 2017) (PDF)](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)
- Algorithm (paper):
  1. Build matrix M (T × N) of synchronous P&L, one column per strategy or configuration tried.
  2. Split the rows into an even number S of equal blocks.
  3. Form all C(S, S/2) combinations. Each combination's blocks, in time order, form training set J; the complement forms test set J̄.
  4. For each combination, rank the N strategies on J and pick the in-sample best n*.
  5. Find n*'s OOS relative rank ω̄ = rank/(N+1) and its logit λ = ln(ω̄/(1−ω̄)).
  6. PBO = share of combinations with λ ≤ 0.
  For S = 16 the paper says "12,780 combinations". The correct value of C(16,8) is 12,870, so the paper's figure looks like a typo. — [PBO paper](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)
- Other outputs: performance degradation (regression of OOS on IS performance), probability of OOS loss, and stochastic dominance versus picking a strategy at random. A "customary approach would be to reject models for which PBO is estimated to be greater than 0.05." PBO can also serve as a Bayesian prior, or to weight a portfolio of strategies by (1 − PBO). Illustrations show an overfit example with PBO = 74% and a real strategy with PBO ≈ 0.04%. — [PBO paper](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)
- Companion paper: Bailey, Borwein, López de Prado & Zhu, "Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance," *Notices of the AMS* 61 (May 2014): 458–471. — [Notices AMS](https://www.ams.org/notices/201405/rnoti-p458.pdf)

**Live decay of bank-sponsored strategies: Suhonen, Lennkh & Perez (2017), "Quantifying Backtest Overfitting in Alternative Beta Strategies," *JPM* (Winter 2017)**
- About 215 alternative-beta strategies from investment banks (summaries say 15 or 17 banks) across 5 asset classes. Median Sharpe was 1.20 in backtest versus 0.31 live, a median deterioration of 73%. Only 18 of 215 (8.4%) had live SR ≥ backtest SR, and 65 (30%) had negative live SR. The most complex strategies suffered an extra haircut of more than 30% versus simpler ones. — [Alpha Architect summary](https://alphaarchitect.com/2018/08/20/looking-at-alternatives-avoid-complexity-and-magical-backtests/); [CXO Advisory](https://www.cxoadvisory.com/big-ideas/live-performance-of-alternative-beta-products/); [Risk.net](https://www.risk.net/asset-management/5297666/academic-shines-light-on-data-mining-in-alternative-beta)
- Caveat noted in the summaries: the gap may not be due solely to overfitting. (Figures come from secondary summaries; the full paper was not accessed.)

### Inferences
- **Computed: luck ceiling for 100 bots.** E[max of N standard normals] = 1.58 (N=10), 2.53 (N=100), 3.26 (N=1000).
  - An annualized SR estimate has a standard error of roughly 1/√years.
  - So the expected best *annualized* SR among zero-skill bots is about **5.1 after 3 months, 3.6 after 6 months, 2.5 after 1 year, 1.8 after 2 years and 1.5 after 3 years** of daily paper P&L for N = 100 (about 3.3 after 1 year for N = 1000).
  - Implication: a leaderboard topper with SR 2–3 after a few months is exactly what pure luck produces with 100 bots.
  - The same applies to the coordinator's 10%/month target ($1k/month on $10k, about 120%/yr simple). Some of 100 bots will appear to hit it over short windows by chance alone.
- **Effective N for DSR:** with M = 100 bots and average pairwise correlation 0.2 / 0.4 / 0.6, N̂ ≈ 80 / 60 / 41 (computed from the formula above). Also add every parameter variant tried during development.
- **Implementable pipeline:**
  - (a) For each bot family, compute CSCV-PBO on its parameter grid, using S = 16 (12,870 splits) or S = 10 (252 splits) for speed. Reject if PBO > 0.05–0.10.
  - (b) Compute DSR of the chosen configuration, with N̂ and V[SR] taken from the trials actually run. Require DSR ≥ 0.95.
  - (c) Compute MinTRL against SR* = 0 (or a benchmark SR) and do not promote before T ≥ MinTRL.
  - (d) Haircut expectations by about 50–75% for live use, based on Suhonen's median 73% decay.

### Gaps
- Exact published numbers in the original Journal of Computational Finance version of PBO (volume and pages) were not confirmed; the working-paper PDF was used.
- The full text of the Suhonen et al. paper (exact bank count, regression coefficients) was not accessed.

---

## 3. Walk-forward / out-of-sample testing, purged and embargoed CV, paper-trading incubation, and how much live Sharpe lags backtest Sharpe

### Takeaway
Backtest Sharpe barely predicts live Sharpe. Across 888 Quantopian algorithms, R² < 0.025, and the more backtests an author ran, the bigger the shortfall. Published anomalies lose 26% of returns out of sample and 58% post-publication. Bank strategies lose a median 73% of Sharpe live. Risk metrics persist much better: IS→OOS volatility R² = 0.67 and max drawdown R² = 0.34. Use purged/embargoed CV for any learned component. Treat paper incubation as the real test, judged with the sample-size rules in Section 4.

### Cited Findings
**Wiecki, Campbell, Lent & Stauth (2016), "All that glitters is not gold: Comparing backtest and out-of-sample performance on a large cohort of trading algorithms" (Quantopian; SSRN 2745220)**
- 888 algorithms with at least 6 months of OOS performance. "Commonly reported backtest evaluation metrics like the Sharpe ratio offer little value in predicting out of sample performance (R² < 0.025)." — [Wiecki et al. 2016 (PDF)](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf); [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2745220)
- IS vs OOS details:
  - Sharpe: Pearson R² = 0.02.
  - Annual returns: *weakly negative* (R² = 0.015).
  - IS Sharpe over the last year of the backtest: R² = 0.05 (a "recency effect").
  - Sortino: R² = 0.02. Information ratio, Calmar and alpha: R² < 0.005.
  - Annual volatility: R² = 0.67. Max drawdown: R² = 0.34.
  - Baseline: correlation of Sharpe between two halves of the IS period had R² = 0.21. — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)
- Evidence of overfitting: "the more backtesting a quant has done for a strategy, the larger the discrepancy between backtest and out-of-sample performance." Log of backtest-days vs Sharpe shortfall: Spearman R² = 0.017, p < 0.0001. Higher IS volatility was also associated with bigger shortfall. — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)
- Hedged strategies (min hedge ratio > 0.5) had significantly lower volatility both IS and OOS. — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)
- Non-linear ML (random forest and similar) on many backtest features predicted OOS Sharpe with R² = 0.17 on 20% hold-out data. A portfolio built from those predictions beat one built from the top-10 backtest Sharpe algorithms out of sample. Preprocessing removed algorithms correlated > 0.95 with others. The CXO summary gives the periods: in-sample 2010–2015, OOS June 2015 to Feb 2016. — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf); [Quantpedia summary](https://quantpedia.com/quantopians-academic-paper-about-in-vs-out-of-sample-performance-of-trading-alg/)

**McLean & Pontiff (2016), "Does Academic Research Destroy Stock Return Predictability?" *Journal of Finance* 71(1)**
- 97 predictors. "Portfolio returns are 26% lower out-of-sample and 58% lower post-publication." The authors treat 26% as an upper bound on the effect of data mining and attribute the rest to publication-informed trading. — [McLean & Pontiff (PDF)](https://Www.Gwern.net/doc/economics/2016-mclean.pdf); [CFA Institute digest](https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary)

**Purged / embargoed CV and CPCV (López de Prado, AFML 2018)**
- Triple-barrier labels span an interval: from call entry until the first barrier touch or the time limit. Training observations whose label intervals overlap the test fold leak information.
  - *Purging* drops those overlapping training observations.
  - An *embargo* adds a buffer after the test set.
  - *Combinatorial purged CV* (CPCV) tests every combination of groups and stitches them into multiple OOS backtest paths rather than the single path of walk-forward.
  — [AFML table of contents, chs. 3, 7, 12](https://toc.uni.li/FLMF049641.pdf); [fynance CPCV docs](https://fynance.readthedocs.io/en/latest/generated/fynance.data.combinatorial_purged_cv.html); [practitioner explanation: purging & embargo](https://5x5x5x5.github.io/quant-lessons/backtest/purging-embargo/); [purgedcv on PyPI](https://pypi.org/project/purgedcv/0.0.6/)
- Bailey et al. list hold-out weaknesses:
  - The hold-out often leaks into IS through repeated reuse.
  - Small samples make hold-outs inadequate.
  - Once more than one configuration is tried, the hold-out is itself subject to selection bias.
  CSCV was designed partly to address these. — [PBO paper](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)

### Inferences
- **Incubation rule:**
  - Treat backtests only as a *filter*: CSCV-PBO, DSR, plausibility. Never use them as evidence of edge for users.
  - All public claims should rest on post-creation paper calls, time-stamped and immutable once posted.
  - Base live expectations on Suhonen's 73% and McLean-Pontiff's 26–58% decay figures.
- Wiecki's results suggest using volatility, drawdown and hedging (persistent features) as inputs when deciding which bots to trust. Raw backtest Sharpe/return should not be. Log how many backtest iterations each bot's author ran and penalize heavy iteration.
- Walk-forward rule of thumb: fix parameters, roll forward, and never re-tune on the evaluation window. If a bot is re-tuned, restart its live track record (or at least count the re-tune as a new trial in N).

### Gaps
- No primary source was found for a universal "incubation period" length used by industry. The ≥ 3-year hedge-fund practice comes from the Bailey & López de Prado frontier paper. The rest should be derived from MinTRL / sample-size math (Section 4).
- The Wikipedia "Purged cross-validation" page returned 404 when fetched, so purged CV definitions rest on the AFML table of contents and secondary documentation.

---

## 4. How many trades/calls are needed: win-rate confidence intervals, expectancy, profit factor, payoff ratio, SPRT for early promotion/retirement

### Takeaway
Distinguishing a 55% from a 50% win rate (1:1 payoff) needs about 617 calls for one test (one-sided α = 5%, 80% power). With a 100-bot Bonferroni correction it needs about 1,700. After 100 calls, an observed 55% win rate has a 95% CI of about 45–64%. Payoff ratio matters as much as win rate: 40% wins at 2:1 is a 0.2R/trade edge, and breakeven is 33.3%. Wald's SPRT can cut the average number of calls by roughly 35–55% versus a fixed-sample test, but its α must also be multiplicity-adjusted.

### Cited Findings
- Wilson score interval (preferred over the normal "Wald" interval for proportions near 0/1 or small n): centre = (p̂ + z²/2n)/(1 + z²/n), half-width = z·√(p̂(1−p̂)/n + z²/4n²)/(1 + z²/n). — [Binomial proportion confidence interval (Wikipedia)](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)
- SPRT (Wald):
  - Cumulative log-likelihood ratio S_i = S_{i−1} + log Λ_i.
  - Accept H1 when S_i ≥ b ≈ log((1−β)/α). Accept H0 when S_i ≤ a ≈ log(β/(1−α)). Otherwise continue.
  - The bounds are approximate in discrete sampling because S can overshoot.
  - Wald & Wolfowitz proved the SPRT optimal.
  — [Sequential probability ratio test (Wikipedia)](https://en.wikipedia.org/wiki/Sequential_probability_ratio_test)
- Sharpe/track-record analogues: MinTRL and PSR (Section 2) are the return-series equivalents of these sample-size rules. Negative skew (e.g. strategies with tight targets and wide stops) increases the required length. — [Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf)

### Inferences
All numbers below are **computed**: normal-approximation sample size n = [(z_α√(p0q0) + z_β√(p1q1))/(p1−p0)]², exact binomial tails, Wilson intervals and Monte Carlo simulation (scipy/numpy). The formulas are the standard ones cited above.

**A. Calls needed to tell win rate p1 from p0 (one bot)**

| H0 → H1 | 1-sided α=5%, 80% power | 2-sided α=5%, 80% power | 1-sided α=5%, 90% power | Bonferroni over 100 bots (α=0.0005), 80% power |
|---|---|---|---|---|
| 50% → 52% | 3,863 | 4,904 | 5,349 | 10,669 |
| 50% → 55% | **617** | 783 | 853 | **1,704** |
| 50% → 60% | 153 | 194 | 211 | 424 |
| 33.3% → 40% (2:1 payoff, breakeven → +0.2R) | 318 | 402 | 444 | 868 |
| 33.3% → 45% (2:1 payoff) | 105 | 133 | 147 | 286 |

**B. Minimum wins for an exact one-sided binomial p < 0.05 (and p < 0.0005) vs a 50% null**
- 30 calls: 20 (66.7%) / 25 (83.3%)
- 50 calls: 32 (64%) / 37 (74%)
- 100 calls: 59 (59%) / 67 (67%)
- 200 calls: 113 (56.5%) / 124 (62%)
- 500 calls: 269 (53.8%) / 288 (57.6%)
- 1,000 calls: 527 (52.7%) / 553 (55.3%)

**C. 95% Wilson CI around an observed 55% win rate**
- n = 20: [34%, 74%]
- n = 50: [41%, 68%]
- n = 100: [45%, 64%]
- n = 200: [48%, 62%]
- n = 500: [51%, 59%]
- n = 1,000: [52%, 58%]
- Rule of thumb: the half-width is about 1/√n (e.g. ±10 points at 100 calls, ±3 points at 1,000).

**D. Luck among 100 coin-flip bots (true p = 0.5, simulation with 20,000 repetitions)**
- After 20 calls each, the median *best* bot shows 75% wins, and about 25 bots show ≥ 60%.
- After 50 calls: best ≈ 68%, about 10 bots ≥ 60%.
- After 100 calls: best ≈ 62%, about 2.9 bots ≥ 60%.
- After 200 calls: best ≈ 58.5%. After 500 calls: best ≈ 55.4%.
- So a "top bot at 65% after 50 calls" is not evidence of anything on a 100-bot site.

**E. Expectancy in R multiples and payoff ratio**
- With win = +b·R and loss = −1R: E[R] = p·b − (1−p). Breakeven win rate = 1/(1+b). Profit factor PF = p·b/(1−p). Per-trade SD = √(p·b² + (1−p) − E²).
- Calls needed for the *expected* t-stat (E/SD·√n) to reach 2 (about 50% power), and for 80% power at one-sided α = 5% and α = 0.0005:

| Win rate / payoff | E[R] per call | SD | Breakeven WR | PF | n for E[t]=2 | n, 80% power α=5% | n, 80% power α=0.0005 |
|---|---|---|---|---|---|---|---|
| 55% / 1:1 | 0.10R | 0.995 | 50% | 1.22 | 396 | 613 | 1,691 |
| 40% / 2:1 | 0.20R | 1.47 | 33.3% | 1.33 | 216 | 334 | 923 |
| 35% / 3:1 | 0.40R | 1.91 | 25% | 1.62 | 92 | 141 | 389 |
| 60% / 0.8:1 | 0.08R | 0.88 | 55.6% | 1.20 | 487 | — | — |
| 45% / 1.5:1 | 0.125R | 1.24 | 40% | 1.23 | 396 | — | — |

- Win rate alone misleads. A 60%-win bot with 0.8:1 payoff (+0.08R) is *weaker* than a 35%-win bot at 3:1 (+0.40R), and it needs about 5× as many calls to prove itself.

**F. Profit factor is very noisy (simulation, 200,000 repetitions)**
- For a true PF of 1.33 (40% wins at 2:1), the 95% range of observed PF is:
  - 0.61–2.62 at 30 calls
  - 0.90–2.00 at 100 calls
  - 1.01–1.77 at 200 calls
  - 1.12–1.60 at 500 calls
  - 1.17–1.51 at 1,000 calls
- P(observed PF < 1) is 18% at 30 calls, 9% at 100 and 2.5% at 200.
- For a zero-edge bot (true PF = 1), P(observed PF ≥ 1.5) is 17% at 30 calls, 7.6% at 50, 2.8% at 100 and 0.3% at 200.
- Do not display a PF until a bot has at least 100–200 calls, or always show it with a CI.

**G. SPRT for promote/retire (Bernoulli wins)**
- Per call, add ln(p1/p0) for a win and ln((1−p1)/(1−p0)) for a loss.
- H0 p0 = 0.50 vs H1 p1 = 0.55, α = 0.05, β = 0.20:
  - Upper boundary A = ln(16) = 2.773; lower boundary B = ln(0.2105) = −1.558.
  - Each win adds +0.0953 and each loss adds −0.1054.
  - In terms of wins after n calls, promote if wins ≥ (A + 0.1054·n)/0.2007 and retire if wins ≤ (B + 0.1054·n)/0.2007. That gives:
    - n = 100: promote ≥ 66.3 wins, retire ≤ 44.7
    - n = 200: ≥ 118.8 / ≤ 97.2
    - n = 400: ≥ 223.8 / ≤ 202.3
    - n = 800: ≥ 433.9 / ≤ 412.3
  - Simulated (4,000 repetitions): if the true p = 0.50, false promotion rate = 4.6% with a mean of 274 calls to decide (median 191, 90th percentile 585). If the true p = 0.55, power = 81% with a mean of 391 calls (median 322). The fixed-sample test needs 617.
- 2:1 payoff, p0 = 1/3 vs p1 = 0.40: a win adds +0.1823 and a loss adds −0.1054. If true p = 1/3, false promotion = 4.8% with a mean of 146 calls. If true p = 0.40, power = 80% with a mean of 205 calls (fixed test: 318).
- **Multiplicity still applies to SPRT.** With 100 bots at α = 0.05 each, about 5 bots with zero edge get promoted. With per-bot α = 0.005 (A = 5.075), a null bot is falsely promoted 0.5% of the time, and a true 55% bot needs a mean of 771 calls (90th percentile 1,422). With α = 0.0005 (A = 7.378), the mean is 1,148 calls.
- Practical design:
  - Asymmetric errors: strict α for promotion, lenient for retirement, because retiring a weak bot is cheap.
  - Cap the maximum sample (truncated SPRT).
  - Do not apply fixed-n tests repeatedly after every call. "Peeking" inflates false positives, and this is exactly the problem SPRT solves.
- For R-multiple outcomes that include time-limit exits with partial R, run the SPRT or a t-test on the per-call R values (normal approximation) instead of the Bernoulli win flag.

**H. Calendar time**
- A bot making about 1 call per trading day needs about 2.5 years to reach 617 calls. To reach a 100-bot Bonferroni-grade 1,704 calls it needs about 7 years.
- Faster-calling bots (many calls/day) reach significance sooner, but their calls overlap and are correlated (see Section 5), so the effective n is smaller than the raw count.

### Gaps
- No peer-reviewed source was found that gives specific trade-count rules for profit factor. The profit-factor figures above are the researcher's simulations.
- Always-valid / mixture-SPRT confidence sequences (useful when there is no fixed H1) were not researched in this session.

---

## 5. Scoring design: why win rate misleads, which metrics to publish, benchmark-relative scoring, overlapping calls and correlation between bots

### Takeaway
Score each call in R multiples and as excess return over the benchmark (SPY/BTC) over the identical holding window. Aggregate each bot into a daily-marked paper portfolio so Sharpe, drawdown and DSR/PSR can be computed. Correct for overlapping calls and cross-bot correlation (effective N) before ranking. Show uncertainty (CIs, deflated or haircut metrics) next to every headline number.

### Cited Findings
- Volatility and drawdown persist from IS to OOS (R² = 0.67 and 0.34) while Sharpe and returns barely do (R² ≤ 0.02). IS strategies with excess volatility had worse OOS Sharpe. Raising returns, rather than cutting volatility, seemed "more prone to overfitting." — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)
- Non-normality matters for evaluation: negatively skewed, fat-tailed track records need much longer samples (PSR and MinTRL penalize skew and kurtosis). A 1.59 SR over 2 years was hiding a 15%-probability adverse regime. — [Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf)
- Regression to the mean: selecting the best performer produces the "winner's curse." Out-of-sample performance "is likely to disappoint," which the shrinkage-estimation literature (Efron 2011) calls "regression to the mean." — [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- Autocorrelation correction: the Harvey-Liu haircut program first adjusts the Sharpe ratio for serial correlation. With monthly AC = 0.1, an SR of 1.0 becomes 0.912. — [Harvey & Liu 2015](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Correlated trials reduce the effective number of independent tests: N̂ = ρ̄ + (1 − ρ̄)M. — [DSR paper](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- Overlapping labels: triple-barrier labels with overlapping time spans are not IID. AFML covers sample weighting by uniqueness (ch. 4) and purging for CV (ch. 7). — [AFML table of contents](https://toc.uni.li/FLMF049641.pdf)
- PBO input requirement: all strategies' P&L must be on a common synchronous time index, aggregating different trade frequencies to common rows. This is a direct reason to mark every bot to a daily P&L series. — [PBO paper](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)

### Inferences
**Per-call record (implementable).** Store:
- entry, target and stop prices, and the time limit
- outcome: target, stop or timeout
- exit price and time
- **R multiple** = (exit − entry)/(entry − stop) for longs, sign-flipped for shorts. A target hit gives +b, a stop hit gives −1, and a timeout gives fractional R.
- **excess return** = call return − benchmark return over [entry, exit] (SPY for US equities, BTC for crypto, or a beta-adjusted version: call return − β·benchmark return)
- the gross return assumption plus a cost and slippage assumption

Scoring timeouts as losses or ignoring them both bias the win rate. Recording fractional R avoids that.

**Per-bot dashboard (publish all of these, each with its CI):**
- number of calls (n) and *effective n*
- win rate with a Wilson CI
- breakeven win rate given the average payoff
- expectancy in R with a t-stat or CI
- average excess return per call vs benchmark, and % of calls that beat the benchmark
- profit factor (only once n ≥ 100–200)
- Sharpe of the daily paper portfolio, its PSR(0) and DSR (with N̂ = the platform's effective trial count)
- max drawdown and volatility (these persist best per Wiecki)
- skew of the R distribution
- average holding time and exposure
- correlation to SPY/BTC and to the bot's nearest neighbour

**Why win rate misleads:**
- Payoff asymmetry: breakeven = 1/(1+b).
- Market drift: in a bull market long-only bots win often. That is why to benchmark-adjust.
- Target/stop geometry: tight targets and wide stops inflate the win rate while creating negative skew.
- Timeouts.

**Overlapping calls within a bot:**
- Convert to a daily mark-to-market portfolio, e.g. 1R risk per call and equal risk budget, and compute statistics on daily returns.
- Alternatively weight each call by average uniqueness (1/number of concurrent calls on correlated assets).
- Or cluster calls on the same asset or day as one observation for significance tests.
- Use a Newey-West or Lo-style autocorrelation adjustment for Sharpe t-stats.

**Correlation across bots:**
- Compute pairwise correlations of the daily bot P&L series and cluster them (e.g. hierarchical clustering).
- Report "effective number of independent bots."
- Apply FDR/FWER at the cluster level, or use bootstrap StepM / SPA, which use the joint distribution.
- Flag a new bot that correlates > 0.7 with an existing one as a duplicate (the WorldQuant-style rule in Section 6).

**Shrinkage display:** show a Bayesian or empirically shrunk win rate (e.g. a Beta prior centred on the platform average, worth about 50–100 pseudo-calls). This stops low-n bots topping the leaderboard. Rank by the *lower* confidence bound, not the point estimate.

**Suggested status thresholds (researcher's synthesis of Sections 1–4):**
- **Incubating:** fewer than 100 calls or under 3 months; no ranking shown.
- **Promising:** BH q ≤ 10% on expectancy (or SPRT with per-bot α = 0.05) and positive excess return vs benchmark.
- **Validated / promote to small real capital:** Holm/Bonferroni-adjusted p < 0.05 across all bots ever run (about t ≥ 3.3), or SPRT with α ≈ 0.0005. Also require DSR ≥ 0.95, PBO (if a grid was searched) ≤ 0.10, max drawdown within design limits and average correlation < 0.5 with already-promoted bots.
- **Retire:**
  - SPRT accepts H0 (no edge), or
  - the upper 95% confidence bound of expectancy falls below about 0R, or
  - a rolling-window decay test shows live expectancy significantly below the incubation estimate, or
  - the bot becomes > 0.7 correlated with a better bot.

### Gaps
- No published standard was found that defines "benchmark-relative hit rate" for discrete calls. The design above is a synthesis rather than a cited industry standard.
- No source was found for how Quantopian or others treated overlapping positions in contest scoring beyond daily-return-based metrics.

---

## 6. Strategy "tournament" designs: how Numerai, WorldQuant, Quantopian and Two Sigma manage thousands of signals (correlation filters, meta-models, allocation by live performance, decay monitoring)

### Takeaway
Large signal platforms do four things. They score live (out-of-sample) performance only, over fixed forward horizons. They pay heavily for *unique contribution* to an ensemble rather than raw accuracy (Numerai now weights MMC 4× NCORR). They filter near-duplicate signals by correlation (WorldQuant-style ~0.7 self-correlation limit). They make participants put capital at risk with capped upside and downside. iMoneyPilot can copy these: forward-only scoring, an ensemble "meta-bot," contribution-based ranking and correlation de-duplication.

### Cited Findings
**Numerai (docs current as of Nov–Dec 2026)**
- Scores:
  - CORR/NCORR: correlation (and neutralized correlation) of predictions with the target.
  - MMC/NMMC: meta-model contribution, i.e. how much a prediction adds to the stake-weighted Meta Model.
  - CWMM: correlation with the meta model; informational only, not used for payouts.
  — [Numerai scoring docs](https://docs.numer.ai/numerai-tournament/scoring)
- Horizons:
  - "20D2L": 20 days of returns after a 2-day lag. The first score arrives about 4 days after the round opens and the final score about a month later.
  - "60D2L": about 12 weeks with the stake locked.
  - From round 1343, scoring uses a 60-day target. — [Numerai scoring docs](https://docs.numer.ai/numerai-tournament/scoring)
- Payout code:
  - `round_return = clip(payout_factor × Σ(score × multiplier), −burn_cap, payout_cap)`; `settlement = round_stake × round_return`; payout_factor = 1 in v3.
  - Classic rounds 1343–1392: 3×CORR60 + 15×MMC60, caps ±100%.
  - From round 1393 (Nov 6, 2026): **8×NCORR + 32×NMMC**, asymmetric caps of +200% / −100% of stake.
  - Planned from round 1433 (Jan 1, 2027; a plan, not yet confirmed): 16×NBMC + 32×NMMC.
  - Signals: caps of 3.5% of round stake.
  - Earlier continuous staking capped payout or burn at 5%.
  — [Numerai staking docs](https://docs.numer.ai/numerai-tournament/staking); [Numerai scoring docs](https://docs.numer.ai/numerai-tournament/scoring)
- Other mechanics:
  - Neutral-churn penalty from round 1399: retained fraction of positive payout = min(1, 2/(1 + exp(10 × (mean neutral churn − 0.1)))). This discourages models that keep changing their predictions.
  - Unstaked submissions get zero weight in the stake-weighted meta model.
  - Model reputation is a trailing one-year average of resolved scores.
  — [Numerai staking docs](https://docs.numer.ai/numerai-tournament/staking); [Numerai scoring docs](https://docs.numer.ai/numerai-tournament/scoring)

**WorldQuant**
- "101 Formulaic Alphas" (Kakushadze 2016) presents 101 real production alphas, with average holding periods of about 0.6–6.4 days and an average pairwise correlation of 15.9%. Returns are strongly correlated with volatility, with no significant dependence on turnover. — [arXiv 1601.00991](https://arxiv.org/abs/1601.00991)
- Related: Kakushadze & Tulchinsky, "Performance v. Turnover: A Story by 4,000 Alphas." — [arXiv 1509.08110](https://arxiv.org/pdf/1509.08110)
- WorldQuant BRAIN submission criteria (**unofficial, from community sources**):
  - Delay-1 IS Sharpe > 1.25
  - fitness ≥ 1.0, where fitness = Sharpe × √(|Returns| / max(Turnover, 0.125))
  - turnover between 1% and 70%
  - self-correlation < 0.7 with one's own submitted alphas, unless Sharpe is ≥ 10% higher than the correlated alpha
  - a sub-universe robustness test
  The criteria reportedly vary by region and delay. — [WQ-Brain GitHub tool](https://github.com/RussellDash332/WQ-Brain); [Quantt review of WorldQuant BRAIN](https://www.quantt.co.uk/resources/worldquant-brain)

**Quantopian**
- The firm's own study of its crowd algorithms found backtest Sharpe almost useless for predicting live results (R² < 0.025). An ML model on backtest features (R² = 0.17), plus favouring low-volatility and hedged strategies, beat picking by top backtest Sharpe. — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)
- Its pipeline also removed algorithms correlated > 0.95 with others before analysis. — [Wiecki et al. 2016](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)

**Portfolio of strategies weighted by overfitting risk**
- Bailey et al. suggest computing PBO on many strategies and weighting a portfolio by (1 − PBO), 1/PBO or a similar scheme. — [PBO paper](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)

### Inferences
**Meta-bot.** Build an ensemble "iMoneyPilot consensus" from all bots, weighted by shrunk live expectancy and inverse correlation. Then score each bot on *marginal contribution*: the change in the ensemble's live Sharpe/expectancy when the bot is removed or down-weighted. This mirrors Numerai MMC. It rewards bots that are right when others are wrong and stops 20 near-identical momentum bots from crowding the leaderboard.

**Correlation filter.** Before a new bot enters incubation, run a 3–6 month shadow period and reject it if its daily P&L correlation with any active bot is > 0.7, unless it is clearly better (the WorldQuant-style rule). Keep the platform's average pairwise correlation low; WorldQuant's published alphas average about 16%.

**Capital allocation by live performance.** Allocate paper or real capital in proportion to the lower confidence bound of live expectancy (or DSR/PSR). Cap allocation per bot and per cluster. Re-estimate monthly. Use fixed forward horizons, like Numerai's 20- or 60-day resolution, so scores are not cherry-picked.

**Decay monitoring.**
- Track a rolling 60–120-call expectancy and a CUSUM or SPRT against the bot's incubation estimate. Expect large decay (73% median Sharpe decay for bank strategies; 26–58% for published anomalies).
- Demote on a significant decline rather than on one bad month.
- Penalize churn: frequent re-tuning resets the track record, in the spirit of Numerai's neutral-churn penalty.

**Platform-level honesty metric.** Publish the platform's total trial count (all bots and variants ever run) and the expected best-of-N luck level (e.g. "with 100 bots, the best zero-skill bot is expected to show about 62% wins after 100 calls"). Users can then compare leaders against luck.

### Gaps
- No reliable public source was found on Two Sigma's internal signal-management process (its competitions and Halite are not equivalent), so nothing about Two Sigma is claimed here.
- Official WorldQuant BRAIN documentation was not accessible. The thresholds above are community-reported and may differ by region, delay and date.
- Quantopian's later allocation criteria (the "Making the Grade" talk by J. Stauth) and the reasons for its 2020 shutdown were not verified in this session.
