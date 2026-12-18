import {readFileSync} from 'node:fs';
import {STRATEGY_BOTS, signals, levels, UNIVERSE, type LabBar} from '/home/user/imoneypilot-site/lib/strategy-bots.ts';
const raw = JSON.parse(readFileSync('../backtest/prices10v.json', 'utf8')) as Record<string, LabBar[]>;
const days = raw['AMEX:SPY'].map(b => b.date).slice(-260);
const ids = ['long-hold-oversold', 'long-hold-oversold-volume', 'long-hold-new-high', 'long-hold-new-high-trend', 'etf-trend-100d-steady', 'etf-trend-100d-trend-steady', 'etf-trend-ensemble-steady', 'etf-trend-ensemble-trend-steady', 'stock-momentum-m12-patient', 'stock-momentum-m12-early-patient', 'stock-momentum-m6-patient', 'stock-momentum-m6-early-patient'];
const n: Record<string, number> = {}, sample: Record<string, string> = {}, months: Record<string, Set<string>> = {}, seen: Record<string, Set<string>> = {};
for (const day of days) {
 const from = new Date(Date.parse(day) - 1500 * 86400000).toISOString().slice(0, 10);
 const bars = new Map(Object.entries(raw).filter(([s]) => !s.startsWith('COINBASE')).map(([s, b]) => [s, b.filter(x => x.date <= day && x.date >= from)]));
 const today = new Date(Date.parse(day) + 86400000).toISOString().slice(0, 10);
 for (const id of ids) {
  const b = STRATEGY_BOTS.find(x => x.id === id)!;
  const called = [b.id, b.base].some(i => i && months[i]?.has(day.slice(0, 7)));
  const got = signals(b, {bars, holding: new Set(), calledThisMonth: called, day: today, riskOn: true}).filter(s => { const k = id + s.symbol + (b.universe === 'core' ? today.slice(0, 8) + Math.floor(Date.parse(today) / 6048e5) : day); if ((seen[id] ??= new Set()).has(k)) return false; seen[id].add(k); return true; });
  if (got.length) { (n[id] = (n[id] ?? 0) + got.length); const p = levels(b, UNIVERSE[b.universe].find(l => l.symbol === got[0].symbol)!, bars.get(got[0].symbol)!, got[0].why); sample[id] = `${day} ${p?.reason}`; }
 }
 for (const id of ids) if (!STRATEGY_BOTS.find(x => x.id === id)!.addon && sample[id]?.startsWith(day) && id.includes('momentum')) (months[id] ??= new Set()).add(day.slice(0, 7));
}
for (const id of ids) console.log(`${id}: ${n[id] ?? 0} signals\n   ${sample[id] ?? ''}`);
