# Elliott / Fibonacci / volume / top-down trend add-ons, tested as filters on the existing rules.
# Every feature uses only bars up to the signal bar. Each bucket is compared with the base rule
# and with random thinning (same number of trades drawn at random from the base). Research only.
import json, random, bisect, sys
from rules import *
rng = random.Random(11)
mean = lambda v: sum(v)/len(v) if v else float('nan')
pct = lambda x: 'n/a' if x != x else f'{100*x:+.2f}%'

# ---- volume series ----
for s, bars in raw.items():
    d = D[s]; d.dv = [(b.get('volume') or 0)*b['close'] or None for b in bars]
    w = W[s]; w.v = []
    for a, b in zip(w.d0, w.d1):
        x = [v for v in d.dv[a:b+1] if v]; w.v.append(sum(x) if x else None)
    d.atr14 = atr(d.h, d.l, d.c, 14)
    # completed months: (month, last close)
    d.months = []
    for i, x in enumerate(d.dates):
        m = x[:7]
        if d.months and d.months[-1][0] == m: d.months[-1] = (m, d.c[i])
        else: d.months.append((m, d.c[i]))
    d.mix = {m: k for k, (m, _) in enumerate(d.months)}

# ---- confirmed swings (no hindsight): (kind, index of extreme, index confirmed, price) ----
def swings(c, a, K):
    ev = []; mode = None
    for i in range(len(c)):
        if a[i] is None: continue
        if mode is None: hi = lo = c[i]; hi_i = lo_i = i; mode = 'both'; continue
        if mode == 'both':
            if c[i] > hi: hi, hi_i = c[i], i
            if c[i] < lo: lo, lo_i = c[i], i
            if c[i] <= hi-K*a[i]: ev.append(('H', hi_i, i, hi)); mode = 'down'; lo, lo_i = c[i], i
            elif c[i] >= lo+K*a[i]: ev.append(('L', lo_i, i, lo)); mode = 'up'; hi, hi_i = c[i], i
        elif mode == 'up':
            if c[i] > hi: hi, hi_i = c[i], i
            elif c[i] <= hi-K*a[i]: ev.append(('H', hi_i, i, hi)); mode = 'down'; lo, lo_i = c[i], i
        else:
            if c[i] < lo: lo, lo_i = c[i], i
            elif c[i] >= lo+K*a[i]: ev.append(('L', lo_i, i, lo)); mode = 'up'; hi, hi_i = c[i], i
    return ev
SW = {}
def sw(s, tf, K):
    k = (s, tf, K)
    if k not in SW:
        x = D[s] if tf == 'd' else W[s]; ev = swings(x.c, x.atr14 if tf == 'd' else x.atr, K)
        SW[k] = (ev, [e[2] for e in ev])
    return SW[k]
def known(s, tf, K, i):
    ev, conf = sw(s, tf, K); return ev[:bisect.bisect_right(conf, i)]

# hindsight check: swings from truncated history must equal the same-dated swings from full history
def truncation_check():
    bad = 0
    for s in rng.sample(list(D), 12):
        d = D[s]; full = swings(d.c, d.atr14, 3)
        for cut in (900, 1500, 2100):
            part = swings(d.c[:cut], d.atr14[:cut], 3)
            if part != [e for e in full if e[2] < cut]: bad += 1
    print('truncation check, mismatches:', bad)

# ---- features at a signal ----
def heavy(s, i, top=5, n=50):
    d = D[s]; win = d.dv[i-n+1:i+1]
    if i < n or not all(win): return None
    return sum(1 for v in win if v > d.dv[i]) < top
def depth(s, i, K=3):
    ev = known(s, 'd', K, i); lows = [e for e in ev if e[0] == 'L']
    if not lows: return None
    L = lows[-1]
    if ev[-1][0] == 'L' and False: pass
    d = D[s]; top = max(d.c[L[1]:i+1])
    if top <= L[3]: return None
    return (top-d.c[i])/(top-L[3])
