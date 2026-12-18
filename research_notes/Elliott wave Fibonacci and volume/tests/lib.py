# Shared data, indicators and trade walks for the master-method rule tests.
# Long only. No look-ahead: a signal on a bar's close trades at the next bar's open
# (or at that close when EXEC='close', a reference case). Research only.
import json, math, csv, random
from datetime import date
from bisect import bisect_right

P = '/tmp/claude-0/s/305841143440/scratchpad/backtest/prices10v.json'
raw = json.load(open(P))
T0, T1 = '2021-12-20', '2026-12-16'
MID = '2024-06-17'
def cost(s): return 0.01 if s.startswith('COINBASE:') else 0.003

SECT = {'XLK':'AAPL MSFT NVDA AVGO CRM ORCL AMD ADBE ACN CSCO TXN INTU QCOM IBM NOW AMAT LRCX ADI PANW KLAC MU ANET INTC',
 'XLC':'GOOGL META NFLX DIS CMCSA VZ T','XLY':'AMZN TSLA HD MCD LOW BKNG TJX SBUX',
 'XLF':'JPM V MA BAC WFC GS SPGI AXP BLK PGR MS C CB SCHW BX CME ICE',
 'XLV':'LLY UNH JNJ ABBV MRK TMO ABT DHR AMGN ISRG PFE SYK VRTX MDT BSX REGN BMY GILD CI',
 'XLP':'COST PG WMT KO PEP PM MDLZ MO','XLE':'XOM CVX','XLI':'CAT GE RTX HON UNP ETN DE LMT ADP UBER',
 'XLB':'LIN SHW','XLU':'NEE SO DUK','XLRE':'PLD'}
TICK = {k.split(':')[1]: k for k in raw}
SECTOR_OF = {TICK[t]: TICK[e] for e, ts in SECT.items() for t in ts.split()}
STOCKS = sorted(SECTOR_OF)
SECTORS = [TICK[e] for e in SECT]
FUNDS3 = [TICK['SPY'], TICK['QQQ'], TICK['IWM']]
BROAD = FUNDS3 + [TICK['DIA']]
COINS = [TICK['BTC-USD'], TICK['ETH-USD'], TICK['SOL-USD']]
EQ = STOCKS + BROAD + SECTORS
assert len(STOCKS) == 100

def sma(v, n):
    out = [None]*len(v); s = 0.0
    for i, x in enumerate(v):
        s += x
        if i >= n: s -= v[i-n]
        if i >= n-1: out[i] = s/n
    return out
def ema(v, n):
    out = []; a = 2/(n+1); e = None
    for x in v:
        e = x if e is None else e + a*(x-e); out.append(e)
    return out
def rsi(c, n):
    out = [None]*len(c); g = l = 0.0
    for i in range(1, len(c)):
        d = c[i]-c[i-1]; up, dn = max(d, 0), max(-d, 0)
        if i <= n: g += up/n; l += dn/n
        else: g = (g*(n-1)+up)/n; l = (l*(n-1)+dn)/n
        if i >= n: out[i] = 100.0 if l == 0 else 100-100/(1+g/l)
    return out
def atr(h, l, c, n):
    out = [None]*len(c); trs = []
    for i in range(1, len(c)):
        trs.append(max(h[i]-l[i], abs(h[i]-c[i-1]), abs(l[i]-c[i-1])))
        if len(trs) >= n: out[i] = sum(trs[-n:])/n
    return out
def rollmax(v, n):
    return [max(v[i-n+1:i+1]) if i >= n-1 else None for i in range(len(v))]
def rollmin(v, n):
    return [min(v[i-n+1:i+1]) if i >= n-1 else None for i in range(len(v))]
def ok(*v): return all(x is not None for x in v)

