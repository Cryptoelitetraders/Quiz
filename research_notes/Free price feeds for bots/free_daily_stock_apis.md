# Free (US$0) official APIs for daily US stock/ETF bars (as of December 2026)

Job to fit: about 124 US stocks/ETFs; daily OHLC plus consolidated (all-exchange) volume; one-time backfill of about 650 trading days (2.5 years), split-adjusted; then the latest day each night from GitHub Actions. The baseline is Tiingo free: 50 requests/hour, 1,000/day, 500 symbols/month, one request per ticker.

## 1. Massive (formerly Polygon.io) free "Stocks Basic"

### Takeaway
Massive's free plan includes the Grouped Daily endpoint. It returns every US stock's daily bar in ONE call, split-adjusted by default, built from SIP (consolidated) data. That makes the nightly job a single request. The catch is that free history is only 2 years (about 500 trading days), so it cannot supply the full 650-day backfill alone.

### Cited Findings
- Stocks Basic costs $0/month and offers end-of-day data, 2 years of history and 5 API calls per minute. Trades and quotes are not included. "The free tier is end-of-day." — [Massive stocks-data page](https://massive.com/stocks-data)
- The pricing page lists Stocks Basic (free) as including "end-of-day data and aggregates, grouped daily, reference data, and corporate actions". The licence is individual and non-commercial. — [Massive pricing (stocks)](https://massive.com/pricing?product=stocks)
- The Daily Market Summary endpoint `GET /v2/aggs/grouped/locale/us/market/stocks/{date}` returns OHLC, volume and VWAP for all US stocks for a date in one request. The docs say it is included in all Stocks plans, including Basic (end-of-day, 2 years of history). The `adjusted` parameter defaults to true (split-adjusted). — [Massive docs: Daily Market Summary](https://massive.com/docs/rest/stocks/aggregates/daily-market-summary)
- The data is SIP-based. The page says "every US stock trade prints to one consolidated tape" and describes the data as "Direct from each exchange's feed plus the SIPs (CTA/UTP)". On coverage: "For NMS stocks that's 100% of the US tape." Individual plans are "SIP-based end to end." — [Massive stocks-data FAQ](https://massive.com/stocks-data)
- On Basic, a trading day's bars can be requested from 8:15 PM ET that day. Before then the request returns HTTP 403. The knowledge-base article recommends one grouped-daily call after 8:15 PM ET, skipping weekends and holidays. Going over 5 requests/minute returns HTTP 429. Bars include v, vw, o, h, l, c, t and n (trade count). — [Massive KB: on the free Basic plan, when can I pull the previous trading day's data](https://massive.com/knowledge-base/article/on-the-free-basic-plan-when-can-i-pull-the-previous-trading-days-data)
- Conflict: a search-engine summary of the same KB article claimed Basic data is refused until midnight ET. The fetched article says 8:15 PM ET. I trust the fetched article, but this should be checked with a live call. — same source as above.
- The bulk S3 flat file for SIP day aggregates (`us_stocks_sip/day_aggs_v1`) is reported as not included in Stocks Basic. Use the REST grouped endpoint instead. — [Massive flat files: Day Aggregates](https://massive.com/docs/flat-files/stocks/day-aggregates) (via search snippet, not fully fetched)
- A third-party comparison dated December 2026 also lists Massive at 5 calls/min, 2 years of history, a personal licence and no websockets. — [StashGamma comparison, Dec 2026](https://www.stashgamma.com/stock-market-api-comparison)

### Inferences
- **Nightly: 1 request** for all 124 tickers. In winter (EST), 8:15 PM ET is 01:15 UTC, or 09:15 Singapore time the next day. In summer (EDT) it is 00:15 UTC. A GitHub Actions cron at about 02:00 UTC is safe all year.
- **Backfill:** the 2-year cap gives about 500 trading days, roughly 150 short of 650. Two ways to do it:
  - 500 grouped-daily calls at 5 per minute takes about 100 minutes.
  - About 124 per-ticker range-aggregate calls (one call can cover the full range) takes about 25 minutes.
  - Either way, the oldest about 150 days must come from another free source (Alpaca, Twelve Data or Tiingo, below), or the bots must start with 500 days.
- After the first load, the history grows in our own database every night, so the 2-year cap only matters for the initial load.
- Grouped Daily covers the "stocks" market. ETFs trade as stocks there, so they should be included, but confirm this for the 124-ticker list with one test call.
- Licence: individual and non-commercial. A personal paper-trading research site fits. Check whether publicly displaying raw prices on the site counts as redistribution.

### Gaps
- I could not open the Massive Terms of Service to check display and redistribution wording for Basic.
- I did not find out whether Massive requires anything beyond an email at sign-up from Singapore. I found no evidence of identity checks for the free tier.
- I could not confirm whether `adjusted=true` also adjusts volume for splits (Polygon historically did).

## 2. Alpaca Market Data API, free "Basic" (strong candidate the brief did not list)

### Takeaway
Alpaca's free plan allows full-market SIP (consolidated) historical bars, as long as the query ends at least 15 minutes in the past. History goes back to 2016, the limit is 200 calls per minute, and a multi-symbol bars endpoint returns all 124 tickers in one request with split adjustment. On paper this covers both the backfill and the nightly job for free. One wording conflict about paper-only accounts needs a live test.

### Cited Findings
- Basic plan: historical API limit "200 / min". History since 2016. Historical data is restricted for the latest 15 minutes. Basic is "the default option for both Paper and Live trading accounts" at no cost. Real-time equities coverage on Basic is IEX only. — [Alpaca docs: About Market Data API](https://docs.alpaca.markets/docs/about-market-data-api)
- "For historical queries, the `end` parameter must be at least 15 minutes old to query SIP data without a subscription." In the AAPL daily bar for 2023-09-29, SIP volume is 51,861,083 and IEX volume is 923,134. — [Alpaca Market Data FAQ](https://docs.alpaca.markets/us/docs/market-data-faq)
- `GET /v2/stocks/bars` parameters:
  - `symbols` takes a comma-separated list (no maximum stated).
  - `timeframe=1Day`.
  - `limit` defaults to 1,000 and goes up to 10,000 data points per page, counted across all symbols. Use `page_token` for more pages.
  - `adjustment` defaults to `raw`; the options are `split`, `dividend`, `spin-off` and `all`.
  - `feed` **defaults to `sip`**; the options are iex, otc, sip, boats and bruce.
  — [Alpaca API reference: Historical bars](https://docs.alpaca.markets/reference/stockbars)
- An Alpaca forum answer says free-plan users can access full-market SIP quotes, trades and bars older than 15 minutes, and that this data is identical to the paid plan's. — [Alpaca docs/forum via search](https://docs.alpaca.markets/docs/market-data) (search snippet)
- Conflict: Alpaca's older, deprecated account-plans page says anyone globally can create a "Paper Only Account" with just an email, but that such holders "are only entitled to receive and make use of IEX market data". — [Alpaca deprecated account plans](https://alpaca.markets/deprecated/docs/trading-on-alpaca/account-plans). The current docs say the free Basic plan is the default for paper accounts and that SIP history older than 15 minutes needs no subscription. — [About Market Data API](https://docs.alpaca.markets/docs/about-market-data-api)
- The sign-up form asks for country of tax residence. Paper trading is free for all users. — [Alpaca signup](https://app.alpaca.markets/signup); [Alpaca paper trading docs](https://docs.alpaca.markets/us/docs/paper-trading)
- A December 2026 comparison lists Alpaca's free plan at 200 historical calls/min, history since 2016, latest 15 minutes excluded. — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison)

### Inferences
- **Nightly: 1 request**: `symbols=<124 tickers>&timeframe=1Day&adjustment=split&feed=sip&start=<yesterday>`. 124 bars is far below the 10,000 page limit. Run it any time after about 20:15 ET.
- **Backfill:** 124 × 650 = about 80,600 bars, which is about 9 pages of 10,000. That is under a minute at 200/min, with full 2.5+ years of history.
- Volume is SIP (consolidated) when `feed=sip`, which is the default. Do not use `feed=iex`: its volume is about 2% of SIP, as in the AAPL example above, and would break volume-based bots.
- Risk: a Singapore paper-only account may be held to the old "IEX only" rule. One API call with `feed=sip` settles it: success, or a 403 "subscription does not permit querying recent SIP data" error.

### Gaps
- I found no source confirming that a non-US, paper-only, unfunded account gets SIP history today.
- No maximum symbol count or URL length is documented for `symbols`. 124 tickers is about 600 characters, which should be fine.
- I did not review Alpaca's market data terms for display or redistribution limits on Basic.

## 3. Twelve Data free "Basic"

### Takeaway
Twelve Data's free plan is 8 credits per minute and 800 per day, at 1 credit per symbol. Its historical/EOD data uses consolidated, all-exchange volume. The nightly job for 124 tickers fits (124 credits, about 16 minutes at 8/min), but the licence is internal, non-display, non-commercial.

### Cited Findings
- Basic: 8 API credits per minute plus an 800/day cap (the daily cap applies only to Basic). Batch requests are supported, but credits are charged per symbol. Basic is for internal, non-display use and "not licensed for commercial use". The cheapest paid plan, Grow, is $29/month ($24 billed annually) for 55 credits/min. — [Twelve Data pricing](https://twelvedata.com/pricing)
- The time series endpoint costs 1 credit per symbol. — [Twelve Data llms.txt](https://twelvedata.com/llms.txt) (via search snippet)
- "Historical and end-of-day data covers 100% of US trading volume, aggregated from every US exchange". Real-time prices on standard plans come from licence-free venues that carry about 5% of US volume. — [Twelve Data support: US stock market data](https://support.twelvedata.com/en/articles/9935903-us-stock-market-data)

### Inferences
- **Nightly:** 124 credits. At 8 per minute that takes 16 minutes, well inside the 800/day cap. A batch call does not save credits.
- **Backfill:** about 124 calls (one time_series call per ticker with `outputsize` ≥ 650), about 16 minutes.
- Do not use real-time quotes for volume (about 5% of the market). Use the EOD/daily time series after the close.
- The non-display licence could conflict with showing prices on a public website. Using them internally to drive bots is fine.

### Gaps
- I did not confirm how far back free history goes, or the maximum `outputsize`, for the free plan.
- I did not confirm the adjustment default (split-adjusted or not) for daily time series.

## 4. Financial Modeling Prep (FMP) free

### Takeaway
FMP's free plan allows 250 calls per day with 5 years of end-of-day history. Third-party sources say many endpoints are limited to a fixed set of about 87 symbols on the free plan. Treat it as unreliable for 124 arbitrary tickers. Bulk EOD endpoints are not free.

### Cited Findings
- Free plan: 250 calls per day, end-of-day data, 5 years of history. Calls over the limit return HTTP 429 and the limit resets daily. — [FMP FAQ](https://site.financialmodelingprep.com/faqs); [FMP pricing](https://site.financialmodelingprep.com/developer/docs/pricing) (via search snippets; the pricing page returned 403 to direct fetch)
- The free plan has a 500 MB trailing-30-day bandwidth cap. — [apis.io FMP plans](https://apis.io/plans/financialmodelingprep/financialmodelingprep-plans-pricing/)
- "EOD yes, but limited to about 87 symbols." — [StashGamma Dec 2026](https://www.stashgamma.com/stock-market-api-comparison)

### Inferences
- 124 requests per night would fit 250/day if all symbols were allowed, but the reported symbol limit probably excludes many of the 124.

### Gaps
- I could not open FMP's official pricing page (HTTP 403), so I could not verify the symbol list or the bulk-endpoint status firsthand.

## 5. Alpha Vantage, EODHD, Marketstack, Finnhub (all fail the nightly job)

### Takeaway
None of these four can do 124 tickers per night for free:
- Alpha Vantage: 25 requests per day, and only the latest 100 bars.
- EODHD: 20 calls per day.
- Marketstack: 100 requests per month.
- Finnhub: daily candles are premium only.

### Cited Findings
- Alpha Vantage free: 25 requests/day (third parties also cite 5/min). `TIME_SERIES_DAILY_ADJUSTED` is premium only. `outputsize=full` is premium only; free keys get only the latest 100 data points. — [Alpha Vantage premium](https://www.alphavantage.co/premium); [Alpha Vantage docs](https://alphavantage.co/documentation); [Airbyte connector notes](https://docs.airbyte.com/integrations/sources/alpha-vantage)
- EODHD free: 20 API calls/day plus a 500-call one-time welcome bonus, 1 year of EOD history, personal use. — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison); [DEV Community 2026](https://dev.to/kevin_menesesgonzlez/free-stock-market-api-7-real-options-in-2026-tested-48b7)
- Marketstack free: 100 requests/month, non-commercial, EOD only, 1 year of history. — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison); [Geekflare 2026](https://geekflare.com/guides/best-stock-market-api/)
- Finnhub free: 60 calls/min for personal use, but stock candles are "Premium Access Required". — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison); [cors.dev guide](https://cors.dev/guides/free-stock-api)

### Inferences
- Alpha Vantage: 124 requests per night is about 5× its daily cap. Fail.
- EODHD: 124 per night is about 6× its cap. Its bulk-EOD endpoint is a paid feature. Fail.
- Marketstack: one request per ticker would need about 2,600/month. Fail, unless multi-symbol EOD requests (reportedly up to 100 symbols each) count as one request. That would be 2 per night, about 44/month, which fits, but history is only 1 year.
- Finnhub: no free daily bars. Fail.

### Gaps
- None of these figures came from the vendors' own pricing pages; all come from third-party 2026 comparisons that agree with each other. Marketstack's multi-symbol counting is unverified.

## 6. Stooq, Nasdaq Data Link, IEX Cloud, others

### Takeaway
None of these is a usable official free source:
- Stooq now needs a CAPTCHA-issued key, has an undisclosed daily quota and publishes no API terms.
- Nasdaq Data Link has no free US EOD dataset (WIKI ended in 2018).
- IEX Cloud shut down in August 2024.
- yfinance is an unofficial scraper.

### Cited Findings
- Stooq: since about early 2026, CSV downloads need an `apikey`, obtained by solving a CAPTCHA on a `get_apikey` page. Without it, pandas-datareader gets HTML back. A daily hit limit exists ("Exceeded the daily hits limit") but its size is not published. — [pandas-datareader issue #1012](https://github.com/pydata/pandas-datareader/issues/1012); [apis.io Stooq](https://apis.io/apis/stooq/stooq-q-api/)
- Nasdaq Data Link: free WIKI/PRICES stopped updating on 11 April 2018. QuoteMedia End of Day US Prices (EOD) is premium. — [MarketParquet vs Quandl](https://marketparquet.com/vs/quandl); [Nasdaq Data Link docs](https://docs.data.nasdaq.com/docs/data-organization)
- IEX Cloud shut down on 31 August 2024. — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison)
- yfinance is unofficial, not affiliated with Yahoo, and its README says personal use only. — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison)
- StashGamma (the comparison's own publisher, so self-interested) claims a free 800/day, 300/hour plan with 20 years of split-adjusted daily bars for about 2,270 US stocks/ETFs. It does not name the volume source. — [StashGamma](https://www.stashgamma.com/stock-market-api-comparison)

### Inferences
- Stooq's CAPTCHA-gated key and lack of published terms make unattended nightly use from GitHub Actions fragile and of unclear permission. Not recommended.
- StashGamma is a small vendor with an unverified volume source. It could be a fallback only after testing its volume against SIP.

### Gaps
- I did not research exchange-published free files (Cboe, Nasdaq Trader) in depth. Those mostly publish symbol lists and single-exchange statistics, not consolidated daily OHLCV.

## 7. Summary: requests needed for 124 tickers

### Takeaway
At least three official free sources can do the nightly job with consolidated volume: Massive (1 call), Alpaca (1 call) and Twelve Data (124 credits). Alpaca can also do the full 650-day backfill in under a minute. Paying $30 for a Tiingo upgrade is not needed for this workload.

### Cited Findings
- See the sections above for each limit.

### Inferences

| Source | Nightly requests | Fits free? | 650-day backfill | Consolidated volume |
|---|---|---|---|---|
| Massive Basic (grouped daily) | 1 | Yes (5/min) | Only about 500 days (2-year cap): about 100 min with grouped calls or about 25 min per ticker | Yes (SIP) |
| Alpaca Basic (`feed=sip`) | 1 (multi-symbol) | Yes (200/min) | Full; about 9 pages, under 1 minute; since 2016 | Yes if `feed=sip`; needs a test on a paper-only SG account |
| Twelve Data Basic | 124 credits | Yes (8/min, 800/day; about 16 min) | About 124 calls, about 16 min | Yes for EOD/historical (per vendor) |
| Tiingo free (known) | 124 | Yes (2.5 h at 50/h) | 124 calls | Yes |
| FMP free | 124 | Probably no (about 87-symbol limit) | 5 years if allowed | Unknown |
| Alpha Vantage | 124 | No (25/day) | No (100 bars) | Unknown |
| EODHD | 124 | No (20/day) | 1 year | Unknown |
| Marketstack | 2 to 124 | Only if multi-symbol requests count once | 1 year | Unknown |
| Finnhub | n/a | No (candles premium) | n/a | n/a |

- Suggested free set-up:
  - Backfill and nightly updates from Alpaca (`feed=sip`, `adjustment=split`).
  - Massive grouped daily as a one-call cross-check or fallback.
  - Twelve Data or Tiingo free as a third fallback.
- Split adjustment after the backfill: when a split happens, earlier stored rows must be re-adjusted. Massive Basic includes corporate actions (splits), and Alpaca offers adjustment parameters, so re-pull a ticker's history on a split day.

### Gaps
- The live checks that remain:
  - Alpaca SIP access for a Singapore paper-only account.
  - Massive's 8:15 PM ET availability.
  - ETF inclusion in Massive grouped daily.
- None of these could be tested without API keys.