def depth_bucket(x): return None if x is None else ('<38.2%' if x < .382 else '38.2-61.8%' if x < .618 else '61.8-100%' if x <= 1 else '>100%')
def week_before(s, day):  # index of the last completed week before the week containing day
    y, wk, _ = date.fromisoformat(day).isocalendar(); k = W[s].ix.get((y, wk))
    return None if k is None else k-1
def weekly_up(s, wi):
    w = W[s]
    if wi is None or wi < 34 or not ok(w.s30[wi], w.s30[wi-4]): return None
    return w.c[wi] > w.s30[wi] > w.s30[wi-4]
def monthly_up(s, day):  # completed months only
    d = D[s]; k = d.mix.get(day[:7])
    if k is None or k < 11: return None
    closes = [c for _, c in d.months[k-10:k]]
    return closes[-1] > mean(closes)
def monthly_breakout(s, day):  # last completed month closed at a 12-month high
    d = D[s]; k = d.mix.get(day[:7])
    if k is None or k < 13: return None
    closes = [c for _, c in d.months[k-12:k]]
    return closes[-1] >= max(closes)
def wvol(s, i, a, b):
    x = W[s].v[i-a:i-b+1] if i-a >= 0 else []
    return mean(x) if x and all(x) else None
def quiet26(s, i):
    a, b = wvol(s, i, 25, 0), wvol(s, i, 77, 26); return None if a is None or b is None else a <= b
def drying(s, i):
    a, b = wvol(s, i, 3, 0), wvol(s, i, 7, 4); return None if a is None or b is None else a < b
def climax(s, i, back=8, mult=2.0):
    w = W[s]; seen = False
    for j in range(i-back, i+1):
        base = wvol(s, j-1, 9, 0)
        if base is None or not w.v[j]: return None
        seen = seen or w.v[j] >= mult*base
    return seen
def breakout_vol(s, i, mult=1.5):
    base = wvol(s, i-1, 9, 0); v = W[s].v[i]
    return None if base is None or not v else v >= mult*base
def leg_number(s, i, K=2):
    ev = known(s, 'w', K, i); lows = [e for e in ev if e[0] == 'L' and e[1] >= i-104]
    if not lows: return None
    base = min(lows, key=lambda e: e[3])
    return 1+sum(1 for e in ev if e[0] == 'H' and e[1] > base[1])
def abc(s, i, K=2):
    w = W[s]; lo = max(0, i-51); top_i = max(range(lo, i+1), key=lambda j: w.c[j])
    ev = known(s, 'w', K, i); hs = [e for e in ev if e[0] == 'H' and e[1] >= top_i]
    n = max(1, len(hs)); fib = None
    if len(hs) == 2:
        l1 = [e for e in ev if e[0] == 'L' and hs[0][1] < e[1] < hs[1][1]]
        if l1:
            a = 1-l1[0][3]/hs[0][3]; c2 = 1-min(w.c[hs[1][1]:i+1])/hs[1][3]
            fib = a > 0 and .618 <= c2/a <= 1.618
    return n, fib
def coin_vol(s, i):
    d = D[s]
    if i < 36 or not all(d.dv[i-34:i+1]): return None
    now = sum(d.dv[i-6:i+1]); prior = mean([sum(d.dv[i-6-7*k:i+1-7*k]) for k in range(1, 5)])
    return now >= 1.25*prior

# ---- evaluation ----
ROWS = []
def show(base, trades, label, flag, N=2000):
    """flag(t) -> True/False/None. Prints the bucket where flag is True against the base and random thinning."""
    sub = [t for t in trades if flag(t) is True]; rest = [t for t in trades if flag(t) is False]
    net = [t['net'] for t in trades]; m = mean([t['net'] for t in sub]); k = len(sub)
    if k < 5: print(f'  {label:44s} n={k:4d} (too few)'); return
    p = sum(1 for _ in range(N) if mean(rng.sample(net, k)) >= m)/N
    h = lambda v, a: mean([t['net'] for t in v if (t['ed'] < MID) == a])
    row = dict(base=base, label=label, n=k, of=len(trades), net=m, win=mean([t['net'] > 0 for t in sub]), h1=h(sub, True), h2=h(sub, False), rest=mean([t['net'] for t in rest]), nrest=len(rest), rh1=h(rest, True), rh2=h(rest, False), p=p)
    ROWS.append(row)
    print(f"  {label:44s} n={k:4d} win={100*row['win']:.0f}% net={pct(m)} H1={pct(row['h1'])} H2={pct(row['h2'])} | rest n={len(rest):4d} net={pct(row['rest'])} H1={pct(row['rh1'])} H2={pct(row['rh2'])} | p={p:.3f}")
