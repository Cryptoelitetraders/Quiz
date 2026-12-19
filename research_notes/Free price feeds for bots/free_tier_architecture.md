# Free-tier architecture for a nightly stock-data job (as of December 2026)

Scope: a nightly job fetching daily bars for about 124 US stocks/ETFs for a paper-trading research site. History kept in Cloudflare D1, so only new days are fetched. Can a free, paced or combined design replace Tiingo Power (US$30/month)?

## 1. GitHub Actions limits for a ~3-hour paced job

### Takeaway
A 2.5–3 hour paced job fits GitHub's 6-hour job limit, and it costs nothing in a **public** repo. In a **private** free repo it would use up the roughly 2,000 included minutes in about two weeks. Scheduled runs are best-effort: they can start late or be dropped without any failure alert. The terms do not ban long jobs, but they do tie Actions use to the repository's software project.

### Cited Findings
- "Each job in a workflow can run for up to 6 hours of execution time." A workflow run can last up to 35 days in total, including waiting time — [GitHub Docs: Actions limits](https://docs.github.com/en/actions/reference/limits)
- Scheduled workflows "can be delayed during periods of high loads". The top of each hour is busy. "If the load is sufficiently high enough, some queued jobs may be dropped." The shortest interval is every 5 minutes. Schedules run only on the default branch — [GitHub Docs: events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- "In a public repository, scheduled workflows are automatically disabled when no repository activity has occurred in 60 days." — [GitHub Docs: events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- GitHub Free private repos get **US$12 of included compute per month**. At $0.006/min (Linux 2-core x64) that is about 2,000 minutes. Without a payment method on file, usage stops once that is used up. Linux 1-core is $0.002/min. Standard GitHub-hosted runners in **public repos are free** and don't count against the allowance — [GitHub Docs: Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- In July 2026 a user reported a daily scheduled workflow on a new public repo running **8–14 hours late**, with one day dropped entirely. Moving the cron minute from :00 to :07 did not help. GitHub staff did not respond. The accepted answer's claim of a "new account low-priority queue" has no source — [GitHub Community #201738](https://github.com/orgs/community/discussions/201738)
- Community write-ups say a dropped scheduled run produces no failure notification. They suggest adding `workflow_dispatch`, avoiding minute :00, and monitoring from outside GitHub. These are anecdotal — [HackerNoon: cron job can disappear without failing](https://hackernoon.com/your-github-actions-cron-job-can-disappear-without-failing); [DEV: monitoring scheduled workflows](https://dev.to/vincentabolarin/how-to-monitor-github-actions-scheduled-workflows-2l5g)
- Actions terms: on GitHub-hosted runners, Actions may not be used for "any other activity unrelated to the production, testing, deployment, or publication of the software project" of the repo. Using Actions "as part of a serverless application", or in ways that burden servers disproportionately, is prohibited. The terms say nothing specific about long-running or idle (sleeping) jobs — [GitHub Additional Product Terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features)

### Inferences
- Minutes arithmetic: at ~150 billed minutes a night, 22 trading nights come to ~3,300 min/month. That is above the ~2,000-minute private allowance, so the job would stop mid-month with no card on file. A 1-core runner (~1/3 the cost, about 6,000 minutes' worth) or a public repo avoids this. Sleeping still counts as billed runner time.
- A nightly job that refreshes data for a site hosted from the repo arguably counts as "publication of the software project". But one job that mostly sleeps for 3 hours is a grey area under the "disproportionate burden"/"serverless" wording. Spreading the work over several short runs is safer than one long sleeping run.
- Because runs can slip by hours, the design has to be **idempotent and catch-up capable**: each run fetches every missing date per ticker, using D1 as the record. It must not assume that "yesterday" was fetched.
- If the job commits data back to the repo, that probably counts as activity for the 60-day rule. Not confirmed.

### Gaps
- GitHub publishes no statistics on schedule delays or drops. The reports above are anecdotal.
- I found no official statement on whether long `sleep` loops are acceptable.

## 2. Cloudflare Workers Cron Triggers (free) as the scheduler

### Takeaway
Cloudflare's free cron fits a "few tickers every 10 minutes" design well. Each invocation gets up to 15 minutes wall time and 50 subrequests, but only 10 ms of CPU. One cron expression such as `*/10` covers many runs a night, and the free plan allows 5 cron triggers.

### Cited Findings
- Workers Free: **10 ms CPU** per Cron Trigger invocation; **15 min wall-clock duration** for Cron Triggers; **50 subrequests per invocation**; **5 Cron Triggers per account**; **100,000 requests/day**, resetting at midnight UTC (Error 1027 when exceeded) — [Cloudflare Workers limits](https://developers.cloudflare.com/workers/platform/limits/)

### Inferences
- Example: `*/10 1-4 * * 2-6` (UTC) with 8 tickers per run is 48 requests/hour, under Tiingo's 50/hour. 124 tickers take 16 runs, about 2h40m. Each run makes 8 fetches plus D1 writes, well within 50 subrequests. Time spent waiting on network I/O does not count as CPU time, so 10 ms is enough for parsing a few small JSON responses. Heavy work, such as bot simulations over long histories, may exceed 10 ms and belongs elsewhere, for example GitHub Actions reading from D1.
- Cloudflare cron is generally more punctual than GitHub's, but I found no SLA or reliability data for it (see Gaps). The same idempotent "fetch whatever is missing" logic still applies.
- With a single whole-market request (see section 3), one cron invocation would do the whole nightly update.

### Gaps
- Whether D1 binding calls count toward the 50-subrequest limit on Free. Not confirmed in the docs I read.
- I found no published reliability data for Cloudflare free-plan cron execution.

## 3. Tiingo free plan: pacing, symbol cap, and a possible one-call alternative

### Takeaway
Pacing at about one request every 75 s is explicitly allowed: Tiingo limits only per hour, per day and per month, not per minute. 124 tickers is well under the 500 unique symbols/month cap. The important finding is that Tiingo's IEX endpoint returns **all tickers in one request**, and after the close its volume is consolidated. That could cut the nightly job to one request, though the data quality needs checking first.

### Cited Findings
- Starter (free): 50 requests/hour, 1,000/day, 500 unique symbols/month, 1 GB/month bandwidth. Power ($30/month): 10,000/hour, 100,000/day, 111,010 symbols, 40 GB. Both have 30+ years of price history and the same coverage. Power also adds 15+ years of fundamentals (vs 5) and more screener and portfolio slots — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- "We do not rate limit to minute or second, so you are free to make your requests as you desire." Hourly limits reset each hour; daily limits reset at midnight EST; bandwidth resets on the 1st of each month — [Tiingo API docs: overview](https://www.tiingo.com/documentation/general/overview)
- EOD endpoints are documented only per ticker (`/tiingo/daily/<ticker>/prices`, with startDate/endDate). US EOD prices are generally ready around 5:30 PM EST, with corrections until about 8 PM EST. Adjustments follow the CRSP method (splits and dividends) — [Tiingo EOD docs](https://www.tiingo.com/documentation/end-of-day)
- IEX endpoint: `https://api.tiingo.com/iex` with no ticker **returns all tickers**. Fields include `tngoLast`, `prevClose`, `open`, `high`, `low`, `volume`, `timestamp`. "Volume will be IEX Volume throughout the day", but after the official closing price arrives it reflects volume across all exchanges. `tngoLast`, `open`, `high` and `low` are calculated by Tiingo. Bid/ask and last-sale fields need an IEX entitlement — [Tiingo IEX docs](https://www.tiingo.com/documentation/iex)

### Inferences
- Since a startDate/endDate range is one request per ticker, the D1 design costs one request per ticker per night however many days are missing. Catch-up after a missed night is free.
- **Candidate "1-request" design:** after about 8 PM ET, call `/iex` once and store `tngoLast` (close after the official print), `open`, `high`, `low` and `volume` for the 124 tickers. Then use per-ticker EOD calls only for backfill and for re-pulling adjusted history after splits or dividends. That spends a handful of requests a night instead of 124. Risks:
  - Tiingo-calculated open/high/low may come from IEX trades only, so they may not equal consolidated OHLC. Unverified.
  - The values are unadjusted.
  - It is unclear whether one all-ticker call counts against the 500-symbol cap or the 1 GB bandwidth limit (the full-market payload is several MB; ~22 calls a month is probably fine).
  - It needs a one-off empirical check comparing it with `/tiingo/daily` closes.
- 124 tickers out of 500 leaves room for universe churn, but adding or swapping many tickers in one month could hit the cap.

### Gaps
- I found nothing on what Tiingo returns when a limit is exceeded, or whether limits are enforced strictly.
- Whether `/iex` OHLC matches consolidated daily OHLC, and how the all-tickers call is counted toward symbol and bandwidth limits.
- Tiingo's old KB article on free limits now returns 404, so I found no developer reports from 2025–2026 on free-tier reliability.

## 4. Combining free sources (terms and consistency)

### Takeaway
Massive (formerly Polygon) Stocks Basic is free and returns the whole US market's daily bars in **one grouped-daily call**, available from 8:15 PM ET. It works as a cross-check or backup, but its free terms are personal and non-commercial only. Mixing sources creates differences in adjustment and volume, so pick one primary source per field and use the other only as a fallback or validator.

### Cited Findings
- Massive grouped daily: `GET /v2/aggs/grouped/locale/us/market/stocks/{date}` returns OHLC, volume, VWAP and trade count for all US stocks in one request. `adjusted` defaults to true (split-adjusted). Stocks Basic is included with end-of-day recency and 2 years of history. The docs say "all U.S. stocks" and do not say explicitly whether ETFs are included — [Massive docs: Daily Market Summary](https://massive.com/docs/rest/stocks/aggregates/daily-market-summary)
- Basic: 5 requests/minute; HTTP 429 when exceeded. A day's grouped bars can be requested from **8:15 PM ET** that day; earlier requests get 403. From 7 Dec 2026 the grouped daily `t` timestamp is 8:00 PM ET, not 4:00 PM — [Massive KB](https://massive.com/knowledge-base/article/on-the-free-basic-plan-when-can-i-pull-the-previous-trading-days-data). A search-result summary said Basic does not include the current day until after midnight ET, which conflicts with this KB article. I'd trust the KB article.
- Massive Individuals ToS: access "solely for your own personal, non-commercial, and non-business purposes". No unauthorized copies. "Information" includes derived data that could substitute for the source. Automated API access is allowed within entitlements, but circumventing rate limits or quotas is prohibited. Display on websites is governed by separate Market Data Terms, which I did not review — [Massive Individuals ToS](https://massive.com/legal/individuals-terms-of-service); [Massive terms index](https://massive.com/terms)

### Inferences
- Consistency risks when mixing sources:
  - Tiingo adjusts for dividends and splits using CRSP; Massive's `adjusted=true` adjusts for splits only.
  - Volume definitions may differ, for example whether extended hours are included. Massive's new 8 PM timestamp may mean extended-hours data affects the bars. Not verified.
  - Closing prints may differ slightly.
  For a paper-trading backtest, the safe approach is to store raw (unadjusted) close and volume from one primary source, compute adjustments yourself or from one source, and use the second source only to fill gaps or flag disagreements above a small threshold.
- Splitting the 124 tickers across two providers puts inconsistent methods into cross-sectional signals. A full-coverage fallback is better than a split universe.
- Massive grouped daily also solves the rate-limit problem: one call a night covers everything, with 2 years of history for backfill at one call per date (about 500 calls at 5/min, roughly 100 minutes once).

### Gaps
- Massive Market Data Terms on website display were not reviewed.
- I found no 2025–2026 developer reports on Massive free-tier reliability.

## 5. Tiingo licence: free vs Power for a research site

### Takeaway
**Paying for Power does not change the licence.** Starter and Power are both "Internal Use Only" (personal use, no display or sharing). Showing Tiingo prices to other people on a website needs a separate redistribution licence on either plan. So the $30 buys only higher limits, not the right to publish data.

### Cited Findings
- Licence row: "Internal Use Only" for both Starter and Power. "Internal use means you may only use the data for your own personal use and you may not display or share the data with another person or organization." Individual Power is $30/month; internal commercial use is $50/month; redistribution is priced on the product pages — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- "For Basic and Power accounts, data is for internal and personal use only." Commercial accounts are licensed for internal commercial use. Redistribution in any form is prohibited without a separate licence. Apps where users supply their own Tiingo token, and which don't distribute Tiingo data, don't need a redistribution licence — [Tiingo API docs: overview](https://www.tiingo.com/documentation/general/overview)

### Inferences
- If the paper-trading site is private (owner only), the free plan is as legitimate as Power. If it is public and shows raw prices or charts, neither plan covers that. Showing only derived results (bot P&L, rankings, signals) is a grey area: Tiingo's pages don't address derived data. Massive's terms treat substitutable derived data as "Information".
- Low-risk options:
  - Keep the site private or access-limited.
  - Show only aggregate or derived statistics, not raw OHLC.
  - Have visitors supply their own token. Tiingo's exemption covers this.
- Either way, the licence is not a reason to pay for Power.

### Gaps
- Tiingo's full legal ToS page was not retrieved. These findings come from the pricing page and API docs.
- I found no Tiingo statement on displaying derived analytics.

## 6. Reliability record (2025–2026)

### Takeaway
Evidence is thin. The main reliability risk found is the scheduler (GitHub cron delays and drops, which are documented and reported), not the data providers. I found no 2025–2026 reports of Tiingo free-tier or Massive grouped-daily outages.

### Cited Findings
- GitHub schedule delays and drops: official caveat, plus a July 2026 report of 8–14 hour delays and a dropped day — [GitHub Docs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows); [GitHub Community #201738](https://github.com/orgs/community/discussions/201738)
- Tiingo applies EOD corrections until about 8 PM EST, so fetching too early can store preliminary values — [Tiingo EOD docs](https://www.tiingo.com/documentation/end-of-day)
- Massive changed the grouped daily `t` timestamp convention on 7 Dec 2026, which is an example of silent schema or semantics drift — [Massive KB](https://massive.com/knowledge-base/article/on-the-free-basic-plan-when-can-i-pull-the-previous-trading-days-data)

### Inferences
- Concrete design options, ranked:
  - **A.** Cloudflare cron every 10 min overnight, 8 Tiingo EOD tickers per run (48/hr), writing to D1. Fully free, consolidated adjusted data, about 2h40m. Failure modes: a missed cron slot, which the next slot's catch-up covers; the 10 ms CPU limit; the 50-request hourly cap if retries pile up, so keep a 2-request margin.
  - **B.** A single nightly `/iex` all-tickers call (Tiingo free) after 8:15 PM ET, plus per-ticker EOD only for corporate actions and backfill. Seconds instead of hours, but it needs verification that OHLC matches consolidated data.
  - **C.** Massive grouped daily, one call after 8:15 PM ET, as the backup or validator for A or B. Split-only adjustment; personal-use terms.
  - **D.** GitHub Actions in a public repo, paced over about 2.5 h. Free and within the 6 h limit, but it is the least reliable scheduler and in a grey zone under the terms. In a private repo it exceeds the free minutes.
- Pay for Power only if: the universe grows past about 400 symbols a month; same-evening full refreshes are needed inside minutes and B fails verification; or intraday or many-ticker re-pulls become routine. Power does not fix the display licence.

### Gaps
- No quantitative uptime data for any of the free providers or for Cloudflare cron.
