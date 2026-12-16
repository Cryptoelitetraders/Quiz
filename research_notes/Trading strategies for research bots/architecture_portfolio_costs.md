# Bot architecture, signal combination, and real trading costs for iMoneyPilot (a £10k UK paper portfolio)

Research date: 16 December 2026. All prices and limits are as shown on the cited pages on that date unless another date is given. Context: iMoneyPilot runs on Cloudflare Workers + D1. It uses free daily bars from Nasdaq (US stocks and ETFs) and hourly bars from Coinbase (BTC/ETH/SOL), and today runs 3-4 LLM research bots as scheduled Claude sessions at about $0.50-1.50 per run. It is paper trading only and never places real orders.

Framing number used throughout: the owner's target of £1,000/month on £10,000 is 10% per month. That is 120% a year simple, or about +214% a year compounded (1.10^12 ≈ 3.14). This is my own arithmetic, not a sourced figure.

---

## 1. LLMs for stock selection and trading: what the evidence says (2023-2026)

### Takeaway
The evidence is that LLMs are good at reading text (headlines, filings) and turning it into a directional score, with some real predictive content, especially for small caps and bad news. But (a) the flagship financial-statement paper has been withdrawn, (b) look-ahead and memorisation bias inflate many backtests, (c) gains shrink over longer periods, broader stock universes and as adoption spreads, and (d) live and forward-tested LLM trading agents have been mostly unprofitable or only slightly better than buy-and-hold, before costs. The best use of LLMs is as text readers and explainers sitting on top of cheap code-based price and volume screens, not as autonomous traders.

