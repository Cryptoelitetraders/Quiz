from acct import *
exec(open('acct1.py').read().split("print('--- benchmarks')")[0])
rng = random.Random(11)
def shuf(tr):
    for t in tr: t['prio'] = rng.random()
    return tr
def dist(name, f, n=40):
    rs = [f() for _ in range(n)]; c = sorted(r['cagr'] for r in rs); d = sorted(r['dd'] for r in rs)
    print(f"{name:52s} median {100*c[n//2]:+.1f}%/yr  5-95% [{100*c[int(.05*n)]:+.1f}, {100*c[int(.95*n)]:+.1f}]  median fall {100*d[n//2]:.1f}%", flush=True); return c
print('--- L4: how much depends on which signals fill the slots (random order, 40 runs)')
for mp, risk in ((4, .01), (8, .005), (12, .005), (20, .005)):
    fo = {'L4': dict(g='long', size=lambda t, r=risk: min(.15, r/t['riskfrac']) if t.get('riskfrac') else .05, maxpos=mp)}
    dist(f'L4 alone, {mp} slots, {100*risk:.1f}% risk', lambda: run(shuf(book(['L4'])), gcap=dict(long=1, short=1), fam_over=fo))
print('--- L1: does the order of picking matter (3 new a week, 40% cap)')
dist('L1 alone, random order', lambda: run(shuf(book(['L1'])), gcap=dict(long=1, short=1)))
def ranked(key):
    tr = book(['L1'])
    for t in tr: t['prio'] = key(t, W[t['sym']], t['i'])
    return run(tr, gcap=dict(long=1, short=1))
show('L1 lowest-volatility first', ranked(lambda t, w, i: w.atr[i]/w.c[i]))
show('L1 deepest oversold first', ranked(lambda t, w, i: min(w.rsi[i-8:i+1])))
show('L1 funds first, then stocks', ranked(lambda t, w, i: 0 if t['sym'] in BROAD+SECTORS else 1))
show('L1 above 200-week average first', ranked(lambda t, w, i: 0 if w.s200[i] and w.c[i] > w.s200[i] else 1))
print('--- L1 sizing and caps')
for size, cap, pw in ((.09, .40, 3), (.10, 1.0, 3), (.10, 1.0, 10), (.05, 1.0, 10), (.15, 1.0, 3)):
    fo = {'L1': dict(g='long', size=lambda t, s=size: s, cap=cap, perweek=pw)}
    dist(f'L1 size {100*size:.0f}% cap {100*cap:.0f}% max {pw}/week', lambda: run(shuf(book(['L1'])), gcap=dict(long=1, short=1), fam_over=fo), 20)
print('--- idle cash')
fo = {'L1': dict(g='long', size=lambda t: .10, cap=1.0, perweek=3)}
for core in (None, 'always', 'trend'):
    show(f'L1 10 slots, idle cash: {core}', run(book(['L1']), gcap=dict(long=1, short=1), fam_over=fo, core=core))
show('SPY only while above 200-day (monthly check)', run([], core='trend'))
