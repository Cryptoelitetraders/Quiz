# Free live / intraday price sources for US stocks, ETFs and crypto (as of 19 Dec 2026)

Method note: official pricing and docs pages fetched on 2026-12-19, plus live test calls from this cloud session (US-hosted, not Singapore). This session's network proxy appears to add a saved Tiingo key to requests: calls sent with no key, or with a fake one, still came back with data. So the Tiingo tests show what a keyed account receives, not what works with no key.

## 1. US stocks/ETFs: free live or intraday options, and what each really delivers

### Takeaway
No free source gives real-time consolidated (all-exchange, SIP) US stock prices. The free real-time options are IEX-only (IEX handles about 2.5-3% of US volume): Tiingo IEX, Alpaca Basic, and probably Finnhub. Twelve Data says it is real-time but the free tier is tiny. Massive/Polygon free is end-of-day only. Alpha Vantage free has no intraday data. For a daily-bar bot, Tiingo's free IEX endpoint already returns the official close and consolidated volume after the close, in one request for many tickers.

### Cited Findings
**Tiingo (free "Starter" plan)**
- Starter costs $0: 50 requests/hour, 1,000/day, 500 unique symbols/month, 1 GB/month bandwidth, "internal use only… your own personal use"; no redistribution. Power costs $30/month or $300/year: 10,000/hour, 100,000/day, 111,010 symbols/month, 40 GB/month, also internal use only. — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- IEX REST endpoint: `https://api.tiingo.com/iex` returns all tickers, and `/iex/<ticker>` returns one. `tngoLast` is "either the last price or mid price" and switches to the official exchange print once that arrives. `volume` is IEX-only during the day and becomes full consolidated volume once the official close arrives. `prevClose` can come from any exchange. `last`, `bid`, `ask` and `lastSize` need a signed IEX market-data agreement and are null otherwise. The docs also point to a "24x5 Consolidated feed" as the successor to IEX Derived, "included on every plan". — [Tiingo IEX docs](https://www.tiingo.com/documentation/iex)
- Live test: `GET https://api.tiingo.com/iex/?tickers=spy,aapl,qqq` returned all three tickers in one response. A plain `GET /iex/` returned 38,618 tickers (about 11.3 MB) in one call. On Sat 19 Dec, SPY showed `tngoLast` 727.39 and `volume` 101,760,998. These match exactly the `/tiingo/daily/spy/prices` close (727.39) and volume (101,760,998) for 2026-12-18. `last` and `bid`/`ask` were null, which means no IEX agreement on this account. — test calls from this session (see method note)
- Tiingo IEX websocket: `wss://api.tiingo.com/iex`. You can receive all data or only updates Tiingo judges to be major. — [Tiingo IEX realtime docs](https://api.tiingo.com/docs/iex/realtime)
- IEX's market share is about 2.5-3%, so quotes for thinly traded tickers can be slow to update. — [Tiingo IEX API product page](https://api.tiingo.com/products/iex-api) (via search snippet)

**Finnhub (free)**
- Free plan: 60 API calls/minute, US coverage, websocket for 50 symbols (paid plans: unlimited symbols). — [Finnhub pricing](https://finnhub.io/pricing) (via search snippet; the page itself would not render for fetching)
- Third-party sources disagree on whether free US quotes are real-time: some say yes, one comparison table says delayed. Free use is described as personal and non-commercial. — [Massive vs Finnhub](https://massive.com/compare/massive-vs-finnhub) (a competitor's page, so treat with care)
- Finnhub has no documented batch quote: `/quote` takes one symbol, so 124 tickers means 124 calls (about 2-3 minutes at 60/min).

**Alpaca (free "Basic" market data)**
- Basic: real-time equities "only the IEX exchange", 30 websocket symbols, 200 historical calls/min, and SIP history limited to "latest 15 minutes only" (you cannot request the most recent 15 minutes). Algo Trader Plus costs $99/month for all exchanges and unlimited symbols. "With the exception of historical crypto data, all market data endpoints require authentication"; keys come from the web UI. — [Alpaca Market Data docs](https://docs.alpaca.markets/docs/about-market-data-api)
- The docs do not say whether a data-only sign-up exists or which countries are allowed. — same source

**Massive (formerly Polygon.io)**
- Polygon.io became Massive.com on 30 Oct 2025; existing keys and APIs still work. Third-party summaries describe the free Stocks Basic plan as end-of-day data, 2 years of history, 5 calls/min. Some say 15-minute delayed instead, so sources conflict. Stocks Starter is about $29/month. — [qveris guide](https://qveris.ai/guides/polygon-pricing-optimized/), [apis.io Polygon plans](https://apis.io/plans/polygon/polygon-plans-pricing/)
- Massive's own pricing page lists only paid individual plans, such as Stocks Advanced at $199/month (real-time, websockets), marked "Individual use only". — [Massive pricing](https://massive.com/pricing)
- A forum thread notes that Stocks Basic aggregates do not include the current day. — [Polygon forum](https://forum.polygon.technology/t/does-the-aggs-ticker-with-stocks-basic-not-include-the-current-day/20666)

**Twelve Data (free "Basic")**
- 8 API credits per minute and 800 per day. Includes "Real-time US equities and ETFs" and "Websockets: 8 trial". "Not licensed for commercial use", "Internal non-display usage". — [Twelve Data pricing](https://twelvedata.com/pricing)
- Batch requests cost one credit per symbol: "although only one request is made, each symbol consumes one API credit". If credits run out, only partial data comes back. — [Twelve Data support: batch requests](https://support.twelvedata.com/en/articles/5203360-batch-api-requests)

**Alpha Vantage (free)**
- 25 requests/day. Realtime and 15-minute-delayed US data, intraday data and Realtime Bulk Quotes (up to 100 symbols per call) are premium only, from about $49.99/month. — [Alpha Vantage support](https://www.alphavantage.co/support/), [Alpha Vantage premium](https://alphavantage.co/premium) (via search snippets)

**IEX Exchange historical files (HIST)**
- HIST DEEP and TOPS are free to the public with no registration. Files are published the next trading day (T+1), kept for the trailing 12 months, in pcap format that must be decoded with the matching spec version. Use is governed by the IEX Historical Data Terms of Use. Real-time DEEP/TOPS needs signed agreements. — [IEX HIST announcement](https://iextrading.com/trading/alerts/2017/014/), [IEX Market Data](https://iextrading.com/trading/market-data/)

### Inferences
- Tiingo free IEX is the strongest free option for a daily-bar bot. One `?tickers=` call (or one all-ticker call) can cover all 124 tickers. After 4pm ET it gives the official close and consolidated volume, so a nightly job needs only about 1-3 requests per night, well inside 50/hour and 1,000/day. Caveat: 124 tickers is under the 500 unique symbols/month limit, but the all-ticker call is about 11 MB, so roughly 90 of those would use up the 1 GB monthly allowance. Use `?tickers=` instead.
- During market hours, free IEX-only prices are fine for watching a price but not for volume-based signals: daytime volume is IEX-only, a few percent of the real total.
- IEX HIST pcaps are free but too heavy for this project: binary files of several GB per day.
- No free source would make the $30 Tiingo Power plan necessary for daily bars at 124 tickers.

### Gaps
- We could not confirm whether the Tiingo IEX/`?tickers=` endpoint works on a brand-new free key. Our tests went through a proxy that seems to add a saved key. The docs do not mention `tickers=`, but the live call accepted it.
- Whether Tiingo's "24x5 Consolidated feed" is truly included free, and how delayed it is: not verified.
- Finnhub free `/quote` latency (real-time vs delayed) and data source: its docs would not render, and third-party claims conflict.
- Alpaca sign-up from Singapore, and any data-only account path: not found in the docs.
- Nasdaq Basic and Cboe One have no free API that we found; we did not research them further. Yahoo and Google were not researched (the brief already notes that their terms forbid bots).

## 2. Can any free endpoint return the latest price for 124 tickers in one or a few requests?

### Takeaway
Yes. Tiingo `/iex?tickers=a,b,c,...` returns many tickers in one HTTP request; the live test returned 3 named tickers, and the all-ticker form returned 38,618. Twelve Data supports batches but charges one credit per symbol, so 124 symbols is impossible at 8 credits/minute. Finnhub has no batch endpoint. Alpaca has multi-symbol snapshot and latest endpoints that we know of, but they are IEX-only on Basic and need an account.

### Cited Findings
- Tiingo `/iex` with no ticker returns every ticker. — [Tiingo IEX docs](https://www.tiingo.com/documentation/iex); our live test returned 38,618 rows (about 11.3 MB) in one 200 response, and `?tickers=spy,aapl,qqq` returned 3 rows in one response.
- Tiingo counts by request (50/hour, 1,000/day) and also caps unique symbols (500/month) and bandwidth (1 GB/month). — [Tiingo pricing](https://www.tiingo.com/about/pricing)
- Twelve Data batches cost one credit per symbol, with 8 credits/min and 800/day on free. — [Twelve Data support](https://support.twelvedata.com/en/articles/5203360-batch-api-requests), [Twelve Data pricing](https://twelvedata.com/pricing)
- Alpha Vantage bulk quotes take up to 100 symbols per call but are premium only. — [Alpha Vantage premium](https://alphavantage.co/premium) (via search snippet)

### Inferences
- Tiingo docs do not say whether a multi-ticker `/iex` call counts as one request. It is one HTTP request, and its rate limits count requests, so it most likely counts as one. Unique-symbol counting may still apply per ticker.
- Alpaca's multi-symbol snapshot endpoint exists in its v2 API, but this session did not confirm it from docs (see Gaps).

### Gaps
- Alpaca's multi-symbol snapshot/latest endpoint limits were not checked in the docs this session.
- Whether Tiingo counts every ticker in an all-ticker call toward the 500 unique symbols/month: not documented.

## 3. Crypto (BTC, ETH, SOL): free daily and live sources

### Takeaway
Crypto is well covered for free with no key: Coinbase Exchange REST and WebSocket, Coinbase Advanced Trade public market endpoints, Kraken public REST, Binance's market-data mirror `data-api.binance.vision`, Binance.US, and keyless CoinGecko. All of these returned live prices from this US-hosted session. The main `api.binance.com` blocks US locations (HTTP 451), so it would fail from GitHub Actions (US runners). Every exchange source reports only its own exchange's volume; CoinGecko aggregates across exchanges.

### Cited Findings
- Coinbase Exchange public endpoints are throttled by IP: 10 requests/second, bursts up to 15, then `429 Too Many Requests`. — [Coinbase Exchange rate limits](https://docs.cdp.coinbase.com/exchange/rest-api/rate-limits)
- Live test, no key: `api.exchange.coinbase.com/products/BTC-USD/ticker` returned 200 with price, bid/ask, 24h volume and a nanosecond timestamp (BTC 47,203.69 at 2026-12-19 14:35 UTC). `api.coinbase.com/api/v3/brokerage/market/products/BTC-USD/ticker` (Advanced Trade public) also returned 200 with no key. — test calls from this session
- Live test: Kraken `/0/public/Ticker?pair=XBTUSD,ETHUSD,SOLUSD` returned all 3 pairs in one call, with last price, bid/ask, volume and today/24h OHLC. — test call from this session
- Live test: `api.binance.com/api/v3/ticker/price` returned HTTP 451: "Service unavailable from a restricted location according to 'b. Eligibility' in https://www.binance.com/en/terms". `data-api.binance.vision/api/v3/ticker/price?symbols=[...]` returned BTCUSDT and ETHUSDT in one call, and `api.binance.us` returned 200. — test calls from this session
- CoinGecko Demo plan (free key): about 30 calls/min per the docs (pricing pages now say 100/min, so sources conflict), 10,000 credits/month, attribution required. There is also a keyless public API. — [CoinGecko rate-limit docs](https://docs.coingecko.com/docs/common-errors-rate-limit), [CoinGecko pricing](https://www.coingecko.com/en/api/pricing). Live test: keyless `/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd` returned all three in one call.
- Alpaca historical crypto data needs no authentication. — [Alpaca Market Data docs](https://docs.alpaca.markets/docs/about-market-data-api)

### Inferences
- Coinbase is already the daily source and can also supply live prices: one ticker call per coin, or one WebSocket `ticker` subscription for BTC-USD, ETH-USD and SOL-USD, all free with no key. Kraken is the best free cross-check: one call covers all 3 pairs.
- Avoid `api.binance.com` from GitHub Actions. `data-api.binance.vision` worked from a US IP in this test, but Binance's terms about restricted locations may still apply. Binance stopped serving Singapore users in 2022 (not re-verified this session).

### Gaps
- Coinbase and Kraken WebSocket connection and subscription limits, and their display or redistribution terms for a public paper-trading site: not fetched.
- CryptoCompare/CoinDesk Data free tier: not researched this session (we ran out of research calls).
- CoinGecko attribution wording and its exact current per-minute limit: conflicting, not resolved.