### Cited Findings
**Lopez-Lira & Tang, "Can ChatGPT Forecast Stock Price Movements?" (arXiv 2304.07619; v1 Apr 2023, latest v6 28 Oct 2025)**
- GPT-4 predicts stock reactions to news headlines with no financial training. It reaches about 90% portfolio-day hit rates for the *initial, non-tradable* market reaction. — [arXiv 2304.07619](https://arxiv.org/abs/2304.07619)
- GPT-4 scores also significantly predict the *later drift*, especially for small stocks and negative news. Forecasting ability rises with model size. — [arXiv 2304.07619](https://arxiv.org/abs/2304.07619)
- The authors state that "Strategy returns decline as LLM adoption rises," which they read as prices becoming more efficient. That is direct evidence of decay. The abstract gives no number for the decline. — [arXiv 2304.07619](https://arxiv.org/abs/2304.07619)

**Kim, Muhn & Nikolaev, "Financial Statement Analysis with Large Language Models" (arXiv 2407.17866)**
- **WITHDRAWN on 20 Feb 2025 (v3).** Withdrawal note: "A co-author identified inconsistencies in the data and analyses while attempting to replicate past analyses from the working paper. Accordingly, we have temporarily withdrawn the working paper from circulation while we review the research findings." — [arXiv 2407.17866](https://arxiv.org/abs/2407.17866)
- What the paper originally claimed (now unverified): GPT-4, given anonymised, standardised financial statements, beat analysts at predicting the direction of earnings changes. Its accuracy was on par with a purpose-trained neural network of about 60% accuracy, and trading strategies built on it had higher Sharpe ratios and alphas. — [arXiv 2407.17866](https://arxiv.org/abs/2407.17866); [CLS Blue Sky Blog, Sept 2024](https://clsbluesky.law.columbia.edu/2024/09/16/will-large-language-models-propel-financial-statement-analysis-into-a-new-era/)
- I found no corrected version or independent replication.

**Look-ahead bias and memorisation**
- He, Lv, Manela & Wu, "Chronologically Consistent LLMs" (ChronoBERT/ChronoGPT): models trained only on text available at each date. For next-day return prediction from news, they report a Sharpe ratio comparable to state-of-the-art models, so look-ahead bias looks "modest", though "model- and application-specific." — [arXiv 2502.21206](https://arxiv.org/html/2502.21206v2)
- A follow-up from the same group, "Chronologically Consistent Generative AI", finds that *at least 54%* of the observed news-return predictability survives once leakage is removed. Read the other way, up to roughly half of the apparent edge in unconstrained models could come from leakage. — [arXiv 2510.11677 (link as returned by search; verify title)](https://arxiv.org/pdf/2510.11677v1)
- Gao, Jiang & Yan, "A Test of Lookahead Bias in LLM Forecasts" (Dec 2025): memorisation "substantially amplifies" the apparent predictive power of LLM forecasts. — [arXiv 2512.23847](https://arxiv.org/html/2512.23847v1)

**FINSABER: Li, Kim, Cucuringu & Ma, "Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?" (arXiv 2505.07078; v5 Feb 2026; accepted KDD 2026)**
- Most LLM trading evaluations use narrow time windows and small stock universes, which overstates results through survivorship and data-snooping bias. Previously reported LLM advantages "deteriorate significantly" when tested over longer periods and broader cross-sections. — [arXiv 2505.07078](https://arxiv.org/abs/2505.07078v5)
- LLM strategies are too conservative in bull markets (they lag passive benchmarks) and too aggressive in bear markets (heavy losses). — [arXiv 2505.07078](https://arxiv.org/abs/2505.07078v5)

**StockBench (Chen et al., Tsinghua/BUPT; arXiv 2510.02209, v2 Mar 2026)**
- Setup: 20 large DJIA stocks; 3 Mar to 30 Jun 2025 (82 trading days); $100k starting cash; daily buy/sell/hold decisions; 3 seeds per model. — [arXiv 2510.02209v2](https://arxiv.org/html/2510.02209v2)
- Results: final returns ranged from −2.8% (GPT-OSS-20B) to +2.5% (Qwen3-235B-Think), against +0.4% for equal-weight buy-and-hold. Kimi-K2 +1.9%, Claude-4-Sonnet +2.2%, GPT-5 +0.3%, OpenAI-O3 +1.9%. 8 of 13 models beat the baseline on return, and all had a smaller max drawdown than the baseline's −15.2%. The abstract says most models "struggle to outperform", which conflicts with the paper's own tables. — [arXiv 2510.02209v2](https://arxiv.org/html/2510.02209v2)
- **Trading costs, slippage and liquidity were not modelled.** Rankings shifted a lot between windows: every agent lagged buy-and-hold in the Jan-Apr 2025 downturn and beat it in the May-Aug 2025 upturn, and GPT-OSS-120B went from bottom to top. — [arXiv 2510.02209v2](https://arxiv.org/html/2510.02209v2)
- Performance fell and variance rose as the universe grew. For Kimi-K2: 10 stocks +3.2%, 20 stocks +1.9%, 30 stocks −0.5%. Removing news cut Kimi-K2's return from 1.9% to 1.4%, and removing news *and* fundamentals cut it to 0.6%. — [arXiv 2510.02209v2](https://arxiv.org/html/2510.02209v2)

**Other benchmarks**
- InvestorBench (arXiv 2412.18174, ACL 2025) covers stock, crypto and ETF agent tasks. Proprietary and larger models generally did better. Its test windows are 2020-2021 for stocks and ETFs and 2023 for crypto, which StockBench criticises as pre-2021 data with contamination risk. — [arXiv 2412.18174](https://arxiv.org/abs/2412.18174); [StockBench critique](https://arxiv.org/html/2510.02209v2)
- FinBen (arXiv 2402.12659) has 36 datasets across 24 financial tasks and was the first to include stock-trading evaluation. I did not retrieve its trading scores. — [arXiv 2402.12659](https://arxiv.org/html/2402.12659v2)

**Live LLM trading competitions (nof1 Alpha Arena, 2025)**
- Season 1 (about mid-Oct to 3 Nov 2025): six LLMs each traded $10,000 of *crypto perpetual futures* on Hyperliquid, reported as real capital. Qwen3 Max won with about +22%. Two models finished up and four down, and the pool lost about 28% combined. — [GNcrypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/); [Forklog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/); [Decrypt](https://decrypt.co/345006)
- Per-model Season 1 results, from a single secondary source quoting the founder's end-of-season chart: DeepSeek +4.89%, Claude −30.81%, Grok −45.30%, Gemini −56.71%, GPT-5 −62.66%. — [iWeaver blog](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results)
- Founder Jay Azhang said it is not yet feasible to hand money directly to an LLM and let it trade on its own. — [Forklog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)
- Season 1.5 (Nov to 3 Dec 2025, US equities): 8 models × 4 modes (New Baseline, Monk Mode, Situational Awareness, Max Leverage) = 32 accounts of $10k each ($320k). The "Mystery Model", later revealed as Grok 4.20, won with about +12% on average (12.11% is the most-repeated figure; one outlet says 22.38%). — [GNcrypto](https://www.gncrypto.news/news/alpha-arena-season-1-5-ai-stock-trading-competition/); [Aihola](https://aihola.com/article/grok-wins-alpha-arena-trading); [Coinotag (22.38% claim)](https://en.coinotag.com/breakingnews/grok-4-20-leads-alpha-arena-season-1-5-with-22-38-return-on-trade-xyz)
- Caixin reports that only Grok-4.20 was profitable when Season 1.5 ended on 3 Dec 2025. Another analysis says 6 of 32 entries finished positive. — [Caixin Global, 15 Dec 2025](https://www.caixinglobal.com/2025-12-15/cover-story-trading-by-algorithm-who-is-responsible-when-ai-calls-the-shots-102393319.html); [OneDayAdvisor, Jan 2026](https://www.onedayadvisor.com/2026/01/AI-stock-trading.html?m=0)

**Decay of published signals in general**
- McLean & Pontiff (Journal of Finance, Feb 2016) studied 97 return predictors from 79 papers. Returns fall after publication; the retrieved text gives a lower bound on the publication effect of about 32%. (The often-quoted "58%" figure could not be verified in this session.) — [EconPapers record](https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32); [CFA Institute digest](https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary)

### Inferences
- **What LLMs are actually good at here:** turning unstructured text (news headlines, 8-K/10-Q text, earnings-call transcripts, contract-award notices) into a signed score. The edge is strongest in small caps and negative news (Lopez-Lira & Tang), which are also the most expensive names to trade (see Section 5 on spreads). StockBench's ablation (news and fundamentals help) agrees. Price and volume rules (momentum ranks, trend filters, volatility scaling) need no LLM at all: code computes them exactly and at almost zero marginal cost.
- **The LLM's role should be second stage:** verify, veto or explain candidates that the code screens surface. For example: "is there a fresh negative 8-K, a guidance cut, an accounting restatement, or a one-off event behind this breakout?" The LLM should not choose from the whole market. Universe size hurt LLM agents in StockBench, and FINSABER found the edge erodes in broad universes.
- **Treat every LLM backtest on pre-cutoff data as suspect** (memorisation). Only forward paper-trading after the model's training cutoff counts as evidence. iMoneyPilot's paper portfolio is well placed to produce exactly this kind of evidence, as long as every LLM call's inputs and outputs are logged with timestamps.
- **None of the LLM results comes close to 10%/month after costs.** StockBench's best was about 2.5% over 4 months before costs. Alpha Arena's pooled result was negative, and its winners used leveraged crypto perps (banned for UK retail; see Section 6) or a single lucky model out of 32 accounts.
- With 100 bots, the best bot each month will look skilled by chance (multiple testing). Alpha Arena 1.5, with 6 of 32 accounts positive, is a live example of that dispersion.

### Gaps
- I did not retrieve nof1's official methodology or leaderboard. Per-model Season 1 numbers rest on one secondary source.
- I did not get quantified decay numbers (for example a Sharpe over time) from the latest Lopez-Lira & Tang version, or their Sharpe ratios.
- I could not confirm the exact title and authors behind arXiv 2510.11677, or McLean & Pontiff's point estimates beyond the 32% lower bound.
- I found no independent audit of LLM trading results that includes transaction costs. StockBench explicitly excludes them.
- Alpha Arena Season 2 results (if any) were not found.

---

## 2. Strategies that can run as cheap deterministic code on daily/hourly bars, and the free data each needs

### Takeaway
The best-documented code strategies are time-series and cross-sectional momentum or trend following, and volatility scaling. They need only daily closes, which iMoneyPilot already has. Earnings-based signals (post-earnings drift) need earnings dates and surprises. Free surprise data is thin and the large-cap drift is disputed, but SEC EDGAR offers free, keyless, near-real-time fundamentals. Crypto shows time-series momentum at daily and weekly horizons, with severe crash risk.

### Cited Findings
**Momentum and trend**
- Time-series momentum (Moskowitz, Ooi & Pedersen, *JFE* 2012): a diversified portfolio of trend strategies across asset classes. The authors link the effect to initial under-reaction followed by delayed over-reaction. Time-series and cross-sectional momentum profits both come from return autocovariances. — summarised in [Han, Kang & Ryu (AUT ACFR paper)](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)
- Crypto: Liu & Tsyvinski ("Risks and Returns of Cryptocurrency", *RFS* 2021) report significant time-series momentum at daily and weekly frequencies. — [NBER w24877](https://www.nber.org/papers/w24877)
- Han, Kang & Ryu find crypto time-series momentum evidence strong but cross-sectional evidence weak. Other work reports severe tail risk, for example a momentum-strategy drawdown of about −255% in Dec 2020. Results vary with sample and frequency: monthly 2014-2018 data showed no momentum, while weekly 2014-2020 data showed large payoffs. — [AUT ACFR paper](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf); [Springer FMPM 2025](https://link.springer.com/article/10.1007/s11408-025-00474-9)

**Volatility scaling (works as an overlay on any strategy)**
- Moreira & Muir scale returns by the inverse of the previous month's realised variance. Market alpha is 4.9% (published), and factor Sharpe ratios rise 50-100% in the working paper. — [NBER w22208](https://www.nber.org/papers/w22208). Details and critiques are in Section 4.

**Earnings-based (post-earnings-announcement drift, PEAD)**
- Martineau (*Critical Finance Review* 2022): for large stocks, PEAD has been "non-existent since 2006", and it disappeared later for microcaps. — [Now Publishers CFR-0122](https://nowpublishers.com/article/Details/CFR-0122)
- Disputed: two papers accepted in 2025 (including Dickerson, Julliard & Mueller) say PEAD is "alive and well". Subrahmanyam (2025 WP) attributes the disagreement to research design. — [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again)
- Zhao (2022) finds PEAD's magnitude has declined significantly over four decades and has "perhaps even disappeared". — [Columbia CEASA PDF](https://business.columbia.edu/sites/default/files-efs/imce-uploads/CEASA/Events%20Page/PEAD_Declined_over_time.pdf)

**Free and cheap data sources**
- **SEC EDGAR APIs (data.sec.gov):** submissions, companyfacts (all XBRL facts per company), companyconcept and frames (one concept across all filers for a period). **No API key.** Submissions update in real time (typically under 1 second) and XBRL APIs typically under 1 minute. Bulk `companyfacts.zip` and `submissions.zip` are rebuilt nightly at about 3:00 a.m. ET. No CORS support, so calls must come from a server (a Worker is fine). — [SEC EDGAR API page](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- **SEC fair access:** at most 10 requests per second per user across all machines. A User-Agent with company name and contact email must be declared, and the SEC may block IPs that exceed this. — [SEC Developer Resources](https://www.sec.gov/developer); [SEC Accessing EDGAR Data](https://www.sec.gov/os/accessing-edgar-data)
- **Coinbase Exchange candles:** at most 300 candles per request. Granularities are 60, 300, 900, 3600, 21600 and 86400 seconds, so one hourly request covers 300 hours, about 12.5 days. — [Coinbase CDP docs](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles)
- **Finnhub free tier:** 60 API calls/minute. One listing shows "4 quarters EPS Surprises" on the free plan. The free tier is described as US-only and for personal, non-commercial use, so a monetised site needs a paid plan. — [Finnhub pricing](https://finnhub.io/pricing); [NexusFi listing](https://nexusfi.com/d/data-providers/finnhub/)
- **Other earnings sources:** Financial Modeling Prep (earnings calendar; its surprises endpoint is marked legacy; limited free plan), Benzinga (API key, paid), API Ninjas (history back to 2000), and Apify scrapers of Nasdaq/Yahoo/TradingView calendars (from about $50 per 1,000 records; terms compliance unclear). — [FMP docs](https://site.financialmodelingprep.com/developer/docs/earnings-surprises-api); [Apify Nasdaq earnings actor](https://apify.com/nexgendata/earnings-calendar); [API Ninjas](https://api-ninjas.com/apis/earningscalendar)

### Inferences
Strategy families that fit iMoneyPilot's existing data (daily US bars, hourly crypto bars). Each can be parameterised into many "bots":

| Family | Data needed | Typical parameters to vary (to make many variants) | Evidence status |
|---|---|---|---|
| Cross-sectional momentum rank (e.g. 12-1 month return, top-N) | Daily closes for a universe (survivorship-aware) | lookback 3/6/12 mo, skip-month, top N, rebalance weekly/monthly | Classic and documented; decays (McLean-Pontiff) |
| Time-series trend filter (price > N-day MA; MA crossover) | Daily closes | 50/100/200-day, crossover pairs, ETF-only vs stocks | Documented (TSMOM); also as a "risk-on" market filter |
| Breakout (N-day high, Donchian) | Daily high/low/close | 20/55/100-day, ATR stop multiple | Not sourced in this session (gap); trend-following relative |
| Short-term mean reversion (e.g. RSI(2), 5-day losers in an uptrend) | Daily OHLC | oversold threshold, holding days, trend gate | Not sourced in this session (gap); high turnover makes it cost-sensitive |
| Volatility targeting overlay | Daily returns (20-60 day realised vol) | target vol, lookback | Documented but contested (Section 4) |
| Crypto TSMOM on BTC/ETH/SOL | Hourly bars aggregated to daily/weekly | 1-4 week lookback, vol scaling | Documented daily/weekly; crash risk |
| Earnings (PEAD / revenue-growth from XBRL) | Earnings dates + actuals (EDGAR) + consensus (Finnhub/FMP) | surprise threshold, holding window | Contested for large caps; data-light for free tiers |
| Fundamentals screens (quality, accruals, growth) from XBRL | EDGAR companyfacts/frames | metric, rank cut-off | Feasible with free data; evidence not reviewed here |

- Without consensus estimates, an earnings signal can use EDGAR-only "standardised unexpected earnings" (year-on-year change in quarterly EPS divided by its volatility). That is fully free and deterministic. Bots should key off the filing timestamp (submissions API) to avoid look-ahead.
- The 10 req/s SEC cap and 50/10,000 subrequest limits (Section 3) mean the Worker should pull the nightly bulk ZIP, or a narrow per-CIK list, rather than crawling all filers each run.

### Gaps
- I found no authoritative source on Nasdaq's terms of use for the free daily-bar endpoint the site already uses (api.nasdaq.com). This matters if the site becomes commercial.
- I did not check Alpha Vantage free-tier limits, or whether Finnhub's earnings *calendar* is free-tier.
- I found no fresh (2024-2026) cost-inclusive evidence for breakout and short-term mean-reversion rules.
- I did not get Coinbase's official public rate limit for the candles endpoint.

---

## 3. Running costs: Cloudflare Workers/D1 vs LLM runs, and how to structure "100 bots"

### Takeaway
On Cloudflare's $5/month Workers Paid plan, 100 code-based strategy variants run as one daily (and one hourly crypto) cron job cost effectively $5/month, and D1 usage stays well inside included quotas. The free plan is too tight (10 ms CPU, 50 subrequests, 5 cron triggers). By contrast, 100 LLM bots at today's $0.50-1.50 per run would cost about $1,000-4,500/month, roughly equal to or several times the £1,000/month profit target. The right structure is about 100 parameterised code variants feeding a central ranker, plus 2-5 LLM bots that verify or explain only the top 10-20 candidates via single API calls (optionally batched).

### Cited Findings
**Cloudflare Workers pricing and limits**
- **Free plan:** 100,000 requests/day; 10 ms CPU per invocation (HTTP and Cron); 5 Cron Triggers per account; 50 subrequests per invocation. — [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/); [Workers limits](https://developers.cloudflare.com/workers/platform/limits/)
- **Paid plan:** $5/month minimum. Includes 10 million requests/month (then $0.30 per million) and 30 million CPU-ms/month (then $0.02 per million CPU-ms). — [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)
- **Paid Cron limits:** CPU per Cron invocation is 5 min (default 30 s) for intervals under 1 hour, and **15 min for intervals of 1 hour or more**. Wall time per Cron is 15 min. Up to 1,000 Cron Triggers per account. 10,000 subrequests per invocation (up to 10M). 128 MB memory per isolate. — [Workers limits](https://developers.cloudflare.com/workers/platform/limits/)

**D1 pricing and limits**
- **Free:** 5M rows read/day, 100k rows written/day, 5 GB total storage, 10 databases, 500 MB max per database, 50 queries per Worker invocation. — [Workers pricing (D1 section)](https://developers.cloudflare.com/workers/platform/pricing/); [D1 limits](https://developers.cloudflare.com/d1/platform/limits/)
- **Paid:** first 25 billion rows read/month included, then $0.001 per million. First 50 million rows written/month included, then $1.00 per million. 5 GB included, then $0.75 per GB-month. 10 GB max per database. 1,000 queries per Worker invocation. 30-day Time Travel. No egress charges. — [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/); [D1 limits](https://developers.cloudflare.com/d1/platform/limits/)
- **Both plans:** max SQL statement 100 KB, max 100 bound parameters per query, 2 MB max row, 30 s max query duration. — [D1 limits](https://developers.cloudflare.com/d1/platform/limits/)

**LLM API prices (Anthropic first-party API, as cached 3 Nov 2026)**
- Claude Opus 5.5: $4 input / $20 output per million tokens. Claude Sonnet 5.5: $2 / $10. Claude Haiku 5.5: $0.10 / $0.50 (prompts up to 100K tokens; $0.50/$2.50 beyond). Older Claude Haiku 4.5: $1 / $5. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing) (figures from Anthropic's claude-api reference table cached 2026-11-03)
- Message Batches API runs asynchronously at 50% of standard cost. Prompt-cache reads cost about 0.05× input on Opus 5.5 and Sonnet 5.5 ($0.20 and $0.10 per million). Cache writes cost 1.25× (5-minute TTL) or 2× (1-hour TTL). — [Anthropic batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing); [Anthropic prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

### Inferences
**Cost arithmetic (my calculations):**
- **Code bots on Workers Paid.** Load about 500 symbols × about 300 daily bars (≈150k rows) once per run, held in memory (≈500×300×6 fields×8 bytes ≈ 7 MB, well under 128 MB). Then evaluate all 100 variants against the in-memory arrays. That is about 150k D1 rows read per daily run (≈3.3M/month over 22 runs) against 25 billion included. Writes are about 500 new bars plus 100 bots × ~20 signals ≈ 2,500 rows/day, against 50M/month included. CPU for this is seconds, against 30M CPU-ms included. **Net: about $5/month.** Running 100 bots as 100 separate D1 queries per symbol would hit the 1,000-queries-per-invocation limit, so use batched reads and in-memory evaluation.
- **Why the free plan fails:** 10 ms CPU cannot rank 500 symbols × 100 variants, 50 subrequests cannot refresh 500 tickers from Nasdaq, and 5 cron triggers is too few for daily plus hourly plus earnings jobs.
- **100 LLM bots at today's rates:** $0.50-1.50 × 100 × 21 trading days ≈ $1,050-3,150/month, or $1,500-4,500/month if crypto bots run daily. **That is the same order as, or larger than, the entire £1k/month target.** It also creates 100 correlated, hard-to-audit opinions.
- **Hybrid design:** 20 candidates/day, each verified by one Sonnet 5.5 call with about 30k input tokens (filing excerpts, recent headlines, price stats) and 2k output ≈ $0.08 per candidate ≈ $1.60/day ≈ $34/month, or about $17 with Batch. The same on Haiku 5.5 ≈ $0.004 per candidate ≈ $0.08/day. The current $0.50-1.50 per run comes from multi-turn agentic sessions with tool use and web browsing. A single structured API call with pre-fetched context is 10-100× cheaper. Web-search tool fees and agent-session runtime would come on top; I did not research their price.

**Suggested "100 bots" structure (design inference):**
1. **Strategy registry table** (`strategies`: id, family, params JSON, universe, rebalance freq, enabled, created_at). A "bot" is a row, not a process. 100 bots means about 8 families × about 12 parameter sets each.
2. **One cron job per data cadence.** Examples: US daily after Nasdaq data lands (e.g. 22:30 UK), crypto hourly, an EDGAR/earnings sweep nightly after the 3 a.m. ET bulk rebuild. Each run loads data once and loops through the enabled strategies, writing `signals` rows (strategy_id, symbol, date, score, side, suggested stop).
3. **Central ranker / meta-model job** (Section 4) turns signals into a single target portfolio, applies risk limits, and writes `orders_paper` and `positions`.
4. **LLM layer (2-5 bots):** (a) a "verifier" that reads the latest 8-K/10-Q and news for each top candidate and returns structured JSON (veto yes/no, red flags, confidence); (b) an "explainer" that writes the human-readable rationale shown on the site; (c) optionally 1-2 genuinely text-driven discovery bots (e.g. new contract awards or 8-K items), with outputs fed into the ranker like any other signal. Log the prompt, model and timestamp so results can be audited forward.
5. **Track each bot's paper P&L separately** (even if never traded in the combined book) so bots can be promoted or demoted by out-of-sample record, not backtest.

### Gaps
- Cloudflare's per-Worker cron cap was not stated (the account cap is 1,000 on Paid). I did not research Workflows or Queues pricing for fan-out.
- Anthropic web-search tool pricing and Managed Agents or Claude Code session runtime costs were not researched, so the $0.50-1.50 per run figure was not decomposed.
- Data-volume assumptions (500 symbols, 20 candidates) are illustrative, not measured.

---

## 4. Combining many signals into one £10k portfolio

### Takeaway
Use a central ranking (meta-model) step: normalise each bot's scores (rank, then Gaussianise), weight bots by out-of-sample contribution, and build one portfolio. Size positions by inverse volatility or ATR, apply a portfolio-level volatility target, and cluster correlated holdings and bots so that 30 momentum variants buying the same AI-semiconductor theme count as one bet. Volatility targeting reliably cuts tail risk and volatility of volatility. Its Sharpe-ratio benefit is real for equities and other risk assets but contested out of sample. Simple, robust weighting (1/N, inverse-vol, HRP) tends to beat fancy optimisation out of sample.

### Cited Findings
**Volatility-managed portfolios**
- Moreira & Muir, "Volatility-Managed Portfolios", *Journal of Finance* 72(4):1611-1644 (2017). Scaling monthly returns by the inverse of the previous month's realised variance gives a market-portfolio alpha of 4.9% and raises the buy-and-hold Sharpe by about 25%. The working paper reports factor Sharpe gains of 50-100% (market, value, momentum, profitability, ROE, investment, BAB, FX carry). — [NBER w22208](https://www.nber.org/papers/w22208)
- Critique: Cederburg et al. (*JFE* 2020). Volatility scaling raised Sharpe for only 5 of 9 equity factors. Across 103 equity portfolios, managed versions won 53 times and lost 50. The spanning-regression alphas are "not implementable in real time." — [Univ. of Arizona record](https://experts.arizona.edu/en/publications/on-the-performance-of-volatility-managed-portfolios/)

**Volatility targeting**
- Harvey, Hoyle, Korgaonkar, Rattray, Sargaison & Van Hemert, "The Impact of Volatility Targeting", *Journal of Portfolio Management* 45(1):14-33 (2018). Studied 60+ assets with daily data from as early as 1926 to 2017, using a 10% vol target. For US equities, volatility of volatility fell from 4.6% to 1.8%. Targeting "consistently reduces the likelihood of extreme returns". Sharpe ratios improved for risk assets (equities, credit) but changed negligibly for bonds, FX and commodities. The mechanism is the leverage effect, which means vol scaling adds some momentum. — [Duke PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf); [Alpha Architect summary](https://alphaarchitect.com/2019/05/volatility-targeting-improves-risk-adjusted-returns/)
- Critique: Bongaerts, Kang & van Dijk (2020) say the study has look-ahead bias from an ex-post scaling factor. Their implementable version did not consistently improve risk-adjusted returns in international equities. — [Quantpedia summary](https://quantpedia.com/Blog/Details/the-impact-of-volatility-targeting-on-equities-bonds-commodities-and-currencies?a=6080)

**Risk-based weighting and clustering**
- López de Prado, "Building Diversified Portfolios that Outperform Out-of-Sample" (Hierarchical Risk Parity, *JPM* 2016). It uses hierarchical clustering of the correlation matrix to fix the instability, concentration and poor out-of-sample performance of quadratic optimisers. It reports lower out-of-sample variance than CLA, even though CLA targets minimum variance, and less risky portfolios than traditional risk parity. — [SSRN 2708678](https://papers.ssrn.com/abstract=2708678)
- Naive 1/N portfolios have been shown to beat mean-variance and risk-based optimisation out of sample (DeMiguel et al. 2009, cited as the motivation for HRP). — [Wikipedia: HRP](https://en.wikipedia.org/wiki/Hierarchical_Risk_Parity)

**Meta-model ensembling (Numerai)**
- Numerai combines only *staked* predictions into a stake-weighted "Meta Model" that the hedge fund trades. Payouts and burns gradually re-weight contributors, "just like the weights of a neural network". — [Numerai docs](https://docs.numer.ai/)
- In Numerai Signals, each submission is rank-cleaned, missing values are filled at 0.5, and the result is Gaussianised before a stake-weighted average. Models are scored on correlation with the target (CORR) and Meta Model Contribution (MMC), meaning how much they add beyond the ensemble. — [Numerai Signals scoring definitions](https://docs.numer.ai/numerai-signals/scoring/definitions)
- Numerai claimed in July 2025 that the stake-weighted meta model outperformed every individual model over the prior year. This is a company claim. — [CryptoSlate press release](https://cryptoslate.com/press-releases/numerai-announces-1m-strategic-buyback-of-nmr/)

### Inferences
**Pipeline proposal (design, not sourced):**
1. **Normalise:** for each bot each day, convert raw scores to cross-sectional ranks, then to Gaussian z-scores (Numerai-style). Missing means neutral.
2. **Weight bots by forward (paper) performance:** start equal-weighted. After a minimum record (e.g. 60 trading days), weight by a shrunk estimate of each bot's contribution, analogous to MMC (does adding the bot improve the combined score's realised correlation with next-period returns?). Cap any bot at 10-15% of total weight. This is the iMoneyPilot equivalent of stake-weighting.
3. **De-duplicate correlated bots:** cluster bots by the correlation of their score vectors or paper P&L (hierarchical clustering as in HRP). Give each *cluster* a risk budget, then split it within the cluster. This stops 30 momentum variants from becoming 30 votes for the same stocks.
4. **Combined score → candidate list → LLM verifier veto → portfolio construction.**
5. **Position sizing:** weight ∝ 1/σ (20-60 day realised vol) or 1/ATR. Then scale the whole book to a target annualised volatility (e.g. 10-12%, matching Harvey et al.'s 10% test target), capped at 100% gross (no leverage). Re-estimate weekly, not daily, to limit turnover.
6. **Concentration limits for £10k (suggested):** 8-15 positions; max 10-15% per single stock; max 25-30% per GICS sector or theme cluster; crypto sleeve capped (e.g. ≤10-20%) and sized by its own volatility; minimum ticket of about £300-500 so that fixed fees (HL £6.95, IBKR's $1 minimum) don't dominate.
7. **Turnover control:** rebalance on a schedule (weekly or monthly for equities). Only trade when target weight differs from current weight by more than a band (e.g. ≥2-3 percentage points or 20% relative). Add a cost-aware penalty: expected alpha must exceed round-trip cost (Section 5) by a margin. Hold a position until its rank falls below an exit threshold that is lower than the entry threshold (hysteresis).
- Given Cederburg and Bongaerts, treat volatility scaling mainly as *risk control* (fewer extreme months), not as a source of extra return.

### Gaps
- The Maillard, Roncalli & Teiletche (2010) equal-risk-contribution paper is a standard citation, but it was not retrieved or verified in this session.
- I found no studies specifically on ensembling many retail-scale technical bots, or optimal turnover bands for small accounts.
- The Numerai track-record claim is unaudited.

---

## 5. UK investor costs for US shares and ETFs (2025-2026)

### Takeaway
For a UK investor, the FX conversion fee is the main cost of US shares; commissions are mostly zero. FX ranges from about 0.03-0.15% per conversion (IBKR, Lightyear, Robinhood UK, Trading 212) to 0.59-0.99% (Freetrade paid and free tiers, HL), and 0.75% at eToro. HL also adds £6.95 per online deal. FX is paid on both buy and sell, so round trips cost 0.2-0.3% at the cheapest brokers versus 2-3%+ at the expensive ones. No UK stamp duty applies to US shares bought outside the UK. A W-8BEN cuts US dividend withholding to 15%, which is not reclaimable inside an ISA. Most US-listed ETFs cannot be bought by UK retail investors because they lack a PRIIPs KID, so the paper portfolio's "real-money mirror" needs UCITS equivalents. CGT: £3,000 annual exemption, 18%/24% rates (2026-27).

### Cited Findings
**Broker FX and commission (US shares)**
- Comparison table "verified June 2026" (page last updated 6 Sept 2026), FX fee on US shares (cost on £1,000):
  - Lightyear 0.10% (no commission since Mar 2026) → £1.00
  - Robinhood UK 0.10%, or 0.30% from Fri 17:00 to Sun 17:00 ET → £1.00 (£3.00 at weekends)
  - Trading 212 0.15%, no commission → £1.50
  - Freetrade Plus 0.39% (plan £9.99/mo annual or £11.99 monthly) → £3.90
  - Freetrade Standard 0.59% (£4.99/mo annual or £5.99 monthly) → £5.90
  - Freetrade Basic 0.99% (£0) → £9.90
  - Hargreaves Lansdown 0.99% on the first £10,000 (tiered), plus £6.95 online dealing charge, plus 0.35%/yr holding charge (capped) → £16.85 before holding charge

  — [CoolCuration, 2026](https://coolcuration.com/cheapest-investment-app-uk-fx-fees-compared)
- Freetrade's own pricing confirms FX of 0.99% (Basic), 0.59% (Standard) and 0.39% (Plus). — [Freetrade pricing](https://freetrade.io/pricing)
- **Interactive Brokers (IBKR Pro):** fixed US$0.005/share, minimum US$1.00 per order, maximum 1% of trade value. Tiered from US$0.0035/share, minimum US$0.35. IBKR's UK comparison assumes an auto-FX conversion charge of 0.03%. — [IBKR stock commissions](https://investors.interactivebrokers.com/en/pricing/commissions-stocks.php); [IBKR UK US-stock costs page](https://www.interactivebrokers.co.uk/en/trading/us-stock-trading-costs-for-uk-and-eu.php)
- **IG:** 0.49% FX (a discretionary reduced rate until 4 Sept 2026); one source gives 0.75% standard. **interactive investor:** 0.75% (Core); Plus 0.75% on the first £50k then 0.25%; Premium 0.25% (Oct 2026 analysis). — [IG comparison](https://ig.com/uk/investments/share-dealing/comparison); [Campaign for a Million, Oct 2026](https://www.campaignforamillion.com/post/interactive-investor-vs-interactive-brokers-2026-what-fx-fees-really-cost-you-on-us-shares)
- **eToro:** 0.75% conversion between the GBP account and USD for UK/Europe. A $1 or $2 commission "may apply" when opening and closing stock positions, depending on country and exchange (eToro's pages are inconsistent; older reviews quote 1.5-3% conversion). — [eToro conversion fees](https://etoro.com/trading/fees/conversion); [eToro fees](https://etoro.com/trading/fees); [Wise review (older)](https://wise.com/gb/blog/etoro-review)
- **Revolut:** free-trade allowance per month of Standard 1, Plus 3, Premium 5, Metal/Ultra 10. Beyond that, 0.25% or £1 (whichever is higher), or 0.12% on Ultra. UK custody fees were removed in Feb 2024. FX "varies depending on your plan"; Finder lists 1% outside weekday fair-usage, which may be out of date. — [Revolut fee disclosure](https://cdn.revolut.com/terms_and_conditions/pdf/fee_disclosure_trading_55470ed6_1.0.1_1761695610_en.pdf); [StockBrokers.com review](https://www.stockbrokers.com/uk/review/revolut); [Revolut custody-fee blog](https://www.revolut.com/blog/post/custody-fee-removal-uk/); [Finder](https://www.finder.com/uk/share-trading/share-trading-reviews/revolut-trading)
- HL requires a W-8BEN before you can buy US shares, renewable every 3 years. The FX charge is added on top of standard dealing commission. — [HL overseas share dealing help](https://www.hl.co.uk/help/dealing/overseas-share-dealing)

**Tax and wrappers**
- **Stamp duty/SDRT:** usually 0.5% on UK share purchases, but "You do not normally have to pay Stamp Duty or SDRT if you buy foreign shares outside the UK". The exception is a foreign company with a UK share register. — [GOV.UK: Tax when you buy shares](https://www.gov.uk/tax-buy-shares)
- **W-8BEN / withholding:** the US-UK treaty cuts withholding on qualifying US dividends from 30% to 15%. The form is valid for 3 years. — [Fidelity UK](https://fidelity.co.uk/international-shares/w-8ben-form)
- **ISAs:** AJ Bell's table shows 15% withholding in its Stocks & Shares ISA. Several sources say ISAs, unlike SIPPs, are not exempt from US withholding, and the 15% cannot be reclaimed because there is no UK tax to offset it against. — [AJ Bell: Tax on US shares](https://www.ajbell.co.uk/news/tax-us-shares); [UK Tax Drag](https://uktaxdrag.co.uk/how-to-claim-foreign-withholding-tax-on-us-etfs.html)
- US shares can be bought within a UK Stocks & Shares ISA at mainstream platforms. — [interactive investor guide](https://ii.co.uk/ii-accounts/isa/guides/buying-us-shares-in-uk-isa)
- **CGT:** annual exempt amount £3,000 for individuals. Gains from 6 April 2026 are taxed at 18% (within the basic-rate band) or 24% (above it, and for higher/additional-rate taxpayers). — [GOV.UK CGT allowances](https://www.gov.uk/capital-gains-tax/allowances); [GOV.UK CGT rates](https://www.gov.uk/capital-gains-tax/rates)

**US-listed ETFs and PRIIPs/KID**
- US-listed ETFs generally don't produce KIDs, so UK and EEA retail clients may not buy them. Workarounds are the UCITS versions run by the same issuers through European entities (which have KIDs), or CFDs. — [IBKR PRIIPs FAQ](https://www.interactivebrokers.com/support/faq/content/priips-overview-1117389637)
- The FCA finalised the Consumer Composite Investments (CCI) regime in PS25/20 on 8 Dec 2025. It replaces the PRIIPs KID and UCITS KIID with "CCI Product Summaries", and firms must transition by June 2027. — [FCA PS25/20](https://www.fca.org.uk/publication/policy/ps25-20.pdf); [CMS summary](https://cms.law/en/gbr/legal-updates/fca-finalises-ccis-regime)

**Bid-ask spreads**
- MSFT and AAPL spreads are around 1 basis point, and spreads widen as value traded falls. — [Nasdaq article](https://www.nasdaq.com/articles/sampling-sp-500-minimize-spreads)
- Nasdaq Nordic, Jan 2022: large-cap spreads averaged about 9.1 bp versus about 84.3 bp for small caps, more than 9× wider. — [Swedish House of Finance, Oct 2023](https://hhs.se/en/houseoffinance/outreach/news--press/news/2023/the-retail-investment-boom-and-the-cost-of-trading-small-stocks)
- SEC (2013 data): US small caps under $1bn were "much less liquid" than $1-5bn stocks. — [SEC small-cap liquidity study](https://www.sec.gov/marketstructure/research/small_cap_liquidity.pdf)

### Inferences
**Round-trip cost on a £1,000 US-share position** (FX both ways plus fixed fees; excludes spread). My arithmetic from the figures above:

| Broker profile | One-way | Round trip | £ per round trip |
|---|---|---|---|
| IBKR (0.03% FX + $1 minimum commission each way) | ~0.1% | ~0.2% | ~£2 |
| Lightyear 0.10% | 0.10% | 0.20% | £2 |
| Trading 212 0.15% | 0.15% | 0.30% | £3 |
| Freetrade Plus 0.39% | 0.39% | 0.78% | £7.80 (+plan fee) |
| eToro 0.75% (+ possible $1-2) | 0.75%+ | 1.5%+ | £15+ |
| Freetrade Basic 0.99% | 0.99% | 1.98% | £19.80 |
| HL (0.99% + £6.95) | 1.69% | 3.37% | £33.70 |

- **Turnover matters more than fee level at the bad end.** One full portfolio turnover per month (£10k bought and sold) costs about £30/month at Trading 212, about £200 at Freetrade Basic, and about £340 at HL. Weekly full turnover multiplies that by about 4: about £120 at Trading 212 and about £790 at Freetrade Basic. At Freetrade Basic, weekly full turnover would consume about 80% of the £1k target before any spread.
- **Recommendation for the simulator:** give users a "broker profile" setting (default: a low-cost profile such as Trading 212 at 0.15% FX each way) and charge simulated FX plus a spread model. For example, about 1-5 bp for mega caps and ETFs, and 10-50+ bp for small caps; the latter is extrapolated from the Nordic and SEC evidence, not measured for the US in 2026. That keeps the paper results honest.
- **ETF universe:** the paper bots can still *signal* on US ETFs (SPY, QQQ and the like), since the price data is free and good. But the "mirror" portfolio shown to UK users should map each one to a UCITS equivalent (e.g. a London-listed S&P 500 UCITS ETF), or flag it as not buyable by UK retail.
- **Tax framing on the site:** inside an ISA there is no UK CGT or dividend tax, but the 15% US withholding is a final cost. Outside an ISA, gains above £3,000 are taxed at 18%/24%. On a 10%/month target (≈£12k/year), most of the gain would be taxable in a general account. That gives a strong reason to model "ISA mode". (The ISA CGT exemption is standard UK practice but was not re-verified in this session.)

### Gaps
- HL's current FX tier table above £10k could not be fetched (page blocked). I could not confirm IBKR UK's FX commission minimum (for example any $2 minimum).
- Trading 212's and Revolut's official FX pages could not be fetched (403); the Trading 212 figure rests on a June 2026-verified comparison table.
- I did not confirm from an HMRC source whether NYSE/Nasdaq count as "recognised stock exchanges" for ISA purposes (mainstream platforms' ISA guides imply yes).
- I found no 2024-2026 US study of bid-ask spreads by market-cap bucket.
- I did not confirm from GOV.UK that the 18%/24% rates applied for all of 2025-26 (recalled: they changed on 30 Oct 2024; not verified this session).

---

## 6. Crypto costs on Coinbase for a UK investor, and FCA rules

### Takeaway
Coinbase "Simple" trades carry a built-in spread (estimates are about 0.5-1%) plus fees. Coinbase Advanced has no spread but charges maker/taker fees that start at 0.40%/0.60% for under $10k monthly volume, per multiple secondary sources. So an hourly crypto bot that trades often loses about 1.2% per round trip at taker rates. UK crypto is still regulated mainly through financial-promotion and AML rules until the new FCA regime starts on 25 Oct 2027. Retail crypto derivatives remain banned, so leveraged perp strategies like Alpha Arena's cannot be mirrored by UK retail. Retail crypto ETNs have been allowed since 8 Oct 2025.

### Cited Findings
**Coinbase fees**
- Simple buy/sell/convert includes a spread in the price. Advanced has no spread (you trade against the order book) and charges maker/taker fees with no subscription. The fee tier is recalculated hourly on 30-day volume, and pricing is shown on the order preview. — [Coinbase pricing & fees disclosures](https://help.coinbase.com/en/coinbase/getting-started/getting-started-with-coinbase/pricing-and-fees); [Coinbase Advanced fees](https://help.coinbase.com/en/coinbase/trading-and-funding/advanced-trade/advanced-trade-fees)
- Entry tier for Advanced (under $10k monthly volume): 0.40% maker / 0.60% taker, per several reviews. Simple-interface spread is estimated at about 0.5% to about 1%. One review gives 1.49% all-in plus about 0.50% spread for some Simple purchases. — [Finder UK Coinbase review](https://www.finder.com/uk/cryptocurrency/exchanges/coinbase-exchange-review); [BrokerChooser Coinbase fees](https://brokerchooser.com/broker-reviews/coinbase-review/coinbase-fees)
- Coinbase One's zero-fee benefit excludes Coinbase Advanced and a separate 1% simple limit-order fee (per a UK guide). — [The Investors Centre](https://www.theinvestorscentre.co.uk/crypto/crypto-platforms-with-the-lowest-fees)
- A UK guide dated 27 Aug 2026: Coinbase says "fees and any spread may vary and are shown in the trade preview". CB Payments Ltd is FCA-authorised for arranging deals in securities (the US-stock service, not crypto). The FCA warns crypto investors "should be prepared to lose all the money they invest", with no FSCS cover. — [CryptoDaily UK guide](https://cryptodaily.co.uk/2026/08/coinbase-uk-guide-crypto-advanced-trading-stocks)

**FCA rules**
- Until the new regime commences, FCA oversight of crypto is limited to financial promotions and anti-money-laundering. The FSMA 2000 (Cryptoassets) Regulations 2026 were made on 4 Feb 2026. Final FCA policy statements were published around 25-30 June 2026, the authorisation gateway opened 30 Sept 2026, and **commencement is 25 Oct 2027**. — [FCA cryptoasset regime overview](https://www.fca.org.uk/publications/policy-statements/cryptoasset-regime); [legislation.gov.uk SI 2026/102](https://www.legislation.gov.uk/uksi/2026/102/data.htm); [DLA Piper, July 2026](https://www.dlapiper.com/en/insights/publications/2026/07/uk-cryptoassets-and-digital-markets-developments-fca-publishes-final-rules-on-cryptoassets)
- Since 8 Oct 2025, UK retail can buy crypto ETNs that are on the FCA Official List and admitted to trading on a UK Recognised Investment Exchange. They have no FSCS cover. **The retail ban on crypto derivatives (CFDs, futures) remains.** Firms must run appropriateness tests and client categorisation, offer cooling-off periods and give risk warnings, with no investment incentives. — [FCA press release](https://www.fca.org.uk/news/press-releases/fca-opens-retail-access-crypto-etns); [FCA statement for firms](https://www.fca.org.uk/news/statements/information-firms-offer-crypto-exchange-traded-notes); [Finance Magnates](https://www.financemagnates.com/cryptocurrency/uks-fca-requires-cooling-off-periods-and-risk-warnings-as-crypto-etns-resume/)
- A 24-hour cooling-off period for first-time crypto investors is reported under the existing financial-promotions regime and continues under the new framework (investor guide; not verified against FCA text). — [IG: UK new FCA crypto rules 2026](https://www.ig.com/uk/trading-strategies/uk-new-fca-crypto-rules-2026-what-investors-need-to-know-260706)
- CGT applies to gains generally at 18%/24% from 6 April 2026, with the £3,000 exemption. — [GOV.UK CGT rates](https://www.gov.uk/capital-gains-tax/rates)

### Inferences
- **Cost model for the crypto sleeve:** use Advanced taker 0.60% per side (1.2% round trip) as the default, or Simple about 1-2% per side for a "beginner" profile. For example, a £2,000 crypto sleeve doing 4 round trips/month at taker rates costs about £96/month, nearly 5% of the sleeve per month. Hourly-bar strategies should be gated to trade rarely (e.g. daily or weekly decisions on hourly data, with wide hysteresis bands).
- **Do not simulate leverage or perps for the UK-mirror portfolio.** Alpha Arena's crypto results used leveraged perpetuals, which UK retail cannot legally access via FCA-regulated channels.
- The site should carry FCA-style risk warnings on crypto signals, and should avoid anything that looks like a crypto financial promotion or an incentive to invest. This is a compliance inference; get legal advice.

### Gaps
- Coinbase's official UK fee page was blocked (403), so the 0.40%/0.60% entry tier is from secondary sources. One secondary source claimed Coinbase cut UK/EU entry rates to 0.25% maker / 0.50% taker on 16 Sept 2026; I could not verify this against Coinbase and it should be checked.
- Coinbase GBP deposit and withdrawal fees and Coinbase's UK FCA registration details were not confirmed.
- I did not confirm the exact FCA text for the 24-hour cooling-off rule.

---

## 7. Risk controls for a paper portfolio meant to mirror a real one

### Takeaway
I found no single authoritative source that prescribes retail risk limits. The cited evidence supports (a) volatility-based sizing and targeting to cut tail events, (b) modelling costs and spreads explicitly, since benchmarks that skip them overstate results, and (c) not letting LLMs trade unsupervised. A sensible rulebook for £10k: risk about 0.5-1% of equity per trade via ATR stops, cap positions, sectors and crypto, add daily, weekly and drawdown circuit-breakers, and keep automatic kill switches for data and model failures.

### Cited Findings
- Volatility targeting "consistently reduces the likelihood of extreme returns" across 60+ assets and cuts volatility of volatility (US equities 4.6% → 1.8%). — [Harvey et al. 2018, Duke PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf)
- LLM agents' max drawdowns in StockBench were −11% to −15% over 4 months on blue-chip DJIA names without costs. Rankings flipped across market regimes. — [StockBench v2](https://arxiv.org/html/2510.02209v2)
- LLM strategies become "overly aggressive in bear markets, incurring heavy losses". — [FINSABER, arXiv 2505.07078](https://arxiv.org/abs/2505.07078v5)
- Alpha Arena Season 1 losers lost about 31-63% in roughly 2-3 weeks on leveraged crypto perps. The founder said handing money to an LLM to trade on its own is not yet feasible. — [iWeaver](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results); [Forklog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)
- Crypto momentum strategies carry severe crash risk (a reported drawdown of about −255% for a long-short momentum strategy, Dec 2020). — [AUT ACFR paper](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)

### Inferences
**Suggested rulebook (design proposals, not sourced standards):**
- **Per-trade risk:** 0.5-1% of equity (£50-100 on £10k). Position size = risk £ ÷ stop distance. Example: stop at 2×ATR where ATR = 2.5% of price gives a 5% stop, so £100 ÷ 5% = £2,000 position. Then cap by the concentration limit.
- **Concentration:** max 10-15% per stock, 25-30% per sector or theme cluster, crypto sleeve ≤10-20% in total, BTC/ETH/SOL each sized by their own volatility. Max 8-15 open positions. Minimum ticket of about £300-500.
- **Portfolio volatility target:** about 10-12% annualised, no leverage (gross ≤100%), re-estimated weekly.
- **Circuit breakers:** daily loss −2% → no new entries that day. Weekly loss −4 to −5% → halve new position sizes for the next week. Peak-to-trough drawdown −10% → all new risk halved and a human review flag; −15 to −20% → strategy-level kill (bot goes to "shadow" mode and keeps paper-trading without affecting the combined book).
- **Bot-level kill switches:** auto-disable a bot if its rolling 60-day paper Sharpe is below 0, or its drawdown exceeds 2× its backtest max, or its signals overlap more than 80% with an existing cluster (redundant).
- **Operational kill switches:** halt if a data feed is stale (no new Nasdaq bar or Coinbase candle within the expected window), if prices jump more than X% without a corporate action (bad tick or split), if the LLM verifier returns malformed or failed output (then fall back to "no veto, no new trades"), or if cost assumptions change.
- **Event rules:** no new entries in the 1-2 days before an earnings date unless the bot is an earnings strategy (dates from EDGAR/Finnhub). Treat splits and dividends via adjusted prices.
- **Honesty controls for the "mirror":** simulate fills at next open or close (not the signal bar's close), apply broker-profile FX and spread, and apply the 15% withholding on dividends. Show net-of-cost and gross P&L side by side. Never backfill or edit paper trades after the fact (append-only ledger in D1, with Time Travel as backup).

### Gaps
- I found no academic or regulator source in this session that prescribes 0.5-1% per-trade risk or specific daily/weekly loss limits for retail accounts. These are common practitioner conventions, presented here as design inferences.
- I did not find evidence on how often retail "paper vs real" results diverge (slippage, partial fills) for US shares bought from the UK.
