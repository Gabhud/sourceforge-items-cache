"""Write the paper-trading dashboard's data files from paper/ledger.json.

    python3 paper/export_dashboard.py OUT_DIR

Writes OUT_DIR/scoreboard.json, equity.json, trades.json and upcoming.json (JSON arrays of rows).
The fixed backtest curves live in paper/backtest_curves.json and are not rewritten.
"""
import json, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paper

NAMES = {
    'A': 'Spreads A: 3% below, $10 wide, stop 2x (current plan)',
    'B': 'Spreads B: 2% below, $10 wide, stop 2.5x',
    'C': 'Spreads C: 4% below, $5 wide x4, stop 2.5x',
    'D': 'Spreads D: plan A + take profit at 75%',
    'TLT': 'TLT month-end, $3,000',
    'MNQ': 'Rule 2 noise-band momentum, 1 MNQ',
}
# Paper bankroll for each strategy: what it starts with. Balance = bankroll + profit so far.
BANKROLL = {'A': 2000, 'B': 2000, 'C': 2000, 'D': 2000, 'TLT': 3000, 'MNQ': 3000}
SPREAD_ENTRY_DAYS = ['2027-01-19', '2027-02-22', '2027-03-22', '2027-04-19', '2027-05-24', '2027-06-21',
                     '2027-07-19', '2027-08-23', '2027-09-20', '2027-10-18', '2027-11-22', '2027-12-20']


