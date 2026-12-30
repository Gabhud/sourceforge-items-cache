"""Paper-trading ledger for SPY monthly put credit spreads, several rule variants side by side. No real orders.

All variants share the entry rule: on each monthly entry day, only trade if SPY is above its 20-day
average close. Each variant sells a put some distance below SPY and buys one lower, ~4 weeks out.
Cost to close is measured as mid + $0.02/leg (the same costs the backtest used).

Usage:
  python3 paper.py open   STRAT DATE EXPIRY SPY SHORT_K LONG_K SHORT_MID LONG_MID [SHORT_BID LONG_ASK]
  python3 paper.py mark   STRAT DATE SPY SHORT_MID LONG_MID [SHORT_ASK LONG_BID]
  python3 paper.py settle STRAT DATE SPY_CLOSE_ON_EXPIRY
  python3 paper.py skip   DATE SPY SMA20
  python3 paper.py strikes SPY            (prints each variant's strikes for an entry at this SPY price)
"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, 'ledger.json')
SLIP = 0.02

# d: short strike distance below SPY; w: spread width; stop: close when cost >= stop x credit;
# tp: close when cost <= (1 - tp) x credit; grid: strike rounding.
STRATS = {
    'A': dict(name='Current plan: 3% below, $10 wide, stop 2x', d=0.03, w=10, qty=2, stop=2.0, tp=None, grid=1),
    'B': dict(name='Closer strike: 2% below, $10 wide, stop 2.5x', d=0.02, w=10, qty=2, stop=2.5, tp=None, grid=5),
    'C': dict(name='Safer: 4% below, $5 wide x4, stop 2.5x', d=0.04, w=5, qty=4, stop=2.5, tp=None, grid=5),
    'D': dict(name='Current plan + take profit at 75%', d=0.03, w=10, qty=2, stop=2.0, tp=0.75, grid=1),
}

def load():
    L = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {'trades': [], 'marks': []}
    for t in L['trades']: t.setdefault('strategy', 'A')
    for m in L['marks']: m.setdefault('strategy', 'A')
    return L

def save(L):
    json.dump(L, open(LEDGER, 'w'), indent=1)
    write_readme(L)

def open_trade_of(L, s):
    return next((t for t in L['trades'] if t['strategy'] == s and t['status'] == 'open'), None)

def strikes(spy):
    spy = float(spy)
    for s, c in STRATS.items():
        ks = c['grid'] * round(spy * (1 - c['d']) / c['grid'])
        print(f"{s}: short {ks}, long {ks - c['w']}, qty {c['qty']}")

def open_trade(L, s, date, exp, spy, ks, kl, smid, lmid, sbid=None, lask=None, note=None):
    c = STRATS[s]
    if open_trade_of(L, s):
        sys.exit(f'{s} already has an open spread')
    credit = round(float(smid) - float(lmid) - 2 * SLIP, 2)
    t = dict(strategy=s, opened=date, expiry=exp, spy_at_open=float(spy), short_k=float(ks), long_k=float(kl),
             qty=c['qty'], credit=credit, stop_debit=round(credit * c['stop'], 2),
             tp_debit=round(credit * (1 - c['tp']), 2) if c['tp'] else None, status='open',
             natural_credit=round(float(sbid) - float(lask), 2) if sbid else None)
    if note: t['note'] = note
    L['trades'].append(t)
    print(f"{s} OPENED {exp} {ks}/{kl} put spread x{c['qty']}, credit {credit:.2f} (${credit*100*c['qty']:.0f}), "
          f"stop if cost >= {t['stop_debit']:.2f}" + (f", take profit if cost <= {t['tp_debit']:.2f}" if c['tp'] else ''))

def mark(L, s, date, spy, smid, lmid, sask=None, lbid=None):
    t = open_trade_of(L, s)
    if not t:
        print(f'{s}: no open spread'); return
    debit = round(max(float(smid) - float(lmid), 0) + 2 * SLIP, 2)
    pnl = round((t['credit'] - debit) * 100 * t['qty'])
    L['marks'].append(dict(strategy=s, date=date, spy=float(spy), debit=debit, open_pnl=pnl,
                           natural_debit=round(float(sask) - float(lbid), 2) if sask else None))
    if debit >= t['stop_debit']:
        t.update(status='stopped', closed=date, exit_debit=debit, pnl=pnl)
        print(f'{s} STOP HIT: bought back at {debit:.2f}, P&L ${pnl}')
    elif t.get('tp_debit') is not None and debit <= t['tp_debit']:
        t.update(status='took profit', closed=date, exit_debit=debit, pnl=pnl)
        print(f'{s} TAKE PROFIT: bought back at {debit:.2f}, P&L ${pnl}')
    else:
        print(f'{s} MARK {date}: SPY {spy}, cost to close {debit:.2f} (stop {t["stop_debit"]:.2f}), open P&L ${pnl}')

def settle(L, s, date, spy):
    t = open_trade_of(L, s)
    if not t:
        print(f'{s}: no open spread'); return
    x = float(spy)
    v = max(t['short_k'] - x, 0) - max(t['long_k'] - x, 0)
    pnl = round((t['credit'] - v) * 100 * t['qty'])
    t.update(status='expired', closed=date, exit_debit=round(v, 2), spy_at_expiry=x, pnl=pnl)
    print(f'{s} EXPIRED: SPY {x}, value {v:.2f}, P&L ${pnl}')

def skip(L, date, spy, sma):
    L.setdefault('skips', []).append(dict(date=date, spy=float(spy), sma20=float(sma)))
    print(f'SKIPPED {date}: SPY {spy} below 20-day average {sma}')

def usd(v):
    return f"{'+' if v > 0 else '-' if v < 0 else ''}${abs(v):,}"

def write_readme(L):
    lines = ['# Paper trading: SPY monthly put credit spreads', '',
             'Paper only, no real orders. All variants trade only when SPY is above its 20-day average on the entry day '
             '(the Monday after each monthly options expiration). Updated each weekday after the close.', '',
             '## Scoreboard', '', '| Variant | Rules | Closed trades | Closed P&L | Open P&L |', '|---|---|---|---|---|']
    for s, c in STRATS.items():
        done = [t for t in L['trades'] if t['strategy'] == s and t['status'] != 'open']
        ot = open_trade_of(L, s)
        last = next((m for m in reversed(L['marks']) if m['strategy'] == s), None) if ot else None
        op = usd(last['open_pnl']) if last else ('$0' if ot else '-')
        lines.append(f"| {s} | {c['name']} | {len(done)} | {usd(sum(t['pnl'] for t in done))} | {op} |")
    lines += ['', '## Trades', '', '| Variant | Opened | Expiry | Strikes | Qty | Credit | Stop at | Status | P&L |',
              '|---|---|---|---|---|---|---|---|---|']
    for t in L['trades']:
        last = next((m for m in reversed(L['marks']) if m['strategy'] == t['strategy']), None) if t['status'] == 'open' else None
        pnl = usd(t['pnl']) if 'pnl' in t else (f"{usd(last['open_pnl'])} (open)" if last else 'open')
        lines.append(f"| {t['strategy']} | {t['opened']} | {t['expiry']} | {t['short_k']:.0f}/{t['long_k']:.0f} | {t['qty']} | "
                     f"${t['credit']*100*t['qty']:.0f} | {t['stop_debit']:.2f} | {t['status']} | {pnl} |")
    if any(t.get('note') for t in L['trades']):
        lines += ['', 'B, C and D were added on 2026-12-30 and opened at the 2026-12-21 closing prices, '
                  'the same entry day as A, so all four start together.']
    if L.get('skips'):
        lines += ['', '## Months skipped (SPY below its 20-day average)', '', '| Date | SPY | 20-day avg |', '|---|---|---|']
        lines += [f"| {k['date']} | {k['spy']:.2f} | {k['sma20']:.2f} |" for k in L['skips']]
    if L['marks']:
        dates = sorted({m['date'] for m in L['marks']})[-10:]
        lines += ['', '## Daily open P&L (last 10 days)', '', '| Date | SPY | ' + ' | '.join(STRATS) + ' |',
                  '|---|---|' + '---|' * len(STRATS)]
        for d in dates:
            ms = {m['strategy']: m for m in L['marks'] if m['date'] == d}
            spy = next(iter(ms.values()))['spy']
            lines.append(f"| {d} | {spy:.2f} | " + ' | '.join(usd(ms[s]['open_pnl']) if s in ms else '' for s in STRATS) + ' |')
    open(os.path.join(HERE, 'README.md'), 'w').write('\n'.join(lines) + '\n')

if __name__ == '__main__':
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'strikes':
        strikes(*args); sys.exit()
    L = load()
    {'open': open_trade, 'mark': mark, 'settle': settle, 'skip': skip}[cmd](L, *args)
    save(L)
