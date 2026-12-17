from lib import *
import statistics as st_

def in_win(dt): return T0 <= dt <= T1
for d in D.values():
    d.s100 = sma(d.c, 100)
    r = [0.0]+[math.log(d.c[i]/d.c[i-1]) for i in range(1, len(d.c))]
    d.vol90 = [st_.pstdev(r[i-89:i+1])*math.sqrt(365) if i >= 90 else None for i in range(len(r))]

class Rule:
    def __init__(s, name, kind, uni, sig, walk, twin='day'):
        s.name, s.kind, s.uni, s.sig, s.walk, s.twin = name, kind, uni, sig, walk, twin
    def src(s, sym): return W[sym] if s.kind == 'w' else D[sym]
    def stamp(s, sym, i): x = s.src(sym); return x.k[i] if s.kind == 'w' else x.dates[i]
    def when(s, sym, i): x = s.src(sym); return x.end[i] if s.kind == 'w' else x.dates[i]
    def index(s, sym, stamp): return s.src(sym).ix.get(stamp)
    def trades(s):
        out = []
        for sym in s.uni:
            x = s.src(sym); n = len(x.c); busy = -1
            for i in range(1, n):
                if i <= busy or not in_win(s.when(sym, i)): continue
                if s.sig(sym, i):
                    r = s.walk(sym, i)
                    if r: t, busy = r; t['i'] = i; out.append(t)
        return sorted(out, key=lambda t: t['ed'])
    def twins(s, real, rng, mode):
        out = []
        for t in real:
            for _ in range(20):
                sym = rng.choice(s.uni); x = s.src(sym)
                if mode == 'day':
                    i = s.index(sym, s.stamp(t['sym'], t['i']))
                else:
                    i = rng.randrange(1, len(x.c))
                    if not in_win(s.when(sym, i)): continue
                if i is None or i < (210 if s.kind == 'd' else 45): continue
                r = s.walk(sym, i)
                if r: r[0]['i'] = i; out.append(r[0]); break
        return out

RULES = {}
def add(r): RULES[r.name] = r

# ---------- Long-hold group (weekly bars) ----------
def l1_sig(elder=True):
    def f(s, i):
        w = W[s]
        if i < 45 or not ok(w.rsi[i-9], w.pb[i-1], w.s40[i-4], w.atr[i]): return False
        a = w.rsi[i-1] < 35 <= w.rsi[i] and min(w.rsi[i-8:i+1]) < 30
        b = w.pb[i-1] < 0 <= w.pb[i]
        if not (a or b): return False
        if elder and w.e13[i] < w.e13[i-1] and w.hist[i] < w.hist[i-1]: return False
        return True
    return f
def l1_exit(w, j, st):
    if not ok(w.s40[j-4], w.rsi[j], w.pb[j]): return None
    up = w.c[j] > w.s40[j] and w.s40[j] > w.s40[j-4]
    if up: return 'sell' if (w.rsi[j] > 70 or w.pb[j] > 1) else None
    return 'mean' if (w.rsi[j] >= 60 or w.c[j] >= w.s20[j]) else None
def l1_exit_ob(w, j, st):  # variant: always wait for the overbought signal
    return 'sell' if ok(w.rsi[j], w.pb[j]) and (w.rsi[j] > 70 or w.pb[j] > 1) else None
add(Rule('L1 oversold turn-up (no stop)', 'w', EQ, l1_sig(), lambda s, i: wwalk('L1', s, i, l1_exit, 26)))
add(Rule('L1 with 3-ATR stop', 'w', EQ, l1_sig(), lambda s, i: wwalk('L1s', s, i, l1_exit, 26, stop_atr=3)))
add(Rule('L1 without Elder skip', 'w', EQ, l1_sig(False), lambda s, i: wwalk('L1e', s, i, l1_exit, 26)))
add(Rule('L1 overbought-only exit', 'w', EQ, l1_sig(), lambda s, i: wwalk('L1o', s, i, l1_exit_ob, 26)))

def l2_sig(s, i):
    w = W[s]
    if i < 45 or not ok(w.s40[i-4], w.rsi[i-1], w.atr[i]): return False
    return w.c[i] > w.s40[i] > w.s40[i-4] and 40 <= w.rsi[i-1] <= 50 and w.rsi[i] > w.rsi[i-1]
def l2_exit(w, j, st):
    if w.c[j] < w.s40[j]: return 'trend'
    return 'sell' if w.rsi[j] > 70 else None
add(Rule('L2 pullback in uptrend', 'w', EQ, l2_sig, lambda s, i: wwalk('L2', s, i, l2_exit, 26, stop_atr=3)))

def l4_sig(s, i):
    w = W[s]
    if i < 56 or not ok(w.hi52[i], w.s30[i-4], w.atr[i]): return False
    return w.c[i] >= w.hi52[i] and w.c[i] > w.s30[i] > w.s30[i-4]
def l4_exit(w, j, st): return 'trend' if w.c[j] < w.s30[j] else None
add(Rule('L4 weekly new-high trend', 'w', EQ, l4_sig, lambda s, i: wwalk('L4', s, i, l4_exit, None, chand=3)))

def l6_sig(s, i):
    w = W[s]
    if i < 205 or not ok(w.s200[i], w.k_[i-1], w.d_[i-1]): return False
    return w.c[i] <= w.s200[i] and w.k_[i-1] <= w.d_[i-1] and w.k_[i] > w.d_[i]
add(Rule('L6 crypto 200-week probe', 'w', COINS[:2], l6_sig, lambda s, i: wwalk('L6', s, i, lambda w, j, st: 'sell' if w.rsi[j] > 60 else None, 26), twin='date'))

