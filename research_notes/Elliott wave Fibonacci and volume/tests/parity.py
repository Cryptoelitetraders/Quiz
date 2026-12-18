import io, contextlib, json
with contextlib.redirect_stdout(io.StringIO()): exec(open('addons.py').read().split("# ---- add-on 8")[0])
out = []
for t in L1: out.append(dict(k='heavy', sym=t['sym'], sd=t['sd'], v=breakout_vol(t['sym'], t['i'])))
for t in L4: out.append(dict(k='monthly', sym=t['sym'], sd=t['sd'], v=monthly_up(t['sym'], t['sd'])))
for b in ('etf-trend-100d-steady', 'etf-trend-ensemble-steady'):
    for t in ts(b):
        a, w = monthly_up(t['sym'], t['sd']), weekly_up(t['sym'], week_before(t['sym'], t['sd']))
        out.append(dict(k='trend', sym=t['sym'], sd=t['sd'], v=None if a is None or w is None else bool(a or w)))
for b in ('stock-momentum-m12-patient', 'stock-momentum-m6-patient'):
    for t in ts(b):
        n = leg_number(t['sym'], week_before(t['sym'], t['sd']), 2); out.append(dict(k='leg', sym=t['sym'], sd=t['sd'], v=None if n is None else n == 1))
json.dump(out, open('parity.json', 'w')); print(len(out))
