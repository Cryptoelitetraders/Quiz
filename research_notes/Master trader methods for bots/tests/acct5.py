import acct
from acct import *
exec(open('acct4.py').read().split("books = {")[0].split("import acct\nfrom acct import *\n")[1])
LONGK = ['L1', 'L3', 'L5a', 'L5b', 'L5c', 'L6', 'L4']; SHORTK = ['S1', 'S5']
FO2 = dict(FO); FO2['S5'] = dict(g='short', size=lambda t: .05, maxpos=6)
for lc, sc in ((.70, .30), (.80, .20), (1.0, 0)):
    c = dist(f'Split long {100*lc:.0f}% / quick {100*sc:.0f}%', lambda: run(shuf(book(LONGK+SHORTK)), gcap=dict(long=lc, short=sc), fam_over=FO2), 30)
    if lc == .70:
        t = dist('   its random twin', lambda: run(twin_book(LONGK+SHORTK), gcap=dict(long=lc, short=sc), fam_over=FO2), 60)
        print('   share of twins beating real median:', sum(x >= c[len(c)//2] for x in t)/len(t))
        rs = [run(shuf(book(LONGK+SHORTK)), gcap=dict(long=lc, short=sc), fam_over=FO2, detail=True) for _ in range(9)]
        rs.sort(key=lambda r: r['cagr']); show('   median run of nine', rs[4])
        h = rs[4]
print('--- split 70/30 with US costs at 0.10%')
acct.cost = lambda s: 0.01 if s.startswith('COINBASE:') else .001
dist('Split 70/30 at 0.10% cost', lambda: run(shuf(book(LONGK+SHORTK)), gcap=dict(long=.7, short=.3), fam_over=FO2), 20)
