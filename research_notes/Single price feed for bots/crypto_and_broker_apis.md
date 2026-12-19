# Crypto data APIs (Coinbase, CoinGecko, CoinMarketCap) and Singapore-accessible broker APIs (IBKR, Tiger, moomoo/Futu, Saxo) as price feeds — December 2026

Context: automated paper-trading research site, ~127 US shares/ETFs + BTC, ETH, SOL, daily OHLCV, jobs run from a cloud runner (e.g. GitHub Actions), results shown on a public website, user is a Singapore resident, bots must never place real orders.

## Can any of these be a single feed for US stocks/ETFs + BTC/ETH/SOL daily OHLCV?

### Takeaway
No. The three crypto sources cover crypto only (no exchange-listed US stocks via API). Of the brokers, only moomoo/Futu clearly offers both US stocks and crypto quotes, but it needs a logged-in desktop gateway (OpenD), has per-symbol history quotas, and broker data may not be redistributed on a public website. None of the brokers is a clean fit for "plain HTTPS from GitHub Actions + public display".

### Cited Findings
- CoinGecko covers crypto plus *tokenized* stocks/RWAs via separate RWA endpoints (not available on the free Demo plan); no traditional exchange-listed stock data — [CoinGecko API pricing](https://www.coingecko.com/en/api/pricing)
- CoinMarketCap's API pricing page lists crypto, DEX/CEX, derivatives, indices and RWA data; no equities data mentioned — [CMC API pricing](https://coinmarketcap.com/api/pricing/)
- Coinbase launched stock trading for US users (limited rollout Dec 2025, all US users Feb 2026, via Coinbase Capital Markets) and tokenized US stocks on Base (Aug 2026, priced via Chainlink feeds) — [Fortune](https://fortune.com/2025/12/17/coinbase-announces-stock-trading-and-new-kalshi-based-prediction-markets/); [The Block](https://www.theblock.co/post/391016/coinbase-yahoo-finance-stock-trading-all-users); [Cointelegraph](https://cointelegraph.com/news/coinbase-taps-chainlink-for-tokenized-stock-data-on-base)
- I found no Coinbase public developer API serving equity market data; the documented public market-data endpoints are crypto products — [Coinbase Advanced Trade REST API](https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api)
- moomoo OpenAPI: US stock quotes (Nasdaq Basic/TotalView/NYSE ArcaBook, "LV3") free during a promotion period; mainstream crypto coins quotes also free during promotion (crypto trading requires a funded crypto account) — [moomoo OpenAPI quote rights](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html)
- Tiger, IBKR and Saxo docs found cover US stocks; I found no crypto market-data coverage in the Tiger permission docs — [Tiger permissions](https://docs-en.itigerup.com/docs/permission)

### Inferences
- Realistic design is two sources: one crypto feed (Coinbase public candles is the easiest/free) + one US equities feed. Brokers are a poor fit for the equities leg because of display/redistribution bans and gateway requirements (see below).
- Coinbase's stock offering is a US-retail trading product, not available to a Singapore resident and not exposed as a public data API; don't count on it.

### Gaps
- No confirmation of whether moomoo's free US/crypto quote promotion is still running in December 2026 or applies to moomoo SG accounts specifically.

## Coinbase (Exchange and Advanced Trade) public market data

### Takeaway
Free, no-auth daily candles for BTC-USD, ETH-USD, SOL-USD; 300 candles per request (so ~10 months of daily bars per call; a few calls for multi-year history); 10 req/s per IP. Very suitable as the crypto leg. Display on a website is governed by Coinbase Market Data Terms; formal redistribution goes through a partner programme.

### Cited Findings
- Exchange API: `GET /products/{product_id}/candles` is unauthenticated (`security: []`); max 300 candles per request (larger ranges rejected, page with start/end); granularities 60, 300, 900, 3600, 21600, 86400 seconds only — [Coinbase Exchange candles reference](https://docs.cdp.coinbase.com/exchange/reference/exchangerestapi_getproductcandles)
- Exchange public endpoints rate limit: 10 requests/second per IP, bursts to 15 — [Coinbase Exchange rate limits](https://docs.cdp.coinbase.com/exchange/rest-api/rate-limits)
- Advanced Trade API also has public, no-JWT endpoints including `GET /market/products/{product_id}/candles`, `/market/products`, `/market/products/{id}/ticker`; public responses are cached for 1 second — [Advanced Trade REST API](https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api)
- Accessing the Exchange Market Data API means agreeing to Coinbase Market Data Terms of Use; licence described as revocable, non-exclusive, non-transferable, non-sublicensable; Coinbase reserves all rights not expressly granted — [Coinbase Market Data Terms](https://www.coinbase.com/legal/market_data)
- Coinbase runs an authorised redistribution partner programme for Exchange market data — [Coinbase institutional market data](https://www.coinbase.com/institutional/market-data)

### Inferences
- 300 candles × daily = 300 days per call; full history for 3 coins needs only a handful of calls per night — trivial against 10 req/s.
- Displaying derived bot results/charts on a small personal research site is low-risk, but bulk re-publishing raw Coinbase feed would arguably need the redistribution programme. Read the live terms before showing raw candles.
- Coinbase serves crypto only to cloud IPs without auth; geographic (Singapore) restriction on public market data was not mentioned in docs.

### Gaps
- No published uptime/SLA figures found for public market-data endpoints in this session (status history at status.coinbase.com not checked).
- Exact current wording of display restrictions in the Market Data Terms was not retrievable (latest version found dated Feb 6, 2023).
- Advanced Trade candles max-per-request not stated on the page fetched (commonly reported as 350; unverified).

## CoinGecko and CoinMarketCap APIs

### Takeaway
Both are crypto-only aggregators (plus tokenized RWAs). CoinGecko free Demo gives 1 year of daily history, 100 calls/min, 10k calls/month, attribution required; CoinMarketCap's free and $29 tiers have no historical OHLCV at all (OHLCV history starts at $79/month Startup). Both have strict no-redistribution/no-storage-type terms. Good as a backup/cross-check for crypto, not a stock feed.

### Cited Findings
- CoinGecko plans: Demo $0 (10k credits/mo, 100/min, 1 year daily+hourly history, attribution required); Basic $35/mo ($29 annual; 100k, 300/min, 2 yrs); Analyst $129 ($103.20; 500k, 500/min, daily from 2013, hourly from 2018); Lite $499; Pro $999; Enterprise custom with commercial redistribution licence — [CoinGecko API pricing](https://www.coingecko.com/en/api/pricing)
- CoinGecko paid plans include commercial use; attribution "Data provided by CoinGecko" with link required — [CoinGecko API pricing](https://www.coingecko.com/en/api/pricing)
- CoinGecko API terms: display "Powered by CoinGecko" prominently (≥ size 10 font); no selling/re-distribution/syndication of API access without an executed agreement; "We do not encourage caching or storage of Data" — if cached, refresh at least every 24 hours and delete on termination — [CoinGecko API Terms](https://www.coingecko.com/en/api_terms)
- CoinMarketCap plans: Basic free (15k credits/mo, 50 req/min, no historical OHLCV listed), Builder $29 (150k, 300/min, no OHLCV listed), Startup $79 (450k, 600/min, intraday 1 month, daily from 2010), Growth $299, Professional $699, Enterprise custom — [CMC API pricing](https://coinmarketcap.com/api/pricing/) (note: plan-to-OHLCV mapping read from a table that was not cleanly aligned)
- CMC licence: Basic–Professional include commercial use; limited, non-transferable licence for one product up to 100k users; data must be integrated into a larger product, not redistributed/resold standalone — [CMC API pricing](https://coinmarketcap.com/api/pricing/)

### Inferences
- CoinGecko's storage clause (refresh cache within 24h; no storing data beyond that) conflicts with keeping a long-run OHLCV archive for backtests — a legal friction point for a site that stores history. Coinbase's own candles are cleaner for that purpose.
- CoinGecko Demo's 1-year history is enough for daily updates but not for long backtests; Basic ($35) gives 2 years.

### Gaps
- Whether CoinGecko Demo explicitly permits commercial/public display is not stated in the terms (pricing table says attribution required only).
- No uptime/SLA data found for either.

## Interactive Brokers (TWS API / Client Portal Web API) for a Singapore resident

### Takeaway
IBKR serves Singapore residents (IBKR Singapore entity) and its API can pull US stock daily bars, but: (1) requires a funded live account plus paid US market data (from ~USD 10/month snapshot bundle; historical bars via API need real-time Level 1 subscriptions), (2) individual accounts must run TWS/IB Gateway or the Client Portal Gateway with a browser login — not a plain HTTPS call from GitHub Actions, (3) API market data may be used only for trading purposes and may not be displayed or redistributed to anyone else — so cannot feed a public website.

### Cited Findings
- US Securities Snapshot and Futures Value Bundle: USD 10/month, waived at USD 30 commissions/month; non-professional only; snapshot requests extra (USD 0.01 per US equity/ETF request; USD 1.00 monthly snapshot waiver) — [IBKR market data pricing](https://www.interactivebrokers.com/en/pricing/market-data-pricing.php); [IBKR FAQ US Securities Snapshot](https://www.interactivebrokers.com/support/faq/content/u-s-securities-snapshot-futures-23599549) (via search snippets; page itself returned 403, some snippets inconsistent on waiver)
- Non-professional = individual not registered with regulators, not an investment adviser, not employed by a financial institution in a registration-exempt capacity — [IBKR market data pricing](https://www.interactivebrokers.com/en/pricing/market-data-pricing.php)
- Web API for individual accounts must authenticate via the Client Portal Gateway (Java program); users must log in through a browser on the same machine as the gateway; all calls must come from that machine — [IBKR CP Gateway limitations](https://www.interactivebrokers.com/docs/web-api/authentication/cpgw/limitations-of-the-client-portal-gateway)
- Web API pacing: global 10 req/s (CP Gateway); `/iserver/marketdata/history` max 5 concurrent requests; 429 on breach — [IBKR Web API pacing](https://www.interactivebrokers.com/docs/web-api/v1/pacing-limitations)
- TWS API historical pacing: violations for 6+ identical requests within 2 seconds, >60 requests in any 10 minutes; max 50 open historical requests — [IBKR Campus article](https://www.interactivebrokers.com/campus/ibkr-quant-news/ibkr-api-historical-data-how-to-download-bars-without-pacing-violations/); [TWS historical limitations](https://interactivebrokers.github.io/tws-api/historical_limitations.html)
- API market data may be used only for trading-related purposes; may not be displayed, provided or redistributed to users of any other platform; sharing signals containing market data (community alerts, paid subscribers) barred; attribution does not make third-party display permitted — [IBKR Market Data FAQ](https://www.interactivebrokers.com/docs/market-data/faq)
- Paper account has no subscription of its own; it can share the live account's subscriptions; simultaneous live and paper sessions must be on the same device — [IBKR KB on market data](https://ibkb.interactivebrokers.com/tag/market-data?page=2)
- Exchange subscriber agreements (e.g. NYSE) say data is for the subscriber's own use only, no furnishing to others or retransmission — [NYSE subscriber agreement via IBKR](https://cdcdyn.interactivebrokers.com/download/nyse_prof_subscriber_agreement.pdf)

### Inferences
- 127 symbols × daily bars nightly fits within 60 requests/10 min only if spread over ~25 minutes; feasible but slow.
- Read-only usage is possible in practice (use a paper account login sharing data, or API "read-only" setting in TWS), which suits the "never place real orders" rule — but read-only mode is a TWS setting, not verified here for the Web API.
- Public-website display of IBKR-sourced prices would breach the FAQ terms; even displaying bot signals derived from it is risky under the "signals containing market data" clause.

### Gaps
- Exact current streaming prices (NYSE/Network A, B, C, Cboe One, US Equity & Options Add-On bundle) not retrieved (pricing page blocked, 403).
- Whether IBKR OAuth (headless) is open to individual accounts in Dec 2026 — not confirmed.
- Minimum funding for IBKR Singapore account and market-data minimum equity not retrieved.

## Tiger Brokers (Tiger Open API)

### Takeaway
Tiger Open API offers US stock data, but API market data is a separate purchase from app data, and historical K-line access is quota-limited per symbol by account size: only 20 symbols with API merely enabled; 200 symbols needs >USD 10k assets. 127 symbols therefore needs a funded account of >USD 10k (or high trading volume).

### Cited Findings
- API market data is separate from app market data and must be purchased separately (Developer Center or Tiger Trade app → Market Data Permissions Store → API) — [Tiger Market Data Access and Limits](https://docs-en.itigerup.com/docs/permission)
- US Stock L1 = Nasdaq Basic (real-time quotes, bid/ask, ticks); L2 = Nasdaq TotalView — [Tiger permissions](https://docs-en.itigerup.com/docs/permission)
- Historical K-line quota per symbol per 30 days: API enabled 20 symbols; assets >$10k or volume >$100k: 200; >$50k/>$500k: 500; >$500k/>$2M: 1,000; >$1M/>$5M: 2,000; tiers update weekly — [Tiger permissions](https://docs-en.itigerup.com/docs/permission)
- One Tiger doc states market data subscriptions are currently free for OpenAPI users; another says Open API has no extra order fees — conflicting/ambiguous on data pricing — [Tiger fees](https://docs-en.itigerup.com/docs/fee); [Tiger C++ fee/permission doc](https://quant.itigerup.com/openapi/en/cpp/permission/feePermission.html)
- Rate limits apply to all requests; permission/status methods capped at 10 calls/min — [Tiger rate limits](https://docs-en.itigerup.com/docs/ratelimit)

### Inferences
- Tiger Open API is an SDK talking to Tiger servers with RSA-key auth (no desktop gateway), so it may be callable from a cloud job — not verified in this session.
- No redistribution clause found, but exchange (Nasdaq) rules would normally forbid public redisplay of real-time data from a retail subscription.

### Gaps
- Actual monthly price for US L1 API data in Dec 2026; device-binding rules ("market data device access" — empty permission list if device lacks access); crypto coverage; redistribution terms — not found.

## moomoo / Futu (OpenAPI)

### Takeaway
Broadest coverage (US stocks + crypto quotes, free during promotion) but requires running FutuOpenD (a gateway process logged into the moomoo account) and history quotas scale with assets: 100 symbols under HKD 10k assets, 300 at HKD 10k+. 127 symbols + 3 coins needs ≥HKD 10k (~USD 1.3k) in the account. Not a plain REST endpoint.

### Cited Findings
- US stock quotes LV3 (Nasdaq Basic, TotalView, NYSE ArcaBook) free during promotion period; ArcaBook needs non-pro evaluation — [moomoo quote rights](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html)
- Historical candlestick quota: each distinct stock requested in last 7 days uses 1 quota; tiers: <HKD 10k assets 100; ≥HKD 10k 300; >HKD 500k or >200 orders/month or >HKD 2M volume 1,000; >HKD 5M etc. 2,000 — [moomoo quote rights](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html)
- Access via OpenD, logged in with moomoo account; must complete API Questionnaire and Agreements; quote-right region determined by OpenD login IP — [moomoo quote rights](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html)
- Crypto: mainstream coins quotes free during promotion; crypto trading needs crypto permissions and funded crypto account — [moomoo quote rights](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html)
- moomoo SG: Singapore market securities unsupported in OpenAPI — [moomoo quote rights](https://openapi.moomoo.com/moomoo-api-doc/en/intro/authority.html)

### Inferences
- Running OpenD inside a GitHub Actions job (login each run, possibly 2FA/SMS verification) is fragile; a small always-on VPS would be needed.
- Because quote rights are determined by OpenD login IP, running it from US-based GitHub runners could change which quote package applies — an operational risk.
- Exchange-sourced data via a retail broker is non-display/personal-use by nature; public website display likely not permitted.

### Gaps
- Whether the free promotion still applies in Dec 2026; explicit redistribution clause in moomoo API agreements; read-only mode (OpenD can be used without unlocking trading — trade unlock requires a separate password, not verified here).

## Saxo (OpenAPI)

### Takeaway
Saxo OpenAPI is plain HTTPS REST with OAuth (no desktop gateway), charts endpoint returns up to 1,200 bars per call, and Singapore retail clients get free US stocks Level 1 under a promotion. But market data in third-party apps is disabled by default (must be requested), and Saxo restricts data to the client's own non-commercial use — no redistribution/public display.

### Cited Findings
- Market data for non-FX instruments disabled by default in non-Saxo applications; must request access and accept T&Cs in SaxoTraderGO (Account → Other) — [Saxo OpenAPI for Excel: enabling market data](https://www.developer.saxo/excel/user-guide/enabling-market-data)
- Saxo-provided market data is solely for the client's own non-commercial use; not for resale/transfer; copying/redistributing breaches terms unless Saxo gives written permission — [Saxo OpenAPI enabling market data](https://www.developer.saxo/excel/user-guide/enabling-market-data)
- BATS US/Europe data can be provided under separate licence with fees via openapisupport — [Saxo developer page](https://www.developer.saxo/excel/user-guide/enabling-market-data)
- Singapore: from March 2024 Saxo waives Level 1 subscription fees for "U.S. Stocks" and "European Stocks" for direct individual retail clients; can be withdrawn at any time — [Saxo SG market data subscriptions](https://home.saxo/en-sg/products/market-data-subscriptions)
- Chart v3 `Count` max 1,200 samples per request; v1 deprecated (reported Feb 2025) — [Saxo chart v3 get chart](https://developer.saxo/openapi/referencedocs/chart/v3/charts/get__chart); [FX News Group](https://fxnewsgroup.com/forex-news/platforms/saxo-bank-to-make-changes-to-openapi)
- Developer portal offers a "24 Hour Token" for testing — [Saxo chart reference page navigation](https://www.developer.saxo/openapi/referencedocs/chart/v3/charts)
- Saxo offers crypto FX instruments in OpenAPI — [Saxo crypto FX in OpenAPI](https://www.developer.saxo/openapi/learn/crypto-fx-in-openapi)

### Inferences
- Technically the most cloud-friendly broker API (REST + OAuth refresh tokens), but a production app needs OAuth code flow and refresh-token rotation stored as a secret; the 24-hour token is for testing only.
- Personal-use clause rules it out for a public site.

### Gaps
- Saxo rate limits, daily history depth, refresh-token lifetime, and minimum funding for Saxo Singapore not retrieved.

## Exchange redistribution and read-only summary (cross-cutting)

### Takeaway
Every broker route provides exchange data under a personal/non-display licence; public display on a website is forbidden (explicit for IBKR and Saxo; implied by exchange agreements for Tiger and moomoo). Crypto sources allow display with conditions (CoinGecko/CMC with attribution and no raw redistribution; Coinbase under Market Data Terms).

### Cited Findings
- IBKR: no display/redistribution to others; trading-related use only — [IBKR Market Data FAQ](https://www.interactivebrokers.com/docs/market-data/faq)
- Saxo: own non-commercial use only — [Saxo enabling market data](https://www.developer.saxo/excel/user-guide/enabling-market-data)
- NYSE subscriber agreement: no furnishing to any other person or retransmission — [NYSE agreement (IBKR copy)](https://cdcdyn.interactivebrokers.com/download/nyse_prof_subscriber_agreement.pdf)
- CoinGecko: attribution required; no redistribution/syndication of API access without agreement — [CoinGecko API Terms](https://www.coingecko.com/en/api_terms)
- CMC: commercial use OK within one integrated product, no standalone redistribution — [CMC API pricing](https://coinmarketcap.com/api/pricing/)

### Inferences
- Recommended architecture from this subset: Coinbase public candles (primary crypto) + CoinGecko Demo (crypto cross-check, attribution on site); equities from a dedicated data vendor licensed for display (covered by other researchers), not from a broker.
- If a broker is used anyway, keep it as a private verification source only (no raw prices shown publicly), and use a paper account / read-only setting so no orders can be placed.

### Gaps
- Uptime/reliability comparisons (2025–2026 developer discussions) were not gathered within the tool budget.
