# Adds daily volume to the cached price file: Yahoo chart data for US listings, Coinbase candles for coins.
import json, subprocess, time, datetime as dt, sys
raw = json.load(open('prices10.json'))
def get(url):
    for a in range(5):
        r = subprocess.run(['curl', '-sS', '-m', '60', '-A', 'Mozilla/5.0', url], capture_output=True, text=True)
        try: return json.loads(r.stdout)
        except Exception: time.sleep(2*(a+1))
    raise RuntimeError('failed '+url[:80])
problems = []; mism = []
now = int(time.time())
for n, (s, bars) in enumerate(raw.items()):
    vol = {}
    try:
        if s.startswith('COINBASE:'):
            pair = s.split(':')[1]; end = now
            while end > now-3700*86400:
                iso = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                for r in get(f'https://api.exchange.coinbase.com/products/{pair}/candles?granularity=86400&start={iso(end-290*86400)}&end={iso(end)}'):
                    vol[dt.datetime.fromtimestamp(r[0], dt.timezone.utc).strftime('%Y-%m-%d')] = r[5]
                end -= 290*86400; time.sleep(0.3)
        else:
            t = s.split(':')[1].replace('.', '-')
            d = get(f'https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=1483228800&period2={now}&interval=1d')['chart']['result'][0]
            off = d['meta']['gmtoffset']; q = d['indicators']['quote'][0]; mine = {b['date']: b['close'] for b in bars}; bad = k = 0
            for i, ts in enumerate(d['timestamp']):
                day = dt.datetime.fromtimestamp(ts+off, dt.timezone.utc).strftime('%Y-%m-%d'); vol[day] = q['volume'][i]
                if day in mine and q['close'][i]:
                    k += 1; bad += abs(q['close'][i]/mine[day]-1) > 0.01
            if bad: mism.append(f'{s} {bad}/{k}')
            time.sleep(0.25)
        miss = 0
        for b in bars:
            v = vol.get(b['date'])
            if v and v > 0: b['volume'] = v
            else: miss += 1
        if miss > 5: problems.append(f'{s} missing {miss}')
    except Exception as e: problems.append(f'{s} {e}')
    if n % 20 == 0: print(n, s, flush=True)
json.dump(raw, open('prices10v.json', 'w'))
print('done', len(raw), 'problems', problems); print('close mismatches >1%:', mism or 'none')
print(raw['AMEX:SPY'][-1], raw['COINBASE:BTC-USD'][-1])
