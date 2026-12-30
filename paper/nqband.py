"""Paper replay of Rule 2 (noise-band intraday momentum) for 1 MNQ, using QQQ 5-minute bars as a stand-in for NQ.

Rules are frozen as pre-registered in research/prereg-futures-2026-12-31.md:
  band at check time c = open x (1 +/- s_c), s_c = average over the previous 14 days of |close at c / open - 1|;
  upper band from max(open, prior close), lower from min(open, prior close).
  Checks every 30 minutes, 10:00 to 15:30 ET, on the close of the 5-minute bar ending at that time.
  Long above the upper band, short below the lower band. While in a trade: exit a long if price is below
  max(upper band, session VWAP), a short if above min(lower band, VWAP); may re-enter or reverse at the same check.
  Fills at the next bar's open. Flat at the close of the bar ending 15:55.
Dollars: QQQ % move x NQ-equivalent level (QQQ x NQ_PER_QQQ) x $2 a point, minus $3 a round trip.

Usage:
  python3 paper/nqband.py replay DATE BARS_JSON   (BARS_JSON: a get_equity_historicals result for QQQ, interval
                                                   5minute, covering at least the 20 trading days up to DATE)
"""
import json, sys, os, datetime as dt
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, 'ledger.json')
ET = ZoneInfo('America/New_York')
PT, COST, LOOKBACK = 2.0, 3.0, 14
NQ_PER_QQQ = 41.3          # NQ 28,020.75 / QQQ about 678 on 2026-12-29
CHECKS = list(range(10 * 60, 15 * 60 + 31, 30))
CLOSE_AT = 15 * 60 + 55


def sessions(bars):
    """bars: list of dicts with start (aware datetime, ET), open, high, low, close, volume -> {date: [bars]}"""
    out = {}
    for b in bars:
        m = b['start'].hour * 60 + b['start'].minute
        if 9 * 60 + 30 <= m < 16 * 60:
            b['end'] = m + 5
            out.setdefault(b['start'].date().isoformat(), []).append(b)
    return {d: sorted(v, key=lambda b: b['end']) for d, v in out.items() if len(v) >= 70}


def day_trades(day, prev_days):
    """day: list of 5-min bars; prev_days: list of earlier sessions (most recent last). Returns list of trades."""
    o, pc = day[0]['open'], prev_days[-1][-1]['close']
    def move(sess, c):
        b = next((b for b in sess if b['end'] == c), None)
        return abs(b['close'] / sess[0]['open'] - 1) if b else None
    s = {}
    for c in CHECKS:
        v = [x for x in (move(p, c) for p in prev_days[-LOOKBACK:]) if x is not None]
        if len(v) >= LOOKBACK - 2: s[c] = sum(v) / len(v)
    pv = vv = 0.0; vwap = {}
    for b in day:
        pv += (b['high'] + b['low'] + b['close']) / 3 * b['volume']; vv += b['volume']
        vwap[b['end']] = pv / vv if vv else b['close']
    idx = {b['end']: i for i, b in enumerate(day)}
    trades, pos, ent, et = [], 0, None, None
    for c in CHECKS:
        if c not in idx or c not in s or idx[c] + 1 >= len(day): continue
        k = idx[c]; px = day[k]['close']; nxt = day[k + 1]
        ub, lb = max(o, pc) * (1 + s[c]), min(o, pc) * (1 - s[c])
        if (pos > 0 and px < max(ub, vwap[c])) or (pos < 0 and px > min(lb, vwap[c])):
            trades.append((pos, et, ent, nxt['end'] - 5, nxt['open'])); pos = 0
        if pos == 0:
            sig = 1 if px > ub else (-1 if px < lb else 0)
            if sig: pos, ent, et = sig, nxt['open'], nxt['end'] - 5
    if pos:
        b = day[idx[CLOSE_AT] if CLOSE_AT in idx else -1]
        trades.append((pos, et, ent, b['end'], b['close']))
    return trades


def dollars(side, ent, ext):
    return round(side * (ext / ent - 1) * ent * NQ_PER_QQQ * PT - COST, 2)


def hhmm(m): return f'{m // 60:02d}:{m % 60:02d}'


def load_bars(path):
    raw = json.load(open(path))
    res = raw['data']['results'][0]['bars'] if 'data' in raw else raw
    out = []
    for b in res:
        if b.get('interpolated'): continue
        t = dt.datetime.fromisoformat(b['begins_at'].replace('Z', '+00:00')).astimezone(ET)
        out.append(dict(start=t, open=float(b['open_price']), high=float(b['high_price']), low=float(b['low_price']),
                        close=float(b['close_price']), volume=float(b.get('volume') or 0)))
    return out


def replay(date, path):
    S = sessions(load_bars(path)); ds = sorted(S)
    if date not in S: sys.exit(f'no complete session for {date} in the bars')
    prev = [S[d] for d in ds if d < date]
    if len(prev) < LOOKBACK: sys.exit(f'need {LOOKBACK} earlier sessions, have {len(prev)}')
    L = json.load(open(LEDGER))
    NB = L.setdefault('nqband', [])
    if any(t['date'] == date for t in NB) or date in L.setdefault('nqband_days', []):
        print(f'NQ band: {date} already recorded'); return
    tr = day_trades(S[date], prev)
    for side, et, ent, xt, ext in tr:
        NB.append(dict(date=date, side='long' if side > 0 else 'short', entry=hhmm(et), qqq_entry=ent,
                       exit=hhmm(xt), qqq_exit=ext, pnl=dollars(side, ent, ext)))
    L['nqband_days'].append(date)
    json.dump(L, open(LEDGER, 'w'), indent=1)
    import paper; paper.write_readme(paper.load())
    day_pnl = sum(dollars(*t[:1], t[2], t[4]) for t in tr)
    print(f'NQ band {date}: ' + ('no trade' if not tr else
          '; '.join(f"{'long' if t[0] > 0 else 'short'} {hhmm(t[1])}-{hhmm(t[3])} ${dollars(t[0], t[2], t[4]):+.0f}" for t in tr))
          + f' | day ${day_pnl:+.0f} | total ${sum(t["pnl"] for t in NB):+.0f}')


def readme(L):
    NB, days = L.get('nqband', []), L.get('nqband_days', [])
    out = ['', '## Rule 2: noise-band momentum, 1 MNQ (paper)', '',
           'Replayed after each close on QQQ 5-minute bars as a stand-in for NQ. Rules frozen as pre-registered. '
           'Backtest on NQ 1-minute 2023-2025: +$15 a trade, +$9,994 over 665 trades, worst drop -$3,048, '
           'but it missed its pass bar (t 1.85).', '']
    if not days: return out + ['Starts with the next trading day.']
    tot = sum(t['pnl'] for t in NB)
    out += [f'{len(days)} sessions, {len(NB)} trades, {sum(t["pnl"] > 0 for t in NB)} wins, total ${tot:+,.0f}.', '',
            '| Date | Side | In | Out | QQQ in | QQQ out | P&L |', '|---|---|---|---|---|---|---|']
    out += [f"| {t['date']} | {t['side']} | {t['entry']} | {t['exit']} | {t['qqq_entry']:.2f} | {t['qqq_exit']:.2f} | "
            f"${t['pnl']:+,.0f} |" for t in NB[-15:]]
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'replay': replay(sys.argv[2], sys.argv[3])
