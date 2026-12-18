// Five-year replay of the older rule bots using the live code (signals, levels, scoreTrade),
// with two kinds of random twin per call: another listing on the same day, and the same
// listing on a random day. Each day a bot sees only bars up to that close. Research only.
import {readFileSync, writeFileSync} from 'node:fs';
import {STRATEGY_BOTS, UNIVERSE, signals, levels, seeded, type LabBar, type StrategyBot} from '/home/user/imoneypilot-site/lib/strategy-bots.ts';
import {scoreTrade, type Trade} from '/home/user/imoneypilot-site/lib/bot-scoring.ts';
import {marketWeather} from '/home/user/imoneypilot-site/lib/macro.ts';

const raw = JSON.parse(readFileSync('/tmp/claude-0/s/305841143440/scratchpad/backtest/prices10.json', 'utf8')) as Record<string, LabBar[]>;
const all = new Map(Object.entries(raw));
const START = '2021-12-20', END = all.get('AMEX:SPY')!.at(-1)!.date, MID = '2024-06-17', K = 0, KEEP = 330;
const vix = readFileSync(new URL('./vix.csv', import.meta.url), 'utf8').trim().split('\n').slice(1).map(l => { const [d, , , , c] = l.split(','); const [m, dd, y] = d.split('/'); return {date: `${y}-${m}-${dd}`, close: Number(c)}; }).sort((a, b) => a.date.localeCompare(b.date));
const spyDays = all.get('AMEX:SPY')!.map(b => b.date), usDays = new Set(spyDays);
const days = [...new Set([...spyDays, ...all.get('COINBASE:BTC-USD')!.map(b => b.date)])].filter(d => d >= START && d <= END).sort();
const idx = (list: LabBar[], day: string) => { let lo = 0, hi = list.length; while (lo < hi) { const mid = (lo + hi) >> 1; if (list[mid].date <= day) lo = mid + 1; else hi = mid; } return lo; };
const upTo = (s: string, day: string) => { const l = all.get(s)!, i = idx(l, day); return l.slice(Math.max(0, i - KEEP), i); };
const after = (s: string, day: string) => { const l = all.get(s)!, i = idx(l, day); return l.slice(i, i + 320); };
const only = process.argv[2];
const WANT = new Set(['fast-dip-stock-macro','fast-dip-stock','stock-momentum-m12-patient','stock-momentum-m6-patient','stock-momentum-m12trend-patient','crypto-trend-high20-steady','crypto-trend-high50-steady','crypto-trend-50d-steady','etf-trend-100d-steady','etf-trend-ensemble-steady']);
const bots = STRATEGY_BOTS.filter(b => WANT.has(b.id));
const rand = seeded('retire-test');