def head(name, trades):
    net = [t['net'] for t in trades]; h = lambda a: mean([t['net'] for t in trades if (t['ed'] < MID) == a])
    print(f"\n== {name}: n={len(trades)} win={100*mean([x > 0 for x in net]):.0f}% net={pct(mean(net))} H1={pct(h(True))} H2={pct(h(False))}")
def topdown(base, trades, wk):  # wk(t) -> weekly index to judge the weekly trend at
    show(base, trades, 'monthly trend up', lambda t: monthly_up(t['sym'], t['sd']))
    show(base, trades, 'monthly trend down', lambda t: None if monthly_up(t['sym'], t['sd']) is None else not monthly_up(t['sym'], t['sd']))
    show(base, trades, 'monthly close at 12-month high', lambda t: monthly_breakout(t['sym'], t['sd']))
    show(base, trades, 'weekly trend up', lambda t: weekly_up(t['sym'], wk(t)))
    def both(t):
        a, b = monthly_up(t['sym'], t['sd']), weekly_up(t['sym'], wk(t)); return None if a is None or b is None else a and b
    show(base, trades, 'monthly and weekly both up', both)
    spy = FUNDS3[0]
    show(base, trades, 'market (SPY) monthly trend up', lambda t: monthly_up(spy, t['sd']))

truncation_check()
n_sw = [len(sw(s, 'd', 3)[0]) for s in D]; n_ww = [len(sw(s, 'w', 2)[0]) for s in D]
print(f'confirmed swings per listing: daily K=3 mean {mean(n_sw):.0f}, weekly K=2 mean {mean(n_ww):.0f}')
print('listings with volume on >95% of bars:', sum(1 for s in D if sum(1 for v in D[s].dv if v) > .95*len(D[s].dv)), 'of', len(D))

# ---- weekly rules from the five-year test ----
def weekly_trades(name):
    tr = RULES[name].trades()
    for t in tr: t['sd'] = W[t['sym']].end[t['i']]
    return tr
L1 = weekly_trades('L1 oversold turn-up (no stop)'); head('L1 weekly oversold turn-up', L1)
show('L1', L1, 'quiet half-year (26w vol <= prior 52w)', lambda t: quiet26(t['sym'], t['i']))
show('L1', L1, 'drying up (4w vol < prior 4w)', lambda t: drying(t['sym'], t['i']))
show('L1', L1, 'climax week seen (2x 10w avg, last 8w)', lambda t: climax(t['sym'], t['i']))
show('L1', L1, 'signal week heavy (1.5x 10w avg)', lambda t: breakout_vol(t['sym'], t['i']))
for n in (1, 2, 3): show('L1', L1, f'{n} down-leg{"s" if n > 1 else ""} since 52w high' + (' (A only)' if n == 1 else ' (A-B-C)' if n == 2 else ' (five down)'), lambda t, n=n: (abc(t['sym'], t['i'])[0] == n) if n < 3 else abc(t['sym'], t['i'])[0] >= 3)
show('L1', L1, 'A-B-C with C = 0.618-1.618 x A', lambda t: abc(t['sym'], t['i'])[1])
topdown('L1', L1, lambda t: t['i'])

