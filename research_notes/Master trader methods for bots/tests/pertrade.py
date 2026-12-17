import sys, pickle
from rules import *
rng = random.Random(7); N = 200
def mean(v): return sum(v)/len(v) if v else float('nan')
rows = []; store = {}
for name, r in RULES.items():
    tr = r.trades(); store[name] = tr
    if not tr: rows.append((name, 0)); print(name, 'no trades'); continue
    net = [t['net'] for t in tr]; h1 = [t['net'] for t in tr if t['ed'] < MID]; h2 = [t['net'] for t in tr if t['ed'] >= MID]
    res = dict(rule=name, n=len(tr), win=mean([x > 0 for x in net]), net=mean(net), gross=mean([t['gross'] for t in tr]), med=sorted(net)[len(net)//2],
               days=mean([t['days'] for t in tr]), h1=mean(h1), n1=len(h1), h2=mean(h2), n2=len(h2), worst=min(net), weeks=len({date.fromisoformat(t['ed']).isocalendar()[:2] for t in tr}))
    for mode in (['day', 'date'] if r.twin == 'day' else ['date']):
        ms = []; ws = []
        for _ in range(N):
            tw = r.twins(tr, rng, mode); ms.append(mean([t['net'] for t in tw])); ws.append(mean([t['net'] > 0 for t in tw]))
        ms.sort()
        res[mode] = dict(mean=mean(ms), lo=ms[int(.05*N)], hi=ms[int(.95*N)], win=mean(ws), p=mean([m >= res['net'] for m in ms]))
    rows.append(res)
    f = lambda x: f'{100*x:+.2f}%'
    line = f"{name:38s} n={res['n']:5d} win={100*res['win']:.0f}% net={f(res['net'])} gross={f(res['gross'])} days={res['days']:.0f} H1={f(res['h1'])}({res['n1']}) H2={f(res['h2'])}({res['n2']}) worst={f(res['worst'])} wks={res['weeks']}"
    for mode in ('day', 'date'):
        if mode in res: t = res[mode]; line += f" | twin-{mode} {f(t['mean'])} [{f(t['lo'])},{f(t['hi'])}] win {100*t['win']:.0f}% p={t['p']:.2f}"
    print(line, flush=True)
json.dump(rows, open('pertrade.json', 'w'), indent=1); pickle.dump(store, open('trades.pkl', 'wb'))