function score(bot: StrategyBot, symbol: string, day: string, view?: LabBar[]): Trade | null {
 const listing = UNIVERSE[bot.universe].find(l => l.symbol === symbol)!;
 const p = levels(bot, listing, view ?? upTo(symbol, day), '');
 if (!p) return null;
 const call = {id: 'x', bot: bot.id, symbol, name: p.name, action: 'paper-buy', entryLow: p.entryLow, entryHigh: p.entryHigh, target: p.target, stop: p.stop, horizonDays: p.horizonDays, price: p.price, calledAt: `${day}T23:59:59Z`} as never;
 return scoreTrade(call, after(symbol, day), undefined, END);
}
const done = (t: Trade | null) => t && t.netReturn !== null && ['won', 'lost', 'expired'].includes(t.status) ? t : null;
type Row = {day: string; t: Trade; same: (number | null)[]; other: (number | null)[]};
const rows = new Map<string, Row[]>(), calls = new Map<string, {day: string; t: Trade | null}[]>();
let vi = 0;
for (const day of days) {
 const view = new Map<string, LabBar[]>();
 for (const s of all.keys()) view.set(s, upTo(s, day));
 while (vi + 1 < vix.length && vix[vi + 1].date <= day) vi++;
 const us = usDays.has(day), riskOn = us ? marketWeather(view, vix[vi]).riskOn : false;
 for (const bot of bots) {
  const crypto = bot.universe === 'crypto';
  if (!crypto && !us) continue;
  const mine = calls.get(bot.id) ?? []; calls.set(bot.id, mine);
  const holding = new Set(mine.filter(m => m.t && m.day <= day && (m.t.exitDate ? day < m.t.exitDate : m.t.fillDate ? true : day <= m.t.expires)).map(m => m.t!.symbol));
  const calledThisMonth = mine.some(m => m.day.slice(0, 7) === day.slice(0, 7));
  const pool = UNIVERSE[bot.universe], dayPool = crypto ? days : spyDays.filter(d => d >= START);
  for (const sig of signals(bot, {bars: view, holding, calledThisMonth, day, riskOn}).slice(0, 12)) {
   const t = score(bot, sig.symbol, day, view.get(sig.symbol));
   mine.push({day, t});
   const d = done(t); if (!d) continue;
   const same: (number | null)[] = [], other: (number | null)[] = [];
   for (let k = 0; k < K; k++) {
    let alt = pool[Math.floor(rand() * pool.length)].symbol;
    if (pool.length > 1) while (alt === sig.symbol) alt = pool[Math.floor(rand() * pool.length)].symbol;
    same.push(done(score(bot, alt, day, view.get(alt)))?.netReturn ?? null);
    other.push(done(score(bot, sig.symbol, dayPool[Math.floor(rand() * dayPool.length)]))?.netReturn ?? null);
   }
   const list = rows.get(bot.id) ?? []; rows.set(bot.id, list); list.push({day, t: d, same, other});
  }
 }
}
const mean = (v: number[]) => v.length ? v.reduce((s, x) => s + x, 0) / v.length : NaN;
const pct = (v: number) => Number.isFinite(v) ? `${v >= 0 ? '+' : ''}${(v * 100).toFixed(2)}%` : 'n/a';
const out: Record<string, unknown>[] = [];
function report(name: string, list: Row[]) {
 const net = list.map(r => r.t.netReturn!);
 const twin = (key: 'same' | 'other') => { const sets = Array.from({length: K}, (_, k) => mean(list.map(r => r[key][k]).filter((x): x is number => x !== null))); return {mean: mean(sets), p: sets.filter(m => m >= mean(net)).length / K}; };
 const same = twin('same'), other = twin('other');
 const held = mean(list.map(r => (Date.parse(r.t.exitDate!) - Date.parse(r.t.fillDate!)) / 864e5));
 const h1 = mean(list.filter(r => r.day < MID).map(r => r.t.netReturn!)), h2 = mean(list.filter(r => r.day >= MID).map(r => r.t.netReturn!));
 const row = {name, n: net.length, win: mean(net.map(x => x > 0 ? 1 : 0)), net: mean(net), h1, h2, held, same: same.mean, pSame: same.p, other: other.mean, pOther: other.p, won: list.filter(r => r.t.status === 'won').length, lost: list.filter(r => r.t.status === 'lost').length};
 out.push(row);
 console.log(`${name.padEnd(40)} n=${String(row.n).padStart(5)} win=${(row.win * 100).toFixed(0)}% net=${pct(row.net)} H1=${pct(h1)} H2=${pct(h2)} days=${held.toFixed(0)} | twin same-day ${pct(same.mean)} p=${same.p.toFixed(2)} | twin random-day ${pct(other.mean)} p=${other.p.toFixed(2)} | target ${row.won} stop ${row.lost}`);
}
for (const b of bots) report(b.id, rows.get(b.id) ?? []);
console.log('--- families');
for (const f of [...new Set(bots.map(b => b.family))]) report(f, bots.filter(b => b.family === f).flatMap(b => rows.get(b.id) ?? []));
writeFileSync(new URL(`./result-${only ?? 'all'}.json`, import.meta.url), JSON.stringify(out, null, 1));
writeFileSync(new URL('./ts-trades.json', import.meta.url), JSON.stringify([...rows].flatMap(([bot, list]) => list.map(r => ({bot, sym: r.t.symbol, day: r.day, net: r.t.netReturn, fill: r.t.fillDate, exit: r.t.exitDate, status: r.t.status})))));