L4 = weekly_trades('L4 weekly new-high trend'); head('L4 weekly new-high trend', L4)
show('L4', L4, 'breakout week vol >= 1.5x 10w avg', lambda t: breakout_vol(t['sym'], t['i']))
show('L4', L4, 'breakout week vol >= 2.0x 10w avg', lambda t: breakout_vol(t['sym'], t['i'], 2.0))
show('L4', L4, 'up-leg 1 or 2 (possible wave 1 or 3)', lambda t: None if leg_number(t['sym'], t['i']) is None else leg_number(t['sym'], t['i']) <= 2)
show('L4', L4, 'up-leg 3 (possible wave 5)', lambda t: None if leg_number(t['sym'], t['i']) is None else leg_number(t['sym'], t['i']) == 3)
show('L4', L4, 'up-leg 4 or later', lambda t: None if leg_number(t['sym'], t['i']) is None else leg_number(t['sym'], t['i']) >= 4)
show('L4', L4, 'quiet half-year (26w vol <= prior 52w)', lambda t: quiet26(t['sym'], t['i']))
topdown('L4', L4, lambda t: t['i']-1)

# ---- daily rules ----
def daily_trades(name):
    tr = RULES[name].trades()
    for t in tr: t['sd'] = D[t['sym']].dates[t['i']]
    return tr
def daily_block(tag, title, tr):
    head(title, tr)
    show(tag, tr, 'heavy volume day (top 5 of 50)', lambda t: heavy(t['sym'], t['i']))
    show(tag, tr, 'very heavy (top 2 of 50)', lambda t: heavy(t['sym'], t['i'], 2))
    for b in ('<38.2%', '38.2-61.8%', '61.8-100%', '>100%'): show(tag, tr, f'pullback depth {b}', lambda t, b=b: None if depth(t['sym'], t['i']) is None else depth_bucket(depth(t['sym'], t['i'])) == b)
    for K in (2, 4): show(tag, tr, f'depth 38.2-61.8% with K={K}', lambda t, K=K: None if depth(t['sym'], t['i'], K) is None else depth_bucket(depth(t['sym'], t['i'], K)) == '38.2-61.8%')
    topdown(tag, tr, lambda t: week_before(t['sym'], t['sd']))
S5 = daily_trades('S5 deep oversold stocks'); daily_block('S5', 'S5 deep oversold shares (quick-trade-deep-dip)', S5)
S1 = daily_trades('S1 index RSI(2)<5'); head('S1 index RSI(2)<5 (too few to judge)', S1)
show('S1', S1, 'heavy volume day (top 5 of 50)', lambda t: heavy(t['sym'], t['i']))

# ---- trades replayed from the live bot code ----
TS = json.load(open('ts-trades.json'))
def ts(bot):
    out = []
    for t in TS:
        if t['bot'] != bot: continue
        i = D[t['sym']].ix.get(t['day'])
        if i is not None: out.append(dict(sym=t['sym'], i=i, sd=t['day'], ed=t['fill'], net=t['net']))
    return out
