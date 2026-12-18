import {readFileSync} from 'node:fs';
import {addonReason, type LabBar} from '/home/user/imoneypilot-site/lib/strategy-bots.ts';
const raw = JSON.parse(readFileSync('../backtest/prices10v.json', 'utf8')) as Record<string, LabBar[]>;
const rows = JSON.parse(readFileSync('parity.json', 'utf8')) as {k: string; sym: string; sd: string; v: boolean | null}[];
const map = {heavy: 'heavy-week', monthly: 'monthly-up', trend: 'trend-up', leg: 'early-leg'} as const;
for (const days of [99999, 1500]) {
 const tally: Record<string, number[]> = {};
 for (const r of rows) {
  const from = new Date(Date.parse(r.sd) - days * 86400000).toISOString().slice(0, 10);
  const bars = raw[r.sym].filter(b => b.date <= r.sd && b.date >= from);
  const weekly = r.k === 'heavy' || r.k === 'monthly';
  const today = weekly ? new Date(Date.parse(r.sd) + 7 * 86400000).toISOString().slice(0, 10) : r.sd;
  const got = addonReason(map[r.k as keyof typeof map], bars, today) !== null;
  const t = tally[r.k] ??= [0, 0, 0, 0]; t[0]++; if (got === (r.v === true)) t[1]++; if (got) t[2]++; if (r.v) t[3]++;
 }
 console.log(days, Object.entries(tally).map(([k, t]) => `${k}: ${t[1]}/${t[0]} agree (live yes ${t[2]}, test yes ${t[3]})`).join(' | '));
}