def main(out):
    L = paper.load()
    os.makedirs(out, exist_ok=True)
    trades, marks = L['trades'], L['marks']
    tlt, nq = L.get('tlt', []), L.get('nqband', [])

    # ---- trades table
    rows = []
    for i, t in enumerate(trades):
        last = next((m for m in reversed(marks) if m['strategy'] == t['strategy'] and m['date'] >= t['opened']), None)
        pnl = t['pnl'] if 'pnl' in t else (last['open_pnl'] if last else 0)
        rows.append(dict(id=f"S{i+1}", strategy=t['strategy'], opened=t['opened'], closed=t.get('closed', ''),
                         position=f"{t['short_k']:.0f}/{t['long_k']:.0f} put spread x{t['qty']}, exp {t['expiry']}",
                         status=t['status'], pnl=round(pnl)))
    for i, t in enumerate(tlt):
        rows.append(dict(id=f"T{i+1}", strategy='TLT', opened=t['bought'], closed=t.get('sold', ''),
                         position=f"{t['shares']} sh TLT @ {t['buy_price']:.2f}", status=t['status'], pnl=t.get('pnl', 0)))
    for i, t in enumerate(nq):
        rows.append(dict(id=f"N{i+1}", strategy='MNQ', opened=t['date'], closed=t['date'],
                         position=f"{t['side']} {t['entry']}-{t['exit']} ET", status='closed', pnl=round(t['pnl'])))
    rows.sort(key=lambda r: (r['opened'], r['id']), reverse=True)
    json.dump(rows, open(os.path.join(out, 'trades.json'), 'w'), indent=0)

    # ---- equity curves: closed P&L to date + open P&L that day
    dates = sorted({m['date'] for m in marks} | set(L.get('nqband_days', [])) |
                   {t.get('sold', '') for t in tlt} - {''} | {t['opened'] for t in trades})
    eq = []
    for s in 'ABCD':
        st = [t for t in trades if t['strategy'] == s]
        if not st: continue
        for d in dates:
            if d < min(t['opened'] for t in st): continue
            closed = sum(t['pnl'] for t in st if 'pnl' in t and t['closed'] <= d)
            closed_today = any('pnl' in t and t['closed'] == d for t in st)
            m = next((m for m in reversed(marks) if m['strategy'] == s and m['date'] == d), None)
            eq.append(dict(date=d, strategy=s, pnl=round(closed + (m['open_pnl'] if m and not closed_today else 0))))
    if tlt:
        for d in dates:
            if d >= tlt[0]['bought']:
                eq.append(dict(date=d, strategy='TLT', pnl=round(sum(t.get('pnl', 0) for t in tlt if t.get('sold', '9') <= d))))
    nd = L.get('nqband_days', [])
    for d in sorted(nd):
        eq.append(dict(date=d, strategy='MNQ', pnl=round(sum(t['pnl'] for t in nq if t['date'] <= d))))
    json.dump(eq, open(os.path.join(out, 'equity.json'), 'w'), indent=0)

    # ---- scoreboard
    sb = []
    for s in ['A', 'B', 'C', 'D', 'TLT', 'MNQ']:
        if s in 'ABCD':
            st = [t for t in trades if t['strategy'] == s]
            closed = [t for t in st if 'pnl' in t]
            op = next((t for t in st if t['status'] == 'open'), None)
            last = next((m for m in reversed(marks) if m['strategy'] == s), None) if op else None
            openp = last['open_pnl'] if last else 0
            status = (f"Open: {op['short_k']:.0f}/{op['long_k']:.0f} exp {op['expiry']}" if op else 'Flat')
            n, cp, wins = len(closed), sum(t['pnl'] for t in closed), sum(t['pnl'] > 0 for t in closed)
            invested = round((op['short_k'] - op['long_k'] - op['credit']) * 100 * op['qty']) if op else 0  # most it can lose
        elif s == 'TLT':
            closed = [t for t in tlt if t['status'] == 'closed']; op = next((t for t in tlt if t['status'] == 'open'), None)
            n, cp, wins, openp = len(closed), sum(t['pnl'] for t in closed), sum(t['pnl'] > 0 for t in closed), 0
            status = f"Holding {op['shares']} sh since {op['bought']}" if op else 'Flat'
            invested = round(op['shares'] * op['buy_price']) if op else 0
        else:
            n, cp, wins, openp = len(nq), round(sum(t['pnl'] for t in nq)), sum(t['pnl'] > 0 for t in nq), 0
            status = f"{len(nd)} sessions replayed, flat after each close"
            invested = 0
        bal = BANKROLL[s] + round(cp + openp)
        sb.append(dict(strategy=s, name=NAMES[s], closed_trades=n, wins=wins, closed_pnl=round(cp),
                       open_pnl=round(openp), total_pnl=round(cp + openp), status=status,
                       bankroll=BANKROLL[s], balance=bal, invested=invested, cash=bal - invested))
    tot = {k: sum(r[k] for r in sb) for k in ('closed_trades', 'wins', 'closed_pnl', 'open_pnl', 'total_pnl',
                                              'bankroll', 'balance', 'invested', 'cash')}
    sb.append(dict(strategy='All', name='All paper strategies', status='', **tot))
    json.dump(sb, open(os.path.join(out, 'scoreboard.json'), 'w'), indent=0)

    # ---- upcoming events
    today = dt.date.today().isoformat()
    up = []
    exp = {}
    for t in trades:
        if t['status'] == 'open': exp.setdefault(t['expiry'], []).append(t['strategy'])
    for e, v in exp.items():
        up.append(dict(date=e, event=f"Open spreads {', '.join(sorted(v))} expire"))
    nxt = next((d for d in SPREAD_ENTRY_DAYS if d > today), None)
    if nxt: up.append(dict(date=nxt, event='Next spread entry day (if SPY is above its 20-day average)'))
    d = max(dt.date.today(), dt.date(2027, 1, 24))   # TLT paper trading starts with the 2027-01-25 buy
    if any(t['status'] == 'open' for t in tlt): d = dt.date.today()
    for _ in range(70):
        d += dt.timedelta(days=1); a = paper.tlt_action(d.isoformat())
        if a != 'NONE':
            up.append(dict(date=d.isoformat(), event=f"TLT {'buy' if a == 'BUY' else 'sell'} at the close"))
            if a == 'SELL' or len([u for u in up if u['event'].startswith('TLT')]) >= 2: break
    seen = set(); up = [u for u in sorted(up, key=lambda u: u['date']) if not (u['event'] in seen or seen.add(u['event']))]
    json.dump(up[:6], open(os.path.join(out, 'upcoming.json'), 'w'), indent=0)


if __name__ == '__main__':
    main(sys.argv[1])
