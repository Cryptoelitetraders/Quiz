# TradingView, Google Finance, Yahoo Finance and Nasdaq as a price feed for paper-trading bots (as of December 2026)

Context: automated nightly job pulling daily OHLCV for US stocks, ETFs and crypto into a public paper-trading research site (no real orders). The user is in Singapore. The site already embeds the free TradingView Advanced Chart widget.

## TradingView: is there an official data API, and what do the terms allow (APIs, webhooks, unofficial libraries)?

### Takeaway
No. TradingView has no official API for developers to pull price or OHLCV data out. Its developer products (Charting Library / Advanced Charts, Trading Platform, Broker REST API) all work the other way round: you supply the data to TradingView's charts. Its Terms of Use explicitly forbid scraping, undocumented endpoints, "automated trading", "price referencing", building products on TradingView content, and commercial use without a separate agreement. So TradingView cannot legitimately be the bots' data source. It can stay as the chart/technical-analysis display layer for humans.

### Cited Findings
**What the developer products actually are**
- The Charting Library / Advanced Charts "does not provide any market data. You must connect the library to your own data source or a third-party provider." Data comes in through a Datafeed API or UDF backend that you build. — [TradingView Charting Library FAQ](https://www.tradingview.com/charting-library-docs/latest/getting_started/Frequently-Asked-Questions/); [Connecting data](https://www.tradingview.com/charting-library-docs/latest/connecting_data/)
- In the Datafeed API, the library calls your `getBars` method to fetch historical bars. In other words, TradingView's charts pull data from you, not the reverse. — [Datafeed API docs](https://in.tradingview.com/charting-library-docs/v27/connecting_data/Datafeed-API)
- Advanced Charts is described as a standalone, free library "you download, host on your servers, connect your data, and use in your site or app for free." — [TradingView free charting libraries](https://www.tradingview.com/free-charting-libraries/)
- According to the official docs, the license allows the library on public websites only. A third-party blog says access requires an application approved by TradingView, which then grants access to a private GitHub repo. — [Charting Library FAQ](https://www.tradingview.com/charting-library-docs/latest/getting_started/Frequently-Asked-Questions/); [dashdevs blog (secondary)](https://dashdevs.com/blog/tradingview-api-integration/)
- The TradingView REST API is a spec that *brokers implement* so that TradingView can connect to them for trading. It is not a data-out API for independent developers. — [TradingView REST API Specification for Brokers](https://tradingview.com/rest-api-spec); [Broker integration overview](https://de.tradingview.com/broker-api-docs/integration-overview)
- A third-party guide reports that TradingView's support states it has no data API "as of now". I could not verify that wording on a tradingview.com page. — [search summary of pineify guide (secondary)](https://pineify.app/resources/blog/does-tradingview-have-an-api-comprehensive-guide-to-tradingviews-api-offerings)

**Terms of Use (tradingview.com/policies, © 2026 version; no "last updated" date shown)**
- Section 12(a) prohibits "any robot, spider, scraper, crawler, data mining tool, or other automated means … including by accessing or querying internal or undocumented endpoints or real-time data feeds". The only exemption is "access through official TradingView APIs or other interfaces that we expressly make available for that purpose". — [TradingView Terms of Use](https://www.tradingview.com/policies/)
- Section 3: content and market data are "licensed for exclusive display-only use", limited to personal or internal business purposes. Prohibited non-display uses include "any form of automated trading, automated order generation, price referencing" and order verification. — [TradingView Terms of Use](https://www.tradingview.com/policies/)
- Section 3 also prohibits "creating products or services based on TradingView content" and any processing of that content. It bars third parties from operating products that use TradingView data for non-display purposes. It states "we do not permit commercial usage of any of our services or APIs" unless a separate agreement allows it. — [TradingView Terms of Use](https://www.tradingview.com/policies/)
- Section 3 forbids redistribution: "sublicensing, assigning, transferring, selling, loaning, or any distribution of TradingView content". Section 27.3 forbids redistributing or making available any data. — [TradingView Terms of Use](https://www.tradingview.com/policies/)
- Section 3 says charts, alerts **and webhooks** fall under the display-only license. Webhook features are "intended solely for permissible uses", and advertising the use of webhooks for prohibited purposes is banned. — [TradingView Terms of Use](https://www.tradingview.com/policies/)
- A newer section (27) covers a TradingView MCP Server. It is limited to "your own personal, non-commercial use". It bans incorporating its output into "any product, service, report, newsletter, signal service, website or application" and bans "connecting any alert created or modified through the MCP Server to a webhook, bot or other system". — [TradingView Terms of Use](https://www.tradingview.com/policies/)
- Section 12(c) bans using content to train or test AI/ML models. Enforcement can include blocking, account termination and damages. — [TradingView Terms of Use](https://www.tradingview.com/policies/)

**Pine Script alerts plus webhooks**
- Webhook notifications are included in the paid plans Essential ($12.95/mo), Plus ($29.95), Premium ($59.95) and Ultimate ($199.95), at annual-billing "special prices". They are not in Basic (free). — [TradingView pricing](https://www.tradingview.com/pricing/)
- Alert caps: Basic has 3 price alerts and no technical alerts. Essential has 20/20, Plus 100/100, Premium 400/400 and Ultimate 1,000/1,000. Alerts expire after 1 month (Basic) or 2 months (Essential/Plus); Premium and Ultimate alerts have no expiry. — [TradingView pricing](https://www.tradingview.com/pricing/)
- Webhook mechanics: 2FA is required. The request is an HTTP POST to ports 80/443 only. A message that is valid JSON is sent as application/json, anything else as text/plain. Requests time out after 3 seconds. No IPv6. Requests come from 4 fixed IPs (52.89.214.238, 34.212.75.30, 54.218.53.128, 52.32.178.7). — [About webhooks](https://www.tradingview.com/support/solutions/43000529348-about-webhooks/)
- On reliability, TradingView itself warns that "webhooks may occasionally fail to reach the specified URL" (check the "Webhook status" column in the alert log). The help page does not document rate limits. — [About webhooks](https://www.tradingview.com/support/solutions/43000529348-about-webhooks/)

**Unofficial "TradingView API" services**
- Services such as Apify's "TradingView API", tradingviewapi.com, ScrapingBee's TradingView scraper and the open-source mathieu2301/tradingview-api library exist. Apify states it is "not affiliated with, endorsed by, or sponsored by TradingView". — [Apify TradingView API](https://apify.com/api/tradingview-api); [tradingviewapi.com](https://tradingviewapi.com/); [ScrapingBee](https://www.scrapingbee.com/scrapers/tradingview-api/); [mathieu2301/tradingview-api](https://docsearch.algolia.com/mcp/docs/repo/mathieu2301/tradingview-api)
- These services use internal or undocumented endpoints or websockets, which Section 12(a) explicitly prohibits, and Section 12(e) also bans tools that enable such scraping. — [TradingView Terms of Use](https://www.tradingview.com/policies/)

### Inferences
- Pulling OHLCV from TradingView by any route would breach the terms on several counts: scraping or undocumented endpoints, non-display "price referencing" by bots, building a product on TradingView content, and commercial use.
- Webhooks: sending your *own* signals out is a documented feature. But the terms put webhooks under the display-only license and ban "price referencing" and automated trading uses. Using Pine alerts to push prices into a bot engine that publishes results on a website is at best a grey area and most likely prohibited. Even ignoring the terms, it is a poor data pipe. It needs a paid plan, is capped at 20 to 1,000 alerts, has no backfill or history, fires only when conditions trigger, alerts expire on lower plans, and TradingView says deliveries can fail. It is not a dependable nightly OHLCV feed.
- Unofficial libraries can break whenever TradingView changes internals, and the account can be banned. Not suitable for a stability-focused design.
- Best fit: keep TradingView as the human-facing chart and technical-analysis layer (widget). Feed the bots from a licensed API. If the site later wants TradingView-quality charts of the *bots'* data, Advanced Charts (free, public sites, your own datafeed) is the sanctioned route.

### Gaps
- I could not retrieve the text of the Charting Library / Advanced Charts license agreement itself. Secondary sources conflict on whether commercial use is free.
- No official TradingView statement on webhook rate limits was found.
- A formal "data partner" programme exists in the sense that exchanges and vendors supply data *to* TradingView. I found no route by which a third party can license data *out* of TradingView.

## What can the free TradingView embedded widgets do, and are there licensing limits on a commercial site?

### Takeaway
The free Advanced Chart widget is for display only. Visitors can use TradingView's indicators and drawing tools interactively, but the widget does not expose data to the site, cannot run custom Pine scripts, and requires TradingView attribution to be kept. It suits the human TA view, not bot input.

### Cited Findings
- TradingView describes the Advanced Chart widget as "a free and powerful chart for you to easily embed" in any website, with "a ton of different customization options", configured through a point-and-click constructor. — [Advanced Chart widget docs](https://www.tradingview.com/widget-docs/widgets/charts/advanced-chart/)
- Custom Pine scripts cannot be added to widgets ("not possible to add pine scripts to widgets at this time"). The workaround is to publish an idea containing the script and embed that. Settings beyond the constructor require contacting TradingView. — [Widget FAQ: General](https://www.tradingview.com/widget-docs/faq/general/)
- Attribution text, links and the TradingView logo can be removed or changed only by contacting TradingView ("There are several options, contact us using this form"). — [Widget FAQ: General](https://www.tradingview.com/widget-docs/faq/general/)
- Terms Section 4: products used outside TradingView, widgets included, must keep attribution "as originally designed". Any attribution text must be at least 10 pt. Breaches can lead to permanent bans. — [TradingView Terms of Use](https://www.tradingview.com/policies/)

### Inferences
- The widget's built-in indicators (the standard library, such as MA, RSI, MACD and Bollinger bands), drawing tools and volume pane let visitors do manual TA on the widget's own data. But that data stays inside TradingView's iframe, and the site cannot read it.
- A non-monetised research site embedding the widget with attribution intact is the intended use case. Any plan to remove branding or monetise heavily should be cleared with TradingView.

### Gaps
- The widget docs page did not list the exact JSON configuration keys (e.g. `studies`, `hide_volume`, `allow_symbol_change`, `hide_side_toolbar`) in fetched form. Whether drawings persist for anonymous visitors was not confirmed.
- No explicit widget clause on "commercial websites" was found beyond the attribution rules.

## Google Finance: is there an API, and can GOOGLEFINANCE in Sheets feed an automated job?

### Takeaway
No. Google Finance has no public API. GOOGLEFINANCE() works only inside the Sheets UI. Its historical data cannot be read through the Sheets API or Apps Script, its quotes may be delayed up to 20 minutes, and it is labelled informational and not for trading. It is unsuitable as an automated nightly feed.

### Cited Findings
- "Historical data cannot be downloaded or accessed via the Sheets API or Apps Script"; attempting it returns #N/A. — [Google Docs Editors Help: GOOGLEFINANCE](https://support.google.com/docs/answer/3093281)
- Quotes "may be delayed up to 20 minutes". Data is provided as-is for informational purposes, not for trading or advice, and professional use may need third-party licensing. — [GOOGLEFINANCE help](https://support.google.com/docs/answer/3093281)
- Other limits: English only, no coverage of most international exchanges, missing attributes for some symbols, and dates treated as noon UTC, which can shift data by a day. — [GOOGLEFINANCE help](https://support.google.com/docs/answer/3093281)

### Inferences
- Getting around the restriction (scraping sheet output or exporting CSVs) would work against Google's explicit block and could break at any time. It is not a stable foundation.

### Gaps
- The help page does not mention crypto support. Whether GOOGLEFINANCE reliably covers crypto (e.g. "BTCUSD") in 2026 was not verified.
- I did not find a 2026 statement on any Google Finance API. As far as I found, none has existed since the Google Finance API was retired around 2011 (from training knowledge, not re-verified here).

## Yahoo Finance: is there an official API in 2026, what is the status of the query1/query2 endpoints, and what do the terms say?

### Takeaway
There is no official Yahoo Finance data API. The query1/query2 `v8/finance/chart` endpoints that yfinance and similar tools use are undocumented. They have a history of 401/429 crumb and rate-limit breakages (heavy in 2025), and Yahoo's Terms of Service forbid automated data collection, commercial reuse and building data feeds without written permission.

### Cited Findings
- Yahoo ToS Section 2(d)(9) prohibits trying to "access or collect data … from our Services using any automated means" without express prior permission. — [Yahoo Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
- Section 2(d)(10) bars using Yahoo material to create "a database, archive, mobile application, data feed, widget or any other aggregated data source" that substitutes for Yahoo's services or its data providers' offerings. — [Yahoo Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
- Section 2(e): no access or reuse "for any commercial purpose" unless stated otherwise. Section 2(h): no reproducing or distributing content without written permission. Section 2(m) restricts "high volume activity without our prior written consent". The ToS names Yahoo Finance LLC as the US provider of Yahoo Finance, and the text references versions dated 15 May 2025 and 2 January 2026. — [Yahoo Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
- Yahoo Developer API Terms (which cover official Yahoo APIs, none of which is a Finance price API) allow rate limits "at Yahoo's absolute and sole discretion", ban using the APIs to "derive income", and allow Yahoo to discontinue APIs at any time. — [Yahoo Developer API Terms](https://legal.yahoo.com/us/en/yahoo/terms/product-atos/apiforydn/index.html)
- Reliability: a yfinance GitHub issue logs 429 "Too Many Requests" errors on both the getcrumb and v8 chart endpoints in February 2025. Other issues show 429s during the cookie/crumb handshake in yfinance 0.2.5x. — [yfinance issue #2297](https://github.com/ranaroussi/yfinance/issues/2297); [yfinance issue #2480](https://github.com/ranaroussi/yfinance/issues/2480); [yfinance issue #2128](https://github.com/ranaroussi/yfinance/issues/2128)
- Users report the same chart URL working in a browser but returning 429 from scripts or apps, which points to bot detection rather than simple volume limits. — [Portfolio Performance forum](https://forum.portfolio-performance.info/t/yahoo-finance-to-many-requests-getting-errors-on-updates-desktop-only/32780)
- Guides describe yfinance as wrapping unofficial endpoints that "Yahoo can change without notice", which breaks the library until a fix ships. Scraping vendors advertise crumb refresh, 429 back-off and IP rotation to keep working. — [Scrapfly guide](https://scrapfly.io/blog/posts/guide-to-yahoo-finance-api); [Apify Yahoo Finance scraper](https://apify.com/solidscrape/yahoo-finance-scraper)
- Older history: Yahoo returned 403s to scripted historical downloads in March 2021. — [MathWorks Answers](https://ch.mathworks.com/matlabcentral/answers/765901-why-do-i-get-403-message-when-trying-to-download-stock-historical-data-from-yahoo-from-3-5-21-befor)

### Inferences
- Yahoo is free and covers stocks, ETFs and crypto (e.g. BTC-USD), but a nightly bot job against it breaches the ToS (automated collection plus commercial or public display) and is fragile. Fine as a manual cross-check, not as the single source of truth.

### Gaps
- I found no specific 2026 outage report for query1/query2 in this pass. Current status should be checked against the latest yfinance issues and releases.

## Nasdaq: is api.nasdaq.com an official public API, and which Nasdaq Data Link datasets give US equity/ETF daily prices?

### Takeaway
api.nasdaq.com (e.g. `/api/quote/{SYM}/historical`) is the undocumented backend of the nasdaq.com website, not a published developer API. It is unsupported and can change or block clients without notice. Nasdaq's official programmatic route is Nasdaq Data Link (formerly Quandl). The free WIKI EOD dataset stopped updating in 2018, so current US equity/ETF daily prices there are paid (e.g. Sharadar SEP/SFP). Nasdaq does not cover crypto prices in a way that fits this use.

### Cited Findings
- Public code calling api.nasdaq.com builds requests against internal quote/chart URLs with assetclass and date parameters, with no key or documentation. This marks it as an internal, unsupported endpoint. — [GitHub gist using api.nasdaq.com](https://gist.github.com/dragosthealex/cb3bb24628d278f068b6811ac04329d9); [anysite.io Nasdaq quotes-history wrapper](https://docs.anysite.io/api-reference/nasdaq/nasdaqquoteshistory)
- A 403 report exists on the Nasdaq Data Link Python client's issue tracker, with no cause given. — [Nasdaq/data-link-python issues](https://issues.ecosyste.ms/hosts/GitHub/repositories/Nasdaq%2Fdata-link-python/issues)
- Nasdaq Data Link is Nasdaq's official data API and marketplace product. — [Nasdaq Data Link product page](https://www.nasdaq.com/products/data/data-link); [Data Link API](https://www.nasdaq.com/solutions/data-link-api)
- The free WIKI US EOD dataset stopped updating on 11 April 2018. Current US equity coverage is paid. Sharadar is cited at roughly US$9 to 39/month for personal use, with professional pricing on quote. This is a third-party estimate. — [marketparquet comparison (secondary)](https://marketparquet.com/vs/quandl)
- Sharadar publishes daily end-of-day prices on Data Link as SEP (US stocks) and SFP (funds/ETFs), split- and dividend-adjusted, described as survivorship-bias-free back to 1998. Pricing is visible only after sign-in. — [FindMyMoat on Sharadar (secondary)](https://www.findmymoat.com/tools/sharadar-nasdaq-data-link); [marketparquet (secondary)](https://marketparquet.com/vs/quandl)

### Inferences
- The site should not rely on scraping api.nasdaq.com: it is undocumented, has no SLA, and nasdaq.com's terms page was unreachable (HTTP 503) when checked, so permission cannot be shown.
- Nasdaq Data Link (Sharadar) is a legitimate, stable EOD equity/ETF source if paid. But personal-use licences typically exclude public display, and it has no crypto, so it cannot be a *single* source for stocks, ETFs and crypto.

### Gaps
- No 2026 reports of api.nasdaq.com outages or blocking were found (no evidence either way).
- nasdaq.com Terms of Use returned HTTP 503, so the exact clauses on automated access and redistribution are unverified.
- Exact current Sharadar prices, licence tiers and whether public website display is allowed under personal plans could not be confirmed (dataset page did not render; pricing is behind login). Whether a QuoteMedia EOD dataset is still sold on Data Link was not confirmed.
