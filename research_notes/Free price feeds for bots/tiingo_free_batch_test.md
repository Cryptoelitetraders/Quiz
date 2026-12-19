# Hands-on test: Tiingo free plan batch endpoint (19 Dec 2026)

Tested with the project's own Tiingo token on the FREE plan (not Power).

## Test
- Request: `GET https://api.tiingo.com/iex/?tickers=<all 124 US tickers, comma-separated>` with header `Authorization: Token <key>`.
- Run on 19 Dec 2026 (Saturday), after the 18 Dec close.

## Result
- ONE request returned 124 rows, one per ticker, timestamp 2026-12-18T21:00:00Z (the 4 pm New York close).
- Each row had open, high, low, tngoLast (the close), volume and prevClose.
- Compared against the same day's bar from the daily endpoint (`/tiingo/daily/{t}/prices`) downloaded earlier for all 124 tickers: **124 of 124 matched exactly** on open, high, low, close and volume. 0 mismatches.
- So the volume in the batch reply after the close is the full all-exchange daily volume (e.g. SPY 101,760,998, the same as the daily endpoint and within about 0.03% of Yahoo's consolidated figure, checked earlier), not IEX-only volume.
- SPY's prevClose was 716.837 (adjusted for the 2.3365 dividend paid that day; raw close 18 Dec was different), so prevClose shows when an adjustment happened.

## What this means
- The nightly update for all 124 US tickers needs **1 request** on the free plan, not 124. The free plan allows 50 an hour and 1,000 a day.
- The full 995-day history (from 3 Jan 2023) for all 124 tickers has already been downloaded on the free plan (it took about 3.5 hours at the hourly limit). It only needs doing once if stored.
- Dividends and splits change past adjusted prices. A ticker with a dividend or split that day (daily-endpoint divCash > 0 or splitFactor ≠ 1, or prevClose different from the stored last close) needs its history re-downloaded: usually 0 to 5 tickers a night, well within 50 an hour.
- The bot check run on the free-plan download (all 124 listings, 995 days each, volume on all) worked end to end: 10 new calls from active bots and none from retired bots.
- Caveats: the batch reply must be read after the close (and on non-trading days it repeats the last session; check the timestamp date). The licence terms are the same as for paid personal plans: Power is also personal use, so paying $30 does not fix the public-display question.
