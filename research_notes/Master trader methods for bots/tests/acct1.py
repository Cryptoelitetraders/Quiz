from acct import *
T = pickle.load(open('trades.pkl', 'rb'))
PICK = {'L1': 'L1 oversold turn-up (no stop)', 'L2': 'L2 pullback in uptrend', 'L3': 'L3 index panic (VIX 30)', 'L4': 'L4 weekly new-high trend',
        'L5a': 'L5 crypto trend 20-day', 'L5b': 'L5 crypto trend 30-day', 'L5c': 'L5 crypto trend 60-day', 'L6': 'L6 crypto 200-week probe',
        'S1': 'S1 index RSI(2)<5', 'S2a': 'S2a Double 7s', 'S2b': 'S2b cumulative RSI', 'S3': 'S3 sector RSI(5)', 'S4': 'S4 loser basket top 10', 'S5': 'S5 deep oversold stocks', 'S6': 'S6 failed breakdown'}
def book(keys): return sorted([t for k in keys for t in T[PICK[k]]], key=lambda t: t['ed'])
LONG = ['L1', 'L2', 'L3', 'L4', 'L5a', 'L5b', 'L5c', 'L6']; SHORT = ['S1', 'S2a', 'S2b', 'S3', 'S4', 'S5', 'S6']
print('--- benchmarks'); show('Hold SPY', hold(FUNDS3[0])); show('Hold 60% SPY, 40% cash', hold(FUNDS3[0], .6)); show('Hold QQQ', hold(FUNDS3[1]))
print('--- each rule alone, sized by its own rule')
for k in ['L1', 'L2', 'L3', 'L4', 'L6', 'S1', 'S2a', 'S2b', 'S3', 'S4', 'S5', 'S6']: show(PICK[k], run(book([k]), gcap=dict(long=1, short=1)))
show('L5 crypto trend (3 channels)', run(book(['L5a', 'L5b', 'L5c'])))
print('--- books')
show('Long-hold book as designed (60% cap)', run(book(LONG), detail=True))
show('Short-term book as designed (40% cap)', run(book(SHORT), detail=True))
show('Both books 60/40 as designed', run(book(LONG+SHORT), detail=True))
show('Long-hold book, cap 100%', run(book(LONG), gcap=dict(long=1, short=0)))
show('L1 only, 10 slots of 10%', None or run(book(['L1']), gcap=dict(long=1, short=1), scale=1/.9*1.0) )
