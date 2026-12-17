from acct import *
exec(open('acct2.py').read().split("print('--- L4:")[0])
spy = D[FUNDS3[0]]
# independent check of the monthly 200-day rule on SPY
v = 1.0; on = False; flips = []
ks = [k for k, x in enumerate(spy.dates) if T0 <= x <= T1]
for k in ks:
    if on: v *= spy.c[k]/spy.c[k-1]
    if k+1 < len(spy.c) and spy.dates[k][:7] != spy.dates[k+1][:7]:
        w = spy.c[k] > spy.s200[k]
        if w != on: on = w; v *= 1-.0015; flips.append((spy.dates[k], 'in' if on else 'out', round(spy.c[k], 1)))
print('monthly 200-day rule on SPY: total', round(100*(v-1), 1), '% flips', len(flips)); print(flips)
ALLT = {}
def twin_book(keys, mode_over=None):
    out = []
    for k in keys:
        r = RULES[PICK[k]]; out += r.twins(T[PICK[k]], rng, r.twin if r.twin == 'day' else 'date')
    return shuf(sorted(out, key=lambda t: t['ed']))
full = {'L1': dict(g='long', size=lambda t: .10, cap=1.0, perweek=3)}
G1 = dict(long=1, short=1)
print('--- L1 at 10 slots of 10%: real against random twins bought in the same weeks')
c = dist('L1 real (random order)', lambda: run(shuf(book(['L1'])), gcap=G1, fam_over=full), 30)
t = dist('L1 twin: random listings, same weeks, same exits', lambda: run(twin_book(['L1']), gcap=G1, fam_over=full), 100)
print('   share of twin accounts beating the real median:', sum(x >= c[len(c)//2] for x in t)/len(t))
r_ = RULES[PICK['L1']]
t2 = dist('L1 twin: random listings, random weeks', lambda: run(shuf(sorted(r_.twins(T[PICK['L1']], rng, 'date'), key=lambda t: t['ed'])), gcap=G1, fam_over=full), 100)
for nm in ('L1 with 3-ATR stop', 'L1 without Elder skip', 'L1 overbought-only exit'):
    dist(nm+' (10 slots)', lambda: run(shuf(sorted(T[nm], key=lambda t: t['ed'])), gcap=G1, fam_over=full), 30)
print('--- halves for L1 at 10 slots')
r = run(book(['L1']), gcap=G1, fam_over=full); show('L1 10 slots', r)