DIP = ts('fast-dip-stock-macro'); daily_block('DIP', 'Share dips, economy check (live code)', DIP)
for bot in ('stock-momentum-m12-patient', 'stock-momentum-m6-patient', 'stock-momentum-m12trend-patient'):
    tr = ts(bot); head(bot, tr)
    def ratio(t):
        d = D[t['sym']]; i = t['i']; a, b = d.dv[i-125:i+1], d.dv[i-377:i-125]
        return mean(a)/mean(b) if i >= 378 and all(a) and all(b) else None
    med = {}
    for t in tr: t['r'] = ratio(t)
    for dday in {t['sd'] for t in tr}:
        v = sorted(t['r'] for t in tr if t['sd'] == dday and t['r'] is not None)
        if v: med[dday] = v[(len(v)-1)//2]
    show(bot, tr, 'quiet winners (volume ratio <= day median)', lambda t: None if t['r'] is None or t['sd'] not in med else t['r'] <= med[t['sd']])
    show(bot, tr, 'volume falling (126d avg < prior 252d)', lambda t: None if t['r'] is None else t['r'] < 1)
    show(bot, tr, 'monthly trend up', lambda t: monthly_up(t['sym'], t['sd']))
    show(bot, tr, 'monthly close at 12-month high', lambda t: monthly_breakout(t['sym'], t['sd']))
    show(bot, tr, 'up-leg 1 or 2 on weekly swings', lambda t: None if leg_number(t['sym'], week_before(t['sym'], t['sd'])) is None else leg_number(t['sym'], week_before(t['sym'], t['sd'])) <= 2)
for bot in ('etf-trend-100d-steady', 'etf-trend-ensemble-steady'):
    tr = ts(bot); head(bot, tr)
    show(bot, tr, 'heavy volume day (top 5 of 50)', lambda t: heavy(t['sym'], t['i']))
    topdown(bot, tr, lambda t: week_before(t['sym'], t['sd']))
for bot in ('crypto-trend-high20-steady', 'crypto-trend-high50-steady', 'crypto-trend-50d-steady'):
    tr = ts(bot); head(bot + ' (descriptive only)', tr)
    show(bot, tr, 'Coinbase 7-day volume >= 1.25x prior 4 weeks', lambda t: coin_vol(t['sym'], t['i']))
    show(bot, tr, 'monthly trend up', lambda t: monthly_up(t['sym'], t['sd']))
    show(bot, tr, 'weekly trend up', lambda t: weekly_up(t['sym'], week_before(t['sym'], t['sd'])))

# ---- add-on 8: wave 3 breakout bot against its no-count twin ----
def w3(K=3, counted=True, vol=False, stop_l0=False):
    def setup(s, i):
        d = D[s]; ev = known(s, 'd', K, i-1)
        if len(ev) < 2 or i < 260: return None
        hs = [k for k, e in enumerate(ev) if e[0] == 'H']
        if not hs or hs[-1] == 0: return None
        H = ev[hs[-1]]; L0 = ev[hs[-1]-1]
        if L0[0] != 'L' or not d.c[i] > H[3] or any(c > H[3] for c in d.c[H[1]+1:i]): return None
        pl = min(d.c[H[1]:i+1]); rise = H[3]-L0[3]
        if rise <= 0: return None
        if counted and not (pl > L0[3] and .382 <= (H[3]-pl)/rise <= .786): return None
        if vol and heavy(s, i, 5) is not True: return None
        return pl, L0[3], pl+1.618*rise
    def sig(s, i): return setup(s, i) is not None
    def walk(s, i):
        pl, l0, tgt = setup(s, i); st = l0 if stop_l0 else pl
        return dwalk('W3', s, i, lambda d, j, _: 'stop' if d.c[j] < st else ('target' if d.c[j] >= tgt else None), 130)
    return Rule('w3', 'd', EQ, sig, walk)
print('\n== Wave 3 breakout bot (new) against its no-count twin')
for K in (3, 2, 4):
    twin = w3(K, counted=False).trades(); real = w3(K).trades()
    for name, tr in ((f'no-count twin, K={K}', twin), (f'wave 3 breakout, K={K}', real)) + (((f'wave 3 + heavy volume, K={K}', w3(K, vol=True).trades()), (f'wave 3, stop at wave 1 start, K={K}', w3(K, stop_l0=True).trades())) if K == 3 else ()):
        net = [t['net'] for t in tr]; h = lambda a: mean([t['net'] for t in tr if (t['ed'] < MID) == a])
        why = {w: sum(1 for t in tr if t['why'] == w) for w in ('target', 'stop', 'time', 'open')}
        print(f"  {name:36s} n={len(tr):4d} win={100*mean([x > 0 for x in net]):.0f}% net={pct(mean(net))} H1={pct(h(True))} H2={pct(h(False))} days={mean([t['days'] for t in tr]):.0f} {why}")
    if K == 3:
        keys = {(t['sym'], t['i']) for t in real}; tw = [dict(t, sd='') for t in twin]
        show('W3', tw, 'counted (38.2-78.6% pullback above wave 1 start)', lambda t: (t['sym'], t['i']) in keys)
json.dump(ROWS, open('addons.json', 'w'), indent=1)