# L3: first VIX close of 30+ after 63 sessions below it; SPY and QQQ; 13 weeks, up to 26 while above the 100-day average.
def l3_sig(s, i):
    d = D[s]; dt = d.dates[i]
    if i < 70 or VIX.get(dt, 0) < 30: return False
    return all(VIX.get(d.dates[k], 0) < 30 for k in range(i-63, i))
def l3_exit(d, j, st): return 'time13' if j-st['e']+1 >= 65 and d.c[j] < d.s100[j] else None
add(Rule('L3 index panic (VIX 30)', 'd', FUNDS3[:2], l3_sig, lambda s, i: dwalk('L3', s, i, l3_exit, 130), twin='date'))

# L5: crypto slow trend, one rule per channel length.
def l5(n):
    def sig(s, i):
        d = D[s]
        return i >= max(n, 95) and d.c[i] >= max(d.c[i-n+1:i+1])
    def walk(s, i):
        d = D[s]
        def ex(d, j, st):
            mid = (max(d.c[j-n+1:j+1])+min(d.c[j-n+1:j+1]))/2
            st['stop'] = max(st.get('stop', (max(d.c[i-n+1:i+1])+min(d.c[i-n+1:i+1]))/2), mid)
            return 'trail' if d.c[j] < st['stop'] else None
        return dwalk('L5', s, i, ex, 10**6, volscale=min(1, 0.25/d.vol90[i]) if d.vol90[i] else 1)
    return Rule(f'L5 crypto trend {n}-day', 'd', COINS, sig, walk, twin='date')
for n in (20, 30, 60): add(l5(n))

# ---------- Short-term group (daily bars) ----------
def short_rules(exec_, tag):
    def s1(th):
        sig = lambda s, i: i >= 205 and D[s].c[i] > D[s].s200[i] and D[s].r2[i] < th
        ex = lambda d, j, st: 'ma' if d.c[j] > d.s5[j] else ('trend' if d.c[j] < d.s200[j] else None)
        return Rule(f'S1 index RSI(2)<{th}{tag}', 'd', FUNDS3, sig, lambda s, i: dwalk('S1', s, i, ex, 10, exec_), twin='date')
    add(s1(5)); add(s1(10))
    sig = lambda s, i: i >= 205 and D[s].c[i] > D[s].s200[i] and D[s].c[i] <= D[s].lo7[i]
    ex = lambda d, j, st: 'ma' if d.c[j] > d.s5[j] else None
    add(Rule(f'S2a Double 7s{tag}', 'd', FUNDS3, sig, lambda s, i: dwalk('S2a', s, i, ex, 10, exec_), twin='date'))
    sig = lambda s, i: i >= 205 and D[s].c[i] > D[s].s200[i] and D[s].r2[i]+D[s].r2[i-1] < 35
    ex = lambda d, j, st: 'rsi' if d.r2[j] > 65 else None
    add(Rule(f'S2b cumulative RSI{tag}', 'd', FUNDS3, sig, lambda s, i: dwalk('S2b', s, i, ex, 10, exec_), twin='date'))
    spy = D[FUNDS3[0]]
    def sig(s, i):
        d = D[s]
        if i < 205: return False
        k = spy.ix.get(d.dates[i])
        return k is not None and d.r5[i-1] >= 30 > d.r5[i] and d.s5[i] > d.s200[i] and spy.s5[k] > spy.s200[k]
    ex = lambda d, j, st: 'rsi' if d.r5[j] > 80 else None
    add(Rule(f'S3 sector RSI(5){tag}', 'd', SECTORS, sig, lambda s, i: dwalk('S3', s, i, ex, 10, exec_)))
    def s4(n):
        picks = set()
        for k in range(205, len(spy.c)-1):
            dt = spy.dates[k]
            if date.fromisoformat(dt).isocalendar()[1] == date.fromisoformat(spy.dates[k+1]).isocalendar()[1]: continue
            rk = []
            for s in STOCKS:
                d = D[s]; i = d.ix.get(dt); e = D[SECTOR_OF[s]]; m = e.ix.get(dt)
                if i is None or m is None or i < 205 or not ok(d.ret5[i], e.ret5[m]): continue
                if d.c[i] > d.s200[i]: rk.append((d.ret5[i]-e.ret5[m], s, i))
            for _, s, i in sorted(rk)[:n]: picks.add((s, i))
        ex = lambda d, j, st: 'ma' if d.c[j] > d.s5[j] else None
        return Rule(f'S4 loser basket top {n}{tag}', 'd', STOCKS, lambda s, i: (s, i) in picks, lambda s, i: dwalk('S4', s, i, ex, 5, exec_))
    add(s4(10)); add(s4(5))
    sig = lambda s, i: i >= 205 and ok(D[s].crsi[i]) and D[s].crsi[i] < 10 and D[s].c[i] > D[s].s200[i]
    ex = lambda d, j, st: 'crsi' if ok(d.crsi[j]) and d.crsi[j] > 70 else None
    add(Rule(f'S5 deep oversold stocks{tag}', 'd', STOCKS, sig, lambda s, i: dwalk('S5', s, i, ex, 10, exec_, depth=D[s].crsi[i])))
    def sig(s, i):
        d = D[s]
        if i < 30: return False
        win = d.c[i-21:i-1]; prev = min(win)
        return d.c[i-1] < prev and win.index(prev) <= len(win)-4 and d.c[i] > prev
    def walk(s, i):
        lo = min(D[s].l[i-1], D[s].l[i])
        return dwalk('S6', s, i, lambda d, j, st: 'fail' if d.c[j] < lo else None, 4, exec_)
    add(Rule(f'S6 failed breakdown{tag}', 'd', EQ, sig, walk))
short_rules('open', '')
short_rules('close', ' [at close]')
