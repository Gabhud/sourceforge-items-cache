# Pre-registered futures tests (written 2026-12-31 before any result was computed)

Data: user-supplied NQ 1-minute bars, 2022-12-26 to 2025-12-11 (ET timestamps, overnight included).
Tested on the regular session only (09:30-16:00 ET). Sized as 1 MNQ ($2 a point).
Costs per round trip: $3.00 = commission/fees about $1.50 + 1 tick (0.25 pt) slippage each side.
Fills: entries at the next 1-minute bar's open after the signal bar closes. A stop fills at the stop price, or at the
bar's open if the bar opens beyond it (gap). Exits at the 15:55 bar's close if still open. One position at a time.

## Rule 1: Channel breakout with a prior-day filter (our own version of ledger R002)
- Bars: 5-minute, built from the 1-minute data.
- Prior-day filter: longs only if yesterday's regular-session close was above yesterday's midpoint (high+low)/2;
  shorts only if below.
- Entry, from 10:00 on: a 5-minute close above the highest high of the previous 12 five-minute bars (long), or below
  the lowest low (short), in the direction the filter allows. At most one trade a day.
- Stop: the other side of that 12-bar channel at entry. No target. Flat at 15:55.

## Rule 2: Noise-band intraday momentum (Zarattini, Aziz & Barbon 2024, as ledger R007)
- Band at minute m of the day: open x (1 +/- s_m), where s_m is the average over the previous 14 days of
  |close at minute m / that day's open - 1|. Upper band uses max(open, prior close), lower uses min(open, prior close).
- Checks every 30 minutes from 10:00 to 15:30 on the 1-minute close at that time.
  Long if price > upper band, short if price < lower band, else flat.
- Stop while in a trade: long exits if price at a check is below max(upper band, session VWAP); short mirror.
  May re-enter or reverse at a later check. Flat at 15:55.

## Pass bar (both rules; 2 rules tried)
- t >= 2.5 on daily results after costs.
- Positive in each of 2023, 2024 and 2025.
- Still positive at twice the cost, and without the 10 best days.
- Beats random entries (same side, holding time and time of day) in the ledger's checker.
If a rule fails, it is closed. No settings get tuned on this data.
