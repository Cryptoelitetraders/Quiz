import acct
from acct import *
exec(open('acct2.py').read().split("print('--- L4:")[0])
def twin_book(keys):
    out = []
    for k in keys:
        r = RULES[PICK[k]]; out += r.twins(T[PICK[k]], rng, r.twin if r.twin == 'day' else 'date')
    return shuf(sorted(out, key=lambda t: t['ed']))
FO = {'L1': dict(g='long', size=lambda t: .10, cap=1.0, perweek=3),
      'L4': dict(g='long', size=lambda t: min(.10, .005/t['riskfrac']) if t.get('riskfrac') else .05, maxpos=8)}
G = dict(long=1, short=.30)
books = {'A  L1 only': ['L1'], 'B  L1 + panic + crypto': ['L1', 'L3', 'L5a', 'L5b', 'L5c', 'L6'], 'C  B + new-high trend': ['L1', 'L3', 'L5a', 'L5b', 'L5c', 'L6', 'L4'],
         'D  C + index RSI(2) + deep oversold': ['L1', 'L3', 'L5a', 'L5b', 'L5c', 'L6', 'L4', 'S1', 'S5'],
         'E  D + all other quick rules': ['L1', 'L3', 'L5a', 'L5b', 'L5c', 'L6', 'L4', 'S1', 'S2a', 'S2b', 'S3', 'S4', 'S5', 'S6']}
res = {}
for nm, ks in books.items(): res[nm] = dist(nm, lambda: run(shuf(book(ks)), gcap=G, fam_over=FO), 20)
print('--- book D in detail (one run), and its random twin')
show('D', run(shuf(book(books['D  C + index RSI(2) + deep oversold'])), gcap=G, fam_over=FO, detail=True))
t = dist('D twin (random picks, same days, same exits)', lambda: run(twin_book(books['D  C + index RSI(2) + deep oversold']), gcap=G, fam_over=FO), 60)
m = res['D  C + index RSI(2) + deep oversold']; print('   share of twins beating real median:', sum(x >= m[len(m)//2] for x in t)/len(t))
print('--- quick rules alone at lower costs (US round trip 0.10% instead of 0.30%)')
for c_ in (.003, .001):
    acct.cost = lambda s, c_=c_: 0.01 if s.startswith('COINBASE:') else c_
    for k in ['S1', 'S2a', 'S3', 'S4', 'S5', 'S6']:
        r = run(book([k]), gcap=dict(long=1, short=1)); print(f"  cost {100*c_:.1f}%  {PICK[k]:28s} {100*r['cagr']:+.1f}%/yr  fall {100*r['dd']:.1f}%  invested {100*r['expo']:.0f}%  months+ {100*r['posm']:.0f}%")
    big = {'S1': dict(g='short', size=lambda t: .30, slot='idx'), 'S5': dict(g='short', size=lambda t: .10, maxpos=6)}
    r = run(book(['S1', 'S5']), gcap=dict(long=1, short=1), fam_over=big); show(f'  cost {100*c_:.1f}% S1 at 30% + S5 6 slots of 10%', r)
