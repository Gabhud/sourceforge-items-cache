# Paper trading: SPY monthly put credit spreads

Paper only, no real orders. All variants trade only when SPY is above its 20-day average on the entry day (the Monday after each monthly options expiration). Updated each weekday after the close.

## Scoreboard

| Variant | Rules | Closed trades | Closed P&L | Open P&L |
|---|---|---|---|---|
| A | Current plan: 3% below, $10 wide, stop 2x | 0 | $0 | -$112 |
| B | Closer strike: 2% below, $10 wide, stop 2.5x | 0 | $0 | -$160 |
| C | Safer: 4% below, $5 wide x4, stop 2.5x | 0 | $0 | -$72 |
| D | Current plan + take profit at 75% | 0 | $0 | -$112 |

## Trades

| Variant | Opened | Expiry | Strikes | Qty | Credit | Stop at | Status | P&L |
|---|---|---|---|---|---|---|---|---|
| A | 2026-12-21 | 2027-01-15 | 710/700 | 2 | $226 | 2.26 | open | -$112 (open) |
| B | 2026-12-21 | 2027-01-15 | 715/705 | 2 | $280 | 3.50 | open | -$160 (open) |
| C | 2026-12-21 | 2027-01-15 | 700/695 | 4 | $156 | 0.98 | open | -$72 (open) |
| D | 2026-12-21 | 2027-01-15 | 710/700 | 2 | $226 | 2.26 | open | -$112 (open) |

B, C and D were added on 2026-12-30 and opened at the 2026-12-21 closing prices, the same entry day as A, so all four start together.

## Months skipped (SPY below its 20-day average)

| Date | SPY | 20-day avg |
|---|---|---|
| 2026-10-26 | 765.29 | 770.15 |
| 2026-11-23 | 722.42 | 747.81 |

## Daily open P&L (last 10 days)

| Date | SPY | A | B | C | D |
|---|---|---|---|---|---|
| 2026-12-22 | 728.69 | -$52 | -$62 | -$56 | -$52 |
| 2026-12-23 | 734.46 | +$48 | +$62 | +$20 | +$48 |
| 2026-12-24 | 740.11 | +$96 | +$122 | +$56 | +$96 |
| 2026-12-28 | 738.72 | +$108 | +$126 | +$64 | +$108 |
| 2026-12-29 | 736.25 | +$90 | +$106 | +$60 | +$90 |
| 2026-12-30 | 729.59 | +$12 | +$2 | +$4 | +$12 |
| 2026-12-31 | 723.11 | -$112 | -$160 | -$72 | -$112 |

## TLT month-end (paper)

Buy TLT at the close 4 trading days before the last trading day of each month, sell at that last close. $3,000 a trade. Backtest 2010-2026: +0.37% a hold, t 3.67, 61% wins.

No trades yet. First buy: 2027-01-25, sell 2027-01-29.

## Rule 2: noise-band momentum, 1 MNQ (paper)

Replayed after each close on QQQ 5-minute bars as a stand-in for NQ. Rules frozen as pre-registered. Backtest on NQ 1-minute 2023-2025: +$15 a trade, +$9,994 over 665 trades, worst drop -$3,048, but it missed its pass bar (t 1.85).

1 sessions, 1 trades, 1 wins, total $+88.

| Date | Side | In | Out | QQQ in | QQQ out | P&L |
|---|---|---|---|---|---|---|
| 2026-12-31 | short | 10:30 | 15:30 | 663.99 | 662.89 | $+88 |
