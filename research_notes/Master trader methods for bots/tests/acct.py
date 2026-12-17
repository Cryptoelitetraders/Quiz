import pickle, sys
from rules import *
from bisect import bisect_right
CAL = [x for x in D[COINS[0]].dates if T0 <= x <= T1]
def px(s, day):
    d = D[s]; k = bisect_right(d.dates, day)-1; return d.c[k]
START = 10000.0
# family: (group, size fn(t, equity), max positions, family cap, max new per week, slot key)
FAM = {
 'L1': dict(g='long', size=lambda t: .09, cap=.40, perweek=3),
 'L2': dict(g='long', size=lambda t: .09, cap=.20),
 'L3': dict(g='long', size=lambda t: .05, cap=.10),
 'L4': dict(g='long', size=lambda t: min(.15, .01/t['riskfrac']) if t.get('riskfrac') else .05, maxpos=4),
 'L5': dict(g='long', size=lambda t: .125/9*t.get('volscale', 1), cap=.125),
 'L6': dict(g='long', size=lambda t: .025, cap=.05),
 'S1': dict(g='short', size=lambda t: .15, slot='idx'), 'S2a': dict(g='short', size=lambda t: .15, slot='idx'), 'S2b': dict(g='short', size=lambda t: .15, slot='idx'),
 'S3': dict(g='short', size=lambda t: .10, maxpos=3),
 'S4': dict(g='short', size=lambda t: .045, maxpos=10),
 'S5': dict(g='short', size=lambda t: .05, maxpos=4),
 'S6': dict(g='short', size=lambda t: .025, maxpos=4),
}
def fam(t): return t['rule'].rstrip('seo') if t['rule'].startswith('L1') else t['rule']
def run(trades, gcap=dict(long=.60, short=.40), scale=1.0, gate=None, detail=False, core=None, fam_over=None):
    FAMX = dict(FAM); FAMX.update(fam_over or {})
    by = {}
    for n, t in enumerate(trades): by.setdefault(t['ed'], []).append((n, t))
    cash = START; pos = []; eq = START; curve = []; taken = 0; expo = []; wk = {}; realised = {}
    spy = D[FUNDS3[0]]; on = False; prev = None
    for day in CAL:
        k = spy.ix.get(day)
        if core and k is not None and prev is not None:
            if on: cash *= spy.c[k]/spy.c[prev]
            want_on = on
            if core == 'always': want_on = True
            elif spy.dates[k][:7] != spy.dates[k+1][:7] if k+1 < len(spy.c) else False: want_on = spy.c[k] > spy.s200[k]
            if want_on != on: cash *= 1-.0015; on = want_on
        if k is not None: prev = k
        cash0 = cash
        for p in [p for p in pos if p['t']['xd'] <= day]:
            t = p['t']; got = p['sh']*t['xp']*(1-cost(t['sym'])/2); got *= (1-.0015) if on else 1; cash += got; pos.remove(p)
            realised[fam(t)] = realised.get(fam(t), 0)+got-p['spent']
        budget = min(cash0, cash)
        todays = sorted(by.get(day, []), key=lambda nt: (list(FAM).index(fam(nt[1])), nt[1].get('prio', nt[1].get('depth', 0))))
        for n, t in todays:
            f = fam(t); F = FAMX[f]; g = F['g']
            val = lambda sel: sum(p['sh']*px(p['t']['sym'], day) for p in pos if sel(p))
            if any(fam(p['t']) == f and p['t']['sym'] == t['sym'] for p in pos): continue
            if F.get('slot') and any(FAM[fam(p['t'])].get('slot') == F['slot'] and p['t']['sym'] == t['sym'] for p in pos): continue
            if F.get('maxpos') and sum(fam(p['t']) == f for p in pos) >= F['maxpos']: continue
            key = (f, date.fromisoformat(day).isocalendar()[:2])
            if F.get('perweek') and wk.get(key, 0) >= F['perweek']: continue
            want = F['size'](t)*scale*eq*(gate(day, g) if gate else 1)
            if F.get('cap'): want = min(want, F['cap']*scale*eq-val(lambda p: fam(p['t']) == f))
            want = min(want, gcap[g]*eq-val(lambda p: FAM[fam(p['t'])]['g'] == g), .20*eq-val(lambda p: p['t']['sym'] == t['sym']), budget)
            if want < 50: continue
            sh = want*(1-cost(t['sym'])/2)/t['ep']; cash -= want*(1.0015 if on else 1); budget -= want; pos.append(dict(t=t, sh=sh, spent=want)); taken += 1; wk[key] = wk.get(key, 0)+1
        inv = sum(p['sh']*px(p['t']['sym'], day) for p in pos); eq = cash+inv; curve.append(eq); expo.append((inv+(cash if on else 0))/eq)
    return stats(curve, expo, taken, realised if detail else None)
def stats(curve, expo=None, taken=0, realised=None):
    yrs = (date.fromisoformat(CAL[-1])-date.fromisoformat(CAL[0])).days/365.25
    peak = curve[0]; dd = 0
    for v in curve: peak = max(peak, v); dd = min(dd, v/peak-1)
    months = {}
    for d_, v in zip(CAL, curve): months[d_[:7]] = v
    mv = [START]+list(months.values()); mr = [mv[i]/mv[i-1]-1 for i in range(1, len(mv))]
    years = {}
    for d_, v in zip(CAL, curve): years[d_[:4]] = v
    yv = [START]+list(years.values()); yr = {k: yv[i+1]/yv[i]-1 for i, k in enumerate(years)}
    r = dict(total=curve[-1]/START-1, cagr=(curve[-1]/START)**(1/yrs)-1, dd=dd, posm=sum(x > 0 for x in mr)/len(mr), worstm=min(mr), bestm=max(mr), avgm=sum(mr)/len(mr),
             expo=sum(expo)/len(expo) if expo else 1, taken=taken, years=yr)
    if realised is not None: r['realised'] = realised
    return r
def hold(sym, w=1.0):
    d = D[sym]; i = next(k for k, x in enumerate(d.dates) if x >= T0); sh = START*w/d.o[i]
    return stats([START*(1-w)+sh*px(sym, day) for day in CAL])
def show(name, r):
    y = ' '.join(f"{k[2:]}:{100*v:+.0f}" for k, v in r['years'].items())
    print(f"{name:44s} {100*r['cagr']:+6.1f}%/yr total {100*r['total']:+6.1f}% fall {100*r['dd']:6.1f}% months+ {100*r['posm']:3.0f}% avg mo {100*r['avgm']:+.2f}% worst mo {100*r['worstm']:+.1f}% invested {100*r['expo']:3.0f}% trades {r['taken']:4d} | {y}", flush=True)
    if r.get('realised'): print('     profit by family: '+' '.join(f"{k}:{v:+.0f}" for k, v in sorted(r['realised'].items())))
