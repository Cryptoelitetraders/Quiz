# Paid market-data APIs as a single price feed (US stocks/ETFs + crypto), checked December 2026

Use case: a nightly GitHub Actions job pulls daily OHLCV for about 127 US shares/ETFs plus BTC, ETH and SOL (about 130 requests), needs 4+ years of history, split-adjusted prices and consolidated volume. The site is a Singapore paper-trading research site on Cloudflare Workers.

Note: research was capped at about 20 tool calls. Figures were fetched directly from official pricing pages on 2026-12-19 where marked "official". Others come from third-party 2026 aggregators and are marked UNVERIFIED. Some official pages (FMP, Finnhub) blocked automated fetch.

## Comparison table (cheapest plan that fits)

| Provider | Stocks+ETFs+crypto on one key/plan? | Cheapest fitting plan (USD/mo) | History | Adjusted data | Volume (cheap plan) | Limits | Batch / whole-market | Key in header? | Indicators API | Display licence |
|---|---|---|---|---|---|---|---|---|---|---|
| Tiingo | Yes: EOD stocks/ETFs, IEX intraday and crypto under one token (per-plan split of crypto/IEX not confirmed) | Free Starter may already fit. Power $30 ($300/yr). Commercial internal $50 ($499/yr) (official) | 30+ yrs EOD on all plans (official) | adjOpen/High/Low/Close/Volume, divCash, splitFactor per row (official docs) | EOD "composite" prices named on pricing page. The docs don't say it is consolidated volume | Free 50 req/hr, 1,000/day, 500 unique symbols/mo. Power 10,000/hr, 100,000/day (official) | No REST bulk endpoint. One request per ticker. Crypto endpoint takes several tickers | Yes: `Authorization: Token <key>` (official) | No (not found) | Individual plans are "internal use only", and you may not display the data to others. Redistribution: contact sales (official) |
| Massive (ex-Polygon) | No: Stocks and Currencies (forex+crypto) are separate subscriptions | Stocks Starter $29 + Currencies Starter $49 = $78. Free Currencies Basic: 5 calls/min, 2 yrs (UNVERIFIED/third party) | Starter 5 yrs, Developer ($79) 10 yrs, Advanced ($199) 20+ yrs | Aggregates endpoint has an `adjusted` flag (training knowledge, not re-verified) | Consolidated SIP-based aggregates (15-min delayed below Advanced) | Paid plans unlimited calls (UNVERIFIED) | Yes: "grouped daily" whole-market bars in one call (training knowledge). Also flat files (S3) | Yes, Bearer header or apiKey query (training knowledge) | Yes: SMA/EMA/MACD/RSI endpoints (training knowledge) | Individual plans are individual use only. Business plans are on a separate page with no public price found |
| Twelve Data | Yes: US equities/ETFs + crypto on all plans, including free Basic (official) | Basic $0 (8 credits/min, 800/day). Grow $29 ($24 annual) for 55 credits/min, no daily cap (official) | Not stated on pricing page (gap) | Time series has an adjust option (not verified this session) | Not verified | See left. Credits are charged per symbol | Batch requests on all plans (official) | Not verified this session | Yes, 100+ indicators on all plans (official) | Individual plans are personal/internal. Showing data to the public needs a Business plan (official) |
| FMP | Yes: stocks, ETFs and crypto on one key (third party) | Starter $29/mo ($19 annual). Premium $69 ($49). Ultimate $139 ($99) (third party, checked Nov 2026) | Varies by plan (5 yrs Starter vs 30+ yrs higher, from training knowledge, UNVERIFIED) | Yes (dividend-adjusted EOD endpoint, UNVERIFIED) | Not verified | 300 / 750 / 3,000 calls per minute (FMP pricing page, via search) | Batch quote endpoints (UNVERIFIED) | Mostly `apikey` query parameter (training knowledge) | Yes (technical indicator endpoints, UNVERIFIED) | Personal use. Display or redistribution needs a separate "Data Display and Licensing Agreement", price on request |
| EODHD | Yes: global stocks/ETFs + crypto in the same plan (official) | Historian (EOD only) $19.99 ($16.58 annual). Active trader (EOD + intraday + indicators) $29.99 ($24.99) (official) | 30+ yrs EOD on paid plans. Free plan 1 yr (official) | adjusted_close field. Splits/dividends endpoints (training knowledge) | Not verified | 100,000 calls/day, 1,000/min (official) | Bulk EOD for a whole exchange, costs "100+" calls (official) | `api_token` query parameter (training knowledge, no header documented) | Yes, on Active trader and All-in-one (official) | Separate personal and commercial pricing pages. Commercial/display cost not captured |
| Alpha Vantage | Yes: stocks + crypto + indicators on one key | $49.99/mo (75 req/min) up to $249.99 (1,200/min). Free 25/day (official) | 20+ yrs daily (training knowledge) | TIME_SERIES_DAILY_ADJUSTED (training knowledge) | Real-time/delayed US data needs a separate entitlement (official) | No daily limits on premium (official) | No multi-symbol daily endpoint (training knowledge) | Query parameter `apikey` (training knowledge) | Yes, large indicator set (training knowledge) | Not stated on premium page |
| Finnhub | Crypto candles yes. Stock candles are premium-only | Market Data Basic about $49.99/mo billed quarterly: 10 yrs daily + 1-min (third party, Oct 2026). One article says $3,500, which looks wrong | 10 / 25 / 40+ yrs by tier (third party) | Not verified | Not verified | Not verified | No | `X-Finnhub-Token` header supported (training knowledge) | Yes, technical indicator endpoint (training knowledge) | Commercial terms by quote |
| Marketstack | Stocks only. No crypto on pricing page (official) | Basic $9.99 (10,000 req/mo, 10 yrs). Professional $49.99 (100,000/mo, 15+ yrs) (official) | 10 to 15+ yrs (official) | Adjusted fields (training knowledge) | Intraday is IEX only (official). EOD volume source not stated | Monthly request caps (official) | Multi-symbol `symbols=` parameter (training knowledge) | `access_key` query parameter (training knowledge) | No | Paid plans allow commercial use (official) |
| Databento | US equities only. No retail crypto | EQUS.SUMMARY consolidated EOD: Standard plan was $199/mo for 7 yrs history (launch post, about 2 yrs old). 2026 US Equities Unlimited is $4,000/mo. Pay-as-you-go also offered | 7 yrs on Standard (old) | Raw. Adjustments are DIY via corporate-actions data | True consolidated across all NMS exchanges + ATSs (official blog) | Usage-based | Whole-universe requests possible | Basic auth or API key in client | No | Licensing by venue |
| Alpaca (data only) | Stocks + crypto on one key | Free Basic (IEX). Algo Trader Plus $99/mo for full SIP (third party) | Since 2016 (training knowledge) | adjustment=split/all parameter (training knowledge) | Free plan is IEX only, about 2-3% of volume (third party). SIP needs $99 | Free 200/min (training knowledge) | Multi-symbol bars endpoint (training knowledge) | Yes, APCA-API-KEY-ID/SECRET headers | No | Not checked |