class S: pass
D = {}; W = {}
for s, bars in raw.items():
    d = S(); d.sym = s
    d.dates = [b['date'] for b in bars]; d.o = [b['open'] for b in bars]; d.h = [b['high'] for b in bars]
    d.l = [b['low'] for b in bars]; d.c = [b['close'] for b in bars]; d.ix = {x: i for i, x in enumerate(d.dates)}
    c = d.c
    d.s5, d.s50, d.s200 = sma(c, 5), sma(c, 50), sma(c, 200)
    d.r2, d.r3, d.r5 = rsi(c, 2), rsi(c, 3), rsi(c, 5)
    # ConnorsRSI(3,2,100)
    streak = [0]*len(c)
    for i in range(1, len(c)):
        streak[i] = (streak[i-1]+1 if streak[i-1] > 0 else 1) if c[i] > c[i-1] else ((streak[i-1]-1 if streak[i-1] < 0 else -1) if c[i] < c[i-1] else 0)
    rs = rsi(streak, 2); ret = [0.0]+[c[i]/c[i-1]-1 for i in range(1, len(c))]
    d.crsi = [None]*len(c)
    for i in range(101, len(c)):
        pr = 100*sum(1 for x in ret[i-100:i] if x < ret[i])/100
        if ok(d.r3[i], rs[i]): d.crsi[i] = (d.r3[i]+rs[i]+pr)/3
    d.ret5 = [c[i]/c[i-5]-1 if i >= 5 else None for i in range(len(c))]
    d.lo7 = rollmin(c, 7); d.hi7 = rollmax(c, 7)
    d.wd = [date.fromisoformat(x).weekday() for x in d.dates]
    D[s] = d
    # weekly bars
    w = S(); w.sym = s; w.k = []; w.start = []; w.end = []; w.o = []; w.h = []; w.l = []; w.c = []; w.d0 = []; w.d1 = []
    for i, x in enumerate(d.dates):
        y, wk, _ = date.fromisoformat(x).isocalendar(); k = (y, wk)
        if w.k and w.k[-1] == k:
            w.h[-1] = max(w.h[-1], d.h[i]); w.l[-1] = min(w.l[-1], d.l[i]); w.c[-1] = d.c[i]; w.end[-1] = x; w.d1[-1] = i
        else:
            w.k.append(k); w.start.append(x); w.end.append(x); w.o.append(d.o[i]); w.h.append(d.h[i]); w.l.append(d.l[i]); w.c.append(d.c[i]); w.d0.append(i); w.d1.append(i)
    w.ix = {k: i for i, k in enumerate(w.k)}
    c = w.c
    w.rsi = rsi(c, 14); w.s20, w.s30, w.s40, w.s200 = sma(c, 20), sma(c, 30), sma(c, 40), sma(c, 200)
    w.pb = [None]*len(c)
    for i in range(19, len(c)):
        mu = w.s20[i]; sd = math.sqrt(sum((x-mu)**2 for x in c[i-19:i+1])/20)
        w.pb[i] = 0.5 if sd == 0 else (c[i]-(mu-2*sd))/(4*sd)
    w.e13 = ema(c, 13); m = [a-b for a, b in zip(ema(c, 12), ema(c, 26))]; sg = ema(m, 9); w.hist = [a-b for a, b in zip(m, sg)]
    w.atr = atr(w.h, w.l, w.c, 14); w.hi52 = rollmax(c, 52)
    hh, ll = rollmax(w.h, 14), rollmin(w.l, 14)
    k_ = [None if hh[i] is None else (50.0 if hh[i] == ll[i] else 100*(c[i]-ll[i])/(hh[i]-ll[i])) for i in range(len(c))]
    def sm3(v): return [sum(v[i-2:i+1])/3 if i >= 2 and ok(*v[i-2:i+1]) else None for i in range(len(v))]
    w.k_ = sm3(k_); w.d_ = sm3(w.k_)
    W[s] = w

VIX = {}
for r in csv.DictReader(open('vix.csv')):
    m, dd, y = r['DATE'].split('/'); VIX[f'{y}-{m}-{dd}'] = float(r['CLOSE'])

def trade(rule, s, ed, ep, xd, xp, why, **kw):
    g = xp/ep-1; c = cost(s)
    t = dict(rule=rule, sym=s, ed=ed, ep=ep, xd=xd, xp=xp, gross=g, net=(xp*(1-c/2))/(ep*(1+c/2))-1, why=why,
             days=(date.fromisoformat(xd)-date.fromisoformat(ed)).days)
    t.update(kw); return t

def dwalk(rule, s, i, exit_fn, maxd, exec_='open', stop_fn=None, **kw):
    """Daily: signal at close i. Returns (trade, last index used) or None."""
    d = D[s]; n = len(d.c)
    if exec_ == 'open':
        e = i+1
        if e >= n: return None
        ed, ep = d.dates[e], d.o[e]; j = e
    else:
        ed, ep = d.dates[i], d.c[i]; j = i+1; e = i
        if j >= n: return None
    st = dict(e=e, ep=ep)
    while True:
        if j >= n: return trade(rule, s, ed, ep, d.dates[n-1], d.c[n-1], 'open', **kw), n-1
        held = j-e+1 if exec_ == 'open' else j-e
        why = exit_fn(d, j, st)
        if not why and held >= maxd: why = 'time'
        if why:
            if exec_ == 'open':
                if j+1 >= n: return trade(rule, s, ed, ep, d.dates[j], d.c[j], why, **kw), j
                return trade(rule, s, ed, ep, d.dates[j+1], d.o[j+1], why, **kw), j+1
            return trade(rule, s, ed, ep, d.dates[j], d.c[j], why, **kw), j
        j += 1

def wwalk(rule, s, i, exit_fn, maxw, stop_atr=None, chand=None, **kw):
    """Weekly: signal at week i close, buy next week's open. Fixed stop is intraweek; chandelier is on the weekly close."""
    w = W[s]; n = len(w.c); e = i+1
    if e >= n: return None
    ed, ep = w.start[e], w.o[e]
    stop = ep-stop_atr*w.atr[i] if stop_atr and w.atr[i] else None
    hh = w.h[e]; st = dict(e=e, ep=ep); j = e
    kw = dict(kw); kw['riskfrac'] = (stop_atr or chand or 0)*w.atr[i]/ep if w.atr[i] else None
    while True:
        if j >= n: return trade(rule, s, ed, ep, w.end[n-1], w.c[n-1], 'open', **kw), n-1
        if stop is not None and w.l[j] <= stop:
            px = min(stop, w.o[j]) if j > e else stop
            return trade(rule, s, ed, ep, w.end[j], px, 'stop', **kw), j
        hh = max(hh, w.h[j]); why = None
        if chand and w.atr[j]:
            st['ch'] = max(st.get('ch', -1e18), hh-chand*w.atr[j])
            if w.c[j] < st['ch']: why = 'trail'
        why = why or exit_fn(w, j, st)
        if not why and maxw and j-e+1 >= maxw: why = 'time'
        if why:
            if j+1 >= n: return trade(rule, s, ed, ep, w.end[j], w.c[j], why, **kw), j
            return trade(rule, s, ed, ep, w.start[j+1], w.o[j+1], why, **kw), j+1
        j += 1
