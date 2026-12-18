import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('addons.py').read().split("# ---- add-on 8")[0])
spy = FUNDS3[0]
print('== L1: heavy signal week, stability')
for m in (1.25, 1.5, 1.75, 2.0): show('L1', L1, f'signal week vol >= {m}x 10w avg', lambda t, m=m: breakout_vol(t['sym'], t['i'], m))
show('L1', L1, 'signal week vol >= 1.5x 26w avg', lambda t: None if wvol(t['sym'], t['i']-1, 25, 0) is None else W[t['sym']].v[t['i']] >= 1.5*wvol(t['sym'], t['i']-1, 25, 0))
show('L1', L1, 'heavy week within last 2 (1.5x)', lambda t: None if breakout_vol(t['sym'], t['i']) is None or breakout_vol(t['sym'], t['i']-1) is None else breakout_vol(t['sym'], t['i']) or breakout_vol(t['sym'], t['i']-1))
up = [t for t in L1 if monthly_up(spy, t['sd'])]; dn = [t for t in L1 if monthly_up(spy, t['sd']) is False]
head('L1 when the market monthly trend is up', up); show('L1up', up, 'signal week vol >= 1.5x', lambda t: breakout_vol(t['sym'], t['i']))
head('L1 when the market monthly trend is down', dn); show('L1dn', dn, 'signal week vol >= 1.5x', lambda t: breakout_vol(t['sym'], t['i']))
stocks = [t for t in L1 if t['sym'] in STOCKS]; funds = [t for t in L1 if t['sym'] not in STOCKS]
head('L1 shares only', stocks); show('L1s', stocks, 'signal week vol >= 1.5x', lambda t: breakout_vol(t['sym'], t['i']))
head('L1 funds only', funds); show('L1f', funds, 'signal week vol >= 1.5x', lambda t: breakout_vol(t['sym'], t['i']))
print('\n== L4: stability')
for a, b in ((25, 26), (12, 13), (38, 39)):
    show('L4', L4, f'quiet: {a+1}w vol <= prior 52w', lambda t, a=a, b=b: None if wvol(t['sym'], t['i'], a, 0) is None or wvol(t['sym'], t['i'], b+51, b) is None else wvol(t['sym'], t['i'], a, 0) <= wvol(t['sym'], t['i'], b+51, b))
for K in (2, 3): show('L4', L4, f'up-leg 1 or 2, weekly K={K}', lambda t, K=K: None if leg_number(t['sym'], t['i'], K) is None else leg_number(t['sym'], t['i'], K) <= 2)
def comb(t):
    a, b = monthly_up(t['sym'], t['sd']), leg_number(t['sym'], t['i']); return None if a is None or b is None else a and b <= 2
show('L4', L4, 'monthly up and up-leg 1 or 2', comb)
print('\n== momentum: wave position stability')
for bot in ('stock-momentum-m12-patient', 'stock-momentum-m6-patient'):
    tr = ts(bot); head(bot, tr)
    for K in (2, 3):
        for cut in (1, 2, 3):
            show(bot, tr, f'up-leg <= {cut}, weekly K={K}', lambda t, K=K, cut=cut: None if leg_number(t['sym'], week_before(t['sym'], t['sd']), K) is None else leg_number(t['sym'], week_before(t['sym'], t['sd']), K) <= cut)
print('\n== ETF trend: top-down stability')
for bot in ('etf-trend-100d-steady', 'etf-trend-ensemble-steady'):
    tr = ts(bot); head(bot, tr)
    def mw(t):
        a, b = monthly_up(t['sym'], t['sd']), weekly_up(t['sym'], week_before(t['sym'], t['sd'])); return None if a is None or b is None else a or b
    show(bot, tr, 'monthly or weekly up', mw)
    show(bot, tr, 'monthly high or heavy volume day', lambda t: None if heavy(t['sym'], t['i']) is None or monthly_breakout(t['sym'], t['sd']) is None else heavy(t['sym'], t['i']) or monthly_breakout(t['sym'], t['sd']))
print('\n== Share dips: own trend not up, stability')
def notup(t):
    a, b = monthly_up(t['sym'], t['sd']), weekly_up(t['sym'], week_before(t['sym'], t['sd'])); return None if a is None or b is None else not (a and b)
show('DIP', DIP, 'monthly and weekly not both up', notup)
ALLDIP = ts('fast-dip-stock'); head('Share dips without economy check', ALLDIP); show('DIP0', ALLDIP, 'monthly and weekly not both up', notup); show('DIP0', ALLDIP, 'heavy volume day', lambda t: heavy(t['sym'], t['i']))
show('S5', S5, 'monthly and weekly not both up', notup)