## Coverage: stocks, ETFs and crypto in one plan and one key; intraday as well as daily

### Takeaway
Tiingo, Twelve Data, EODHD, FMP and Alpha Vantage cover US stocks, ETFs and crypto under a single key and plan. Massive sells stocks and crypto as separate subscriptions. Marketstack and Databento have no crypto. Finnhub gates stock candles behind paid market-data tiers.

### Cited Findings
- Tiingo's pricing page lists Tiingo Crypto, IEX Feed, Tiingo EOD Composite Prices and a crypto/IEX firehose as products, with 111,006 securities on both Starter and Power. The page does not show which plan includes crypto or IEX — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- Tiingo endpoints: EOD `/tiingo/daily/{ticker}/prices`, IEX intraday `/iex/{ticker}/prices`, crypto `/tiingo/crypto/prices` — [Tiingo connecting docs](https://www.tiingo.com/documentation/general/connecting); [tiingo-go endpoint table](https://pkg.go.dev/github.com/kenshin579/tiingo-go)
- Twelve Data Basic (free) covers real-time US equities and ETFs, forex and crypto. Grow adds real-time US stocks, global EOD equities/ETFs and commodities — [Twelve Data pricing](https://twelvedata.com/pricing)
- Massive's pricing page lists Stocks plans separately. Crypto sits under a separate "Currencies" product: Currencies Basic is free (5 calls/min, 2 yrs) and Currencies Starter is $49/mo — [Massive pricing](https://massive.com/pricing); [Massive currencies](https://massive.com/currencies); [algodataindex](https://algodataindex.com/vendors/massive/)
- EODHD Historian ($19.99) includes crypto EOD. Active trader ($29.99) adds crypto intraday and live — [EODHD pricing](https://eodhd.com/pricing)
- Marketstack's pricing page does not mention crypto. Its intraday is IEX only — [Marketstack pricing](https://marketstack.com/pricing)
- Databento's Summary dataset EQUS.SUMMARY gives consolidated EOD OHLCV across all NMS exchanges and ATSs. Databento is equities/futures focused — [Databento blog](https://databento.com/blog/introducing-databento-us-equities)
- Finnhub stock candles are premium. Market Data Basic is about $49.99/mo (quarterly) — [Edgrapi](https://edgrapi.com/blog/finnhub-api); [TradingDataCompare](https://tradingdatacompare.com/providers/finnhub/)

### Inferences
- For a single key, the realistic candidates are Tiingo, EODHD, Twelve Data and FMP. Alpaca also qualifies technically, but is blocked by Singapore sign-up issues and its free plan has IEX-only volume.

### Gaps
- Which Tiingo plan tier includes crypto. Historically crypto was available on the free tier, but this was not confirmed on the 2026 page.
- Crypto aggregation method for each provider (which exchanges feed BTC/ETH/SOL) was not verified this session.

## History depth and adjusted data

### Takeaway
Every shortlisted paid plan clears the 4-year requirement. Tiingo and EODHD offer 30+ years. Tiingo returns adjusted and raw OHLCV plus split and dividend factors in every row, which is the best fit for split-adjusted backtests.

### Cited Findings
- Tiingo: 30+ years of price history on both free and Power plans — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- Tiingo EOD response includes `adjOpen`, `adjHigh`, `adjLow`, `adjClose`, `adjVolume`, `divCash` (on ex-date) and `splitFactor` alongside raw OHLCV — [Tiingo EOD docs](https://www.tiingo.com/documentation/end-of-day)
- EODHD: 30+ years of EOD on paid plans, 1 year on the free plan — [EODHD pricing](https://eodhd.com/pricing)
- Massive Stocks Starter has 5 yrs, Developer ($79) 10 yrs, Advanced ($199) 20+ yrs — [Massive minute aggregates docs](https://massive.com/docs/flat-files/stocks/minute-aggregates); [Massive pricing](https://massive.com/pricing); [finance.dev](https://finance.dev/guides/massive-api-pricing)
- Marketstack: 10 yrs on Basic, 15+ yrs on Professional and up — [Marketstack pricing](https://marketstack.com/pricing)
- Databento Standard (at launch) gave unlimited access to 7 years of OHLCV history — [Databento blog](https://databento.com/blog/introducing-databento-us-equities)
- A Reddit commenter considers Tiingo data before 2010 suspect, but much better than Yahoo — [r/algotrading thread](https://red.127.pp.ua/r/algotrading/comments/1ka6yv8/tiingo_vs_polygon_as_data_source)

### Inferences
- Massive's 5-year Starter only just covers 4 years. Developer (10 yrs) gives headroom.

### Gaps
- Twelve Data history depth per plan is not on its pricing page. The docs pages fetched returned only an index.
- FMP history by tier could not be verified because its pricing page returned 403.

## Volume quality: consolidated vs single exchange

### Takeaway
Consolidated volume is confirmed only for Databento (EQUS.SUMMARY), Massive (SIP-derived aggregates) and Alpaca's $99 SIP plan. Tiingo markets "EOD Composite Prices", but its docs do not say whether volume is consolidated. Alpaca free and Marketstack intraday are IEX-only, a few percent of US volume.

### Cited Findings
- Databento EQUS.SUMMARY covers all NMS exchanges and ATSs — [Databento blog](https://databento.com/blog/introducing-databento-us-equities)
- Alpaca free Basic is IEX. Algo Trader Plus at $99/mo switches to all US exchanges (SIP) — [aifinhub](https://aifinhub.io/articles/alpaca-iex-vs-sip-free-tier-2026/); [narwhalapi](https://narwhalapi.com/compare/alpaca-review)
- Tiingo's EOD docs describe volume only as "the number of shares traded" — [Tiingo EOD docs](https://www.tiingo.com/documentation/end-of-day)
- Marketstack intraday is "IEX intraday (US)" on all paid plans — [Marketstack pricing](https://marketstack.com/pricing)

### Inferences
- Daily EOD feeds from Tiingo, EODHD and FMP are normally sourced from consolidated closing data, not IEX. This is widely believed but was not confirmed in primary docs this session. A one-off check of a few tickers' daily volume against a consolidated source (Nasdaq.com or Massive) would settle it.

### Gaps
- No primary-source statement on consolidated volume for Tiingo, EODHD, FMP or Twelve Data.

## Rate limits, daily caps and batch or whole-market endpoints

### Takeaway
130 requests a night is trivial for any paid plan and fits several free tiers: Tiingo free (1,000/day, 500 symbols/mo), Twelve Data free (800/day, 8/min, which needs throttling). Massive grouped daily and EODHD bulk can fetch the whole market in one call.

### Cited Findings
- Tiingo Starter: 50 req/hr, 1,000/day, 500 unique symbols/mo, 1 GB/mo. Power: 10,000/hr, 100,000/day, 40 GB/mo — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- Twelve Data Basic: 8 credits/min, 800/day. Grow $29: 55/min, no daily limit. Batch requests on all plans — [Twelve Data pricing](https://twelvedata.com/pricing)
- EODHD paid: 100,000 calls/day, 1,000/min. Bulk requests cost "100+" calls. Free plan: 20 calls/day — [EODHD pricing](https://eodhd.com/pricing)
- FMP: 300 / 750 / 3,000 calls per minute — [FMP pricing plans](https://site.financialmodelingprep.com/pricing-plans) (via search snippet); [Edgrapi](https://edgrapi.com/blog/financial-modeling-prep-api-pricing)
- Alpha Vantage premium: 75 to 1,200 req/min, "no daily limits". Free: 25/day — [Alpha Vantage premium](https://www.alphavantage.co/premium/)
- Marketstack: 100 / 10,000 / 100,000 / 500,000 requests per month — [Marketstack pricing](https://marketstack.com/pricing)

### Inferences
- Tiingo free at 50 req/hr would need about 3 hours spread across a nightly run of 130 tickers. Power ($30) removes that problem.
- Tiingo's 500 unique symbols/mo on free is fine for 130 symbols.

### Gaps
- Massive grouped-daily endpoint and per-plan call limits were not re-verified on 2026 pages (fetch showed limited content).

## Auth style (header vs query parameter)

### Takeaway
Tiingo officially supports a header (`Authorization: Token <key>`), which suits GitHub Actions secrets and Cloudflare Workers. EODHD, FMP, Alpha Vantage and Marketstack are mainly query-parameter keys, which risk leaking into logs.

### Cited Findings
- Tiingo: pass "Token " plus your API token in the Authorization header. A `token` query parameter also works — [Tiingo connecting docs](https://www.tiingo.com/documentation/general/connecting)

### Gaps
- Header support for Massive (Bearer), Twelve Data (`Authorization: apikey`), Finnhub (`X-Finnhub-Token`) and Alpaca (APCA headers) comes from training knowledge and was not re-verified in December 2026.

## Price, licence and public display

### Takeaway
All cheap tiers are personal/internal-use licences. Showing prices on a public website, even a paper-trading research site, technically needs a commercial/display licence. Twelve Data says so explicitly (Business plan). FMP needs a separate display agreement (price on request). Tiingo needs a redistribution package (contact sales). Marketstack is the only one that labels cheap plans "commercial use".

### Cited Findings
- Tiingo: individual plans are internal use: "you may only use the data for your own personal use" and may not display or share it. Commercial internal use is $50/mo ($499/yr). Redistribution requires contacting sales — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- Twelve Data: individual plans are personal/internal. Data shown to customers, clients or the public needs a business plan — [Twelve Data pricing](https://twelvedata.com/pricing)
- FMP: displaying or redistributing FMP data requires a Data Display and Licensing Agreement, with no public price — [FMP pricing plans](https://site.financialmodelingprep.com/pricing-plans); [financials.dev](https://financials.dev/compare/fmp-pricing)
- Massive Stocks plans are "Individual use". Business pricing is on a separate page — [Massive pricing](https://massive.com/pricing)
- Marketstack Basic and up: commercial use yes — [Marketstack pricing](https://marketstack.com/pricing)
- EODHD links separate personal and commercial pricing pages — [EODHD pricing](https://eodhd.com/pricing)

### Inferences
- If the public site shows only derived outputs (bot P&L, signals, rankings) and not raw quotes, the risk is lower. Licences still usually cover "derived data", so confirm in writing with the chosen vendor.

### Gaps
- Exact business/display prices for Twelve Data, Massive, EODHD, Tiingo redistribution and FMP were not captured.

## Availability to Singapore residents

### Takeaway
Data-only vendors (Tiingo, Twelve Data, EODHD, FMP, Massive, Alpha Vantage, Marketstack) sign up with email and card, with no brokerage KYC. No Singapore restriction was found for any of them. Alpaca is a broker: its Singapore entity only got MAS in-principle approval on 28 Sept 2026, so direct sign-up from Singapore remains unconfirmed or blocked, matching the user's experience.

### Cited Findings
- Alpaca Singapore received MAS in-principle approval for a Capital Markets Services licence on 28 Sept 2026, with brokerage to follow once licensed — [Alpaca blog](https://alpaca.markets/blog/alpaca-secures-mas-in-principle-approval-to-launch-brokerage-services-in-singapore/); [BusinessWire](https://secure.businesswire.com/news/home/20260928293053/en/Alpaca-Secures-MAS-In-Principle-Approval-to-Launch-Brokerage-Services-in-Singapore)
- Alpaca's country page says to contact support about whether your country is supported — [Alpaca support](https://alpaca.markets/support/countries-alpaca-is-available)

### Gaps
- No explicit country-restriction statement was checked in each data vendor's terms. US sanctions-list exclusions are standard, and Singapore is not affected.

## Reliability

### Takeaway
There is thin evidence. No sourced 2025-2026 outage reports were found for Tiingo, Massive or EODHD. Reputations: Tiingo strong for historical EOD quality, Polygon/Massive matched CRSP in one informal test, EODHD has positive reviews (some vendor-curated).

### Cited Findings
- No 2026 outage reports found for Tiingo, Polygon or EODHD. Tiingo has a good reputation for historical data consistency — [Alpha Vantage review page](https://www.alphavantage.co/best_stock_market_api_review) (a competitor's page, so treat as biased); [DEV: Tiingo vs Polygon 2026](https://dev.to/pickuma/tiingo-vs-polygonio-market-data-apis-for-indie-quant-projects-in-2026-2j2e)
- Polygon matched CRSP within rounding on 500 AAPL daily prices (informal) — [DEV Community](https://dev.to/pickuma/tiingo-vs-eodhd-vs-databento-market-data-apis-beyond-the-usual-two-4c2d)
- EODHD Trustpilot reviews call it "the most dependable" of several suppliers (vendor-hosted review page) — [Trustpilot](https://uk.trustpilot.com/review/eodhd.com?page=2)
- Portfolio Optimizer's blog on vendor selection discusses data-quality pitfalls across vendors — [portfoliooptimizer.io](https://portfoliooptimizer.io/blog/selecting-a-stock-market-data-web-api-not-so-simple/)

### Gaps
- Status-page uptime history (status.massive.com, Tiingo, EODHD status) was not retrieved.

## Technical indicators via API

### Takeaway
Twelve Data (100+ indicators on all plans), EODHD (Active trader $29.99 and up), Alpha Vantage, FMP and Massive offer indicator endpoints. Tiingo does not, so you would compute indicators locally, which is trivial for daily bars.

### Cited Findings
- Twelve Data: 100+ technical indicators on all plans — [Twelve Data pricing](https://twelvedata.com/pricing)
- EODHD: technical indicators included on Active trader and All-in-one, not on Historian — [EODHD pricing](https://eodhd.com/pricing)

### Gaps
- Massive, FMP, Alpha Vantage and Finnhub indicator endpoints come from training knowledge and were not re-verified.

## Overall inference for the report writer
- **Primary (recommended): Tiingo.** One header token covers stocks, ETFs and crypto. 30+ yrs of adjusted data with split and dividend factors. Free tier technically fits 130 symbols per night, and Power is $30/mo. The catch: individual licence is internal-only, so the public site needs Commercial ($50/mo, internal) or a redistribution quote.
- **Fallback: EODHD Historian ($19.99/mo)** or Active trader ($29.99, with indicators). Stocks + crypto, 30+ yrs, bulk EOD endpoint. Downside: query-parameter key.
- **Alternative with indicators: Twelve Data Grow ($29).** Explicit that public display needs a Business plan.
- **Only if you need provably consolidated volume or whole-market grouped daily: Massive** Stocks Starter/Developer ($29/$79) + Currencies ($49). Two subscriptions.
- **Avoid for this use:** Marketstack (no crypto), Databento (no crypto, costly), Finnhub (candles paywalled, conflicting prices), Alpaca (Singapore sign-up, IEX on free plan).
