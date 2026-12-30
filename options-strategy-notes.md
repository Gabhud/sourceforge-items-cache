# Options strategy research notes (saved 2026-09-25)

Account: Robinhood "Agentic" account (the one Claude can trade in). Currently $0 buying power,
planning ~$5,000. Options level 2 (buy calls/puts; covered calls and cash-secured puts
to be confirmed). All work so far is planning/backtesting only; no orders placed.

"Best / conservative" below: best = take-profit fills if the option touches the target
intraday; conservative = only if it closes at/above the target (the realistic one).

## Current leading plan (parked)
1. **SPY monthly calls (Test A)**: buy 1 at-the-money SPY call ~30 days out on the first
   trading day after each monthly expiration; resting sell order at +25%; otherwise hold
   to expiration. Cost ~$800–1,350/contract.
   - Jan 2022 – Sep 2026, 56 trades: +$2,785 conservative (+$4,593 best), 46/56 wins.
   - By year (cons): 2022 +$2,023 · 2023 +$25 · 2024 +$1,684 · 2025 +$905 · 2026 −$1,848.
   - $5,000 → ~$7,800 over 4.7 yrs (~10%/yr); biggest drawdown ~$2,200.
   - Hold-to-expiry (no target) made more (+$6,245) but the balance would have fallen to $536 in 2022.
   - 200-day-average filter hurt; 3% stock stop hurt.
2. **Optional add-on: cash-secured puts (Test D)** on steady ~$20 stocks (SIRI, KHC),
   ~5% below price, ~30 days out, hold to expiry.
   - Last 12 months: SIRI +$467, KHC +$259, RIOT −$214; 31/36 wins. Needs $1.2–2.9k cash per put.
3. Next step when resumed: paper-trade A (+ optional D) with a scheduled daily run, no real orders.

Benchmark: $5,000 in SPY shares from Jan 2022 → about +78% (beat every option strategy tested).

## Tested and rejected
- Whale-flow stocks (IONQ, RIOT, JETS, BB, KHC, SIRI, MTCH), 30-day calls, 40% target, 6% stock stop:
  +10% best / −14% conservative over 6 months.
- 16-combo grid (3% vs 6% stock stop, 25% vs 40% target, liquid-4 vs all-7, 30 vs 60-day):
  60-day / 6% stop / +25% target looked best (+7% to +19%), but…
- Keeping only the winners (SIRI, MTCH, BB) with 2 contracts: +21% in-sample, **−23% on the
  prior 6 months**. Picking last period's winners did not carry forward.
- IWM / XLF at-the-money calls (Test B): −18% conservative. Deep in-the-money calls (Test C): −5%.
- 10% option-price stop-loss: stopped out 22 of 24 SPY/QQQ trades, mostly same day.

## Earnings plays (tested 2026-09-25)
8 stocks (NVDA, AAPL, MSFT, AMZN, META, GOOGL, TSLA, AMD), 55 reports Jan 2025 – Aug 2026, 1 position each.
- S1 buy call 7 days before, sell report-day close: +$7,797 (+11%), won 31/53.
- S2 buy call at report-day close, sell next open: +$8,639 (+14%), won 24/55.
- S3 straddle (call+put) at report-day close, sell next open: +$20,025 (+16%), won 28/55, worst −54%. Losing months 7 of 14.
- S4 buy call 7 days before, hold through report: +$16,939 (+23%), won only 22/53; monthly swings +180% to −84%.
  Putting the whole account in every earnings month: $5,000 → ~$505.
- S5 straddle 7 days before, sell before report: −$4,328.
- Profits came mostly from META and MSFT; TSLA, NVDA, AMD lost money in most versions.
- No strategy came near 50%/month on average; earnings only occur in ~8 of 12 months.

## Monthly straddles on cheaper stocks (tested 2026-09-25)
Buy call + put at the same near-the-money strike, ~4 weeks out, every month; SOFI, RIVN, RIOT, SNAP, NIO, F.
Sep 2025 – Aug 2026, 71 trades, avg cost ~$200 per straddle.
- Every one of 48 exit-rule combinations lost money: best was +30% target, hold otherwise: −$694 (−5%).
- Skipping earnings months: best −$115 (−1%) on 47 trades. Stop-losses and early exits made it worse.
- Only RIOT made money (+$1,014, 10 of 12); SOFI −30%, SNAP −19%.
- Why: outside earnings, these stocks rarely moved enough to beat the price paid for both options.

## Lessons
- A stop based on a 6% stock drop costs ~40–80% on a 30-day option.
- Cheap/illiquid option chains have wide spreads and bad prints; index ETFs are far more reliable.
- Always check a strategy on a period that wasn't used to design it.

## Forward paper check (2026-09-21 → 2026-10-23, no real orders)
Cycle 1 (entry 9/21, expired 10/16), done:
- SPY 766 call: bought 11.96 ($1,196); it closed at 15.94 the same day, so the +25% sell at 14.95 filled → **+$299**.
  If held to expiration instead (SPY 763.25 < 766) → −$1,196. The target made the difference.
- SIRI 26 put sold 0.40 → expired worthless → **+$40**. KHC 23 put sold 0.25 → expired worthless → **+$25**
  (KHC fell to ~21.8 in early October but recovered).
Cycle 2 (entry 10/19, expires 11/20), still open as of 10/23:
- SPY 767 call bought 14.58 ($1,458). Its high on 10/21 was 18.28, just over the 18.23 target, but it closed at 17.43 that day.
  Best case: filled, +$365. Conservative: still holding, value 10.42 → −$416.
- SIRI 25.5 put sold ~0.69–0.98, now ~0.44 (open interest 0, spread 0.03/0.85: hard to fill). KHC 22.5 put sold 0.45, now 0.18 (+$27).
Total so far: conservative ≈ $0 (+$364 closed, −$390 open); best ≈ +$780. SPY shares over the same period: −0.8%.
All three together need ~$6,000 of cash; with $5,000, run SPY plus one put.

## Three alternatives vs. the current plan (tested 2026-10-25)
SPY, 14 monthly rounds: buy/sell on the Monday after the monthly expiration (Sep 2025 – Oct 2026; the Nov round is still open,
valued at the 10/23 close). $0.02 per leg added for the bid/ask gap. Each strategy sized to roughly the same amount at risk
as one SPY call (~$1,300): 1 call, or 2 spreads / 2 iron condors.
- A (current plan): 1 at-the-money call, sell at +25%.
- T (trend switch): call if SPY is above its 50-day average, otherwise a put; sell at +25%.
- CDS (call debit spread): buy the at-the-money call, sell the call $10 higher; sell at +25%. About $560 each.
- PCS (put credit spread): sell a put 3% below SPY, buy a put $10 lower; buy back at 50% of the credit. Credit ~$100–200, risk ~$860 each.
- IC (iron condor): the put spread above plus a call spread 3% above SPY; buy back at 50%. Credit ~$200–480, risk ~$660 each.

| | A (1) | T (1) | CDS (x2) | PCS (x2) | IC (x2) |
|---|---|---|---|---|---|
| 13 finished rounds, conservative | −$348 | −$2,053 | +$520 | +$336 | +$414 |
| Same, best case (fills on intraday high) | +$1,029 | −$677 | | | |
| Including the open Nov round | −$768 | −$1,769 | +$292 | +$240 | +$466 |
| Last 7 rounds (Apr–Oct 2026, current market) | −$1,426 | −$722 | −$790 | **+$890** | +$786 |
| Losing rounds out of 14 | 4 | 4 | 4 | 2 | 3 |
| Worst single round | −$1,312 | −$1,316 | −$1,176 | −$1,686 | −$1,266 |
| Biggest drop from a high | −$2,230 | −$2,970 | −$1,582 | −$1,686 | −$3,490 |
- The trend switch was the worst: the signal flipped right before rallies (Nov 2025) and right before drops.
- The put credit spread won 12 of 14 rounds. Its one big loss (Feb 2026, SPY −6%) took back about 5 months of gains.
- The iron condor lost 3 rounds in a row (Feb–Apr 2026) when SPY made big moves both ways.
- Since June, SPY has mostly stayed between 740 and 780. That suits selling spreads and hurts buying calls.

## Overnight research (2026-10-25): what actually holds up
Same backtester (bid/ask cost $0.02 per leg). Put spread = sell a put ~3% below SPY, buy one $10 lower, ~4 weeks out,
opened the Monday after each monthly expiration. "Stop 2x" = buy it back if it ever costs 2x what we collected
(checked at each daily close). 2 spreads = ~$1,700 at risk.

**SPY put spreads, 2 spreads, by exit rule (35 monthly rounds: 2022, Jan–Sep 2025, Sep 2025–Oct 2026)**
| Exit rule | Recent 14 mo | 2022 (bear market) | 2025 (April crash) | All 35 | Wins | Worst month | Biggest drop from a high |
|---|---|---|---|---|---|---|---|
| Hold to expiration | +$1,448 | −$1,194 | −$1,326 | −$1,072 | 27/35 | −$1,730 | −$5,200 |
| Stop at 3x credit | +$2,346 | +$294 | +$652 | +$3,292 | 27/35 | −$1,266 | −$2,448 |
| **Stop at 2x credit** | +$744 | +$850 | +$1,296 | **+$2,890** | 23/35 | **−$680** | **−$1,228** |
| Stop at 1.5x credit | +$70 | +$768 | +$678 | +$1,516 | 18/35 | −$560 | −$1,222 |
| Take profit at 50% + stop 2x | −$210 | +$1,092 | +$404 | +$1,286 | 25/35 | −$680 | −$1,134 |
- Without a stop, the recent year looked great but 2022 and 2025 lost money. **The stop is what makes this work.**
- Stop 2x was profitable in all three periods. That's about $80/month on ~$1,700 at risk.

**Other things tested (recent 14 months unless noted)**
- Weekly SPY put spreads (2% below, $5 wide, 53 weeks): about breakeven (+$730 holding, −$100 to −$1,068 with stops).
  Payments of ~$40 are too small after costs. Not worth it.
- QQQ put spreads (x2, $10 wide): +$1,460 hold, +$1,686 with a 3x stop. OK, but no better than SPY, and riskier.
- IWM put spreads (x4, $5 wide): −$1,904 hold, −$872 with a stop. Small caps fell below the strike too often.
- Mixing SPY + QQQ + IWM: worse than SPY alone. In Feb 2026 everything fell together, including gold (−13%) and bonds (TLT −4%).
- Bear call spreads (sell a call 3% above): +$1,654 over 14 months, but −$288 in the last 7.
  Switching put/call spread by trend: +$796. Not tested on 2022/2025.
- Iron condors held to expiration: +$2,744 over 14 months, but a −$3,490 drop from the high. Not stress-tested.
- Buying calls / trend-switched calls or puts: lost money in the recent year (see above).

## Refinements (2026-10-25), same 35 rounds, 2 spreads, stop 2x unless noted
| Change | Total | Trades | Wins | Worst | Biggest drop from a high |
|---|---|---|---|---|---|
| Baseline (stop 2x) | +$2,890 | 35 | 23 | −$680 | −$1,228 |
| Stop 2.5x instead | +$2,944 | 35 | 26 | −$1,266 | −$2,502 |
| **Skip the month if SPY opens below its 20-day average** | **+$3,746** | 19 | 16 | **−$454** | **−$566** |
| Skip if below 50-day average | +$2,214 | 20 | 15 | −$454 | −$566 |
| Skip if below 200-day average | +$2,366 | 20 | 15 | −$452 | −$566 |
| Also exit if SPY closes within 1% of the short strike | +$2,722 | 35 | 21 | −$560 | −$800 |
- The 20-day filter helped in every period: 2022 +$850 → +$1,338, 2025 +$1,296 → +$1,342, recent +$744 → +$1,066.
  But it trades only about half the months.
- On 10/23, SPY closed at 759.97, below its 20-day average of 770.15, so the filter would skip the 10/26 entry.
  The paper trade follows the base plan as agreed.
- Paper trading started: daily scheduled task at 4:20 PM ET; ledger in paper/.

## Refinement grid (backtest run 2026-12-30)

288 variations of the monthly SPY put credit spread, same 36 cycles (Dec 2021 to Nov 2026: 2022 bear market,
Dec 2024 to Aug 2025 incl. the April crash, and Sep 2025 to Dec 2026). About $1,800 at risk per month; entry at the
entry-day open, $0.02/leg costs, stop checked on daily closes, strikes on a $5 grid.

Tested: short strike 2% / 3% / 4% below SPY; $5 or $10 wide; stop at 2x / 2.5x / 3x credit; take profit at 50% / 75%
of credit or none; close 5 trading days early or not; 20-day filter on/off; monthly vs. a second entry every two weeks.

| Variant | Total | 2022 | 2025 | Recent | Trades (wins) | Worst month | Max drawdown |
|---|---|---|---|---|---|---|---|
| **A. Current plan**: 3%, $10, stop 2x, filter | +$3,614 | +$982 | +$1,438 | +$1,194 | 19 (16) | -$454 | -$566 |
| **B.** 2%, $10, stop 2.5x, filter | **+$6,008** | +$1,196 | +$1,798 | +$3,014 | 19 (18) | -$828 | -$828 |
| 2%, $10, stop 2x, filter | +$5,438 | +$1,324 | +$1,798 | +$2,316 | 19 (17) | -$700 | -$700 |
| 2%, $5, stop 2.5x, filter (highest total) | +$6,529 | +$655 | +$2,218 | +$3,656 | 19 (17) | -$1,255 | -$1,255 |
| **C.** 4%, $5, stop 2.5x, filter | +$4,018 | +$1,382 | +$916 | +$1,720 | 19 (18) | -$576 | -$576 |
| **D.** Current plan + take profit 75% | +$3,088 | +$1,070 | +$1,126 | +$892 | 19 (16) | -$454 | -$566 |
| Current plan + take profit 50% | +$1,858 | +$624 | +$760 | +$474 | 19 (16) | -$454 | -$566 |
| Current plan, close 5 days early | +$2,490 | +$746 | +$1,298 | +$446 | 19 (15) | -$454 | -$566 |
| Two-week entries (best version) | +$1,879 | -$823 | +$882 | +$1,820 | 24 (16) | -$542 | -$1,950 |
| Current plan, no filter | +$1,402 | +$818 | +$1,364 | -$780 | 36 (23) | -$1,158 | -$2,290 |

Findings:
- Closer strikes (2%) collected enough extra credit to beat 3% in every period, at the cost of a bigger worst month.
- A slightly looser stop (2.5x) beat 2x for 2% and 4% strikes. 3x was too loose.
- Taking profits early or closing a week early always lowered profit and never reduced the worst loss.
- The second entry every two weeks lost money in 2022 and doubled the drawdown. Rejected.
- The 20-day filter remained the most important rule.
- Caveat: the best rows were picked out of 288 tries on 19 trades, so some of the edge is luck. That is why B, C and D are
  being paper-traded next to A instead of replacing it.

Paper variants started 2026-12-30 (backdated to the 2026-12-21 entry prices): A current, B 2%/$10/2.5x,
C 4%/$5 x4/2.5x, D current + 75% take profit. See paper/README.md.

## Ideas from the Strategy Ledger, tested 2026-12-31

Rules and pass bars were written down first: research/prereg-2026-12-31.md.

**Test 1. "Up day" entry gate on the monthly spreads: FAILED.** Enter only if SPY closed up on the entry day, priced at the
entry-day close, against the same rules entered at the close without the gate.
| | Total | 2022 | 2025 | Recent | Trades | Worst |
|---|---|---|---|---|---|---|
| A at the close, no gate | +$4,689 | +$1,351 | +$1,206 | +$2,132 | 19 | -$430 |
| A at the close, up-day gate | +$2,633 | +$855 | +$966 | +$812 | 9 | $0 |
| B at the close, no gate | +$4,761 | +$1,109 | +$1,656 | +$1,996 | 19 | -$834 |
| B at the close, up-day gate | +$2,363 | +$855 | +$1,356 | +$152 | 9 | -$712 |
The gate won 17 of 18 trades but skipped half the months and lowered profit in every period. Keep the current rules.
(Entering at the close instead of the open was better for A and worse for B, so that is noise; no change.)

**Test 2. TLT month-end: PASSED.** Buy TLT at the close 4 trading days before the month's last trading day, sell at the
last day's close. Robinhood data before 2010 has fake 15-50% jumps, so 2010-2026 only (203 months).
| | Avg per month | Excess over other days | t | 2010-17 | 2018-26 | 2023-26 | Wins |
|---|---|---|---|---|---|---|---|
| TLT 4 days (the pre-stated rule) | +0.37% | +0.43% | 3.67 | +0.52% | +0.34% | +0.33% | 61% |
| TLT 2 days | +0.25% | +0.26% | 2.97 | | | | 56% |
| TLT 6 days | +0.53% | +0.68% | 4.77 | | | | 60% |
| IEF 4 days (check) | +0.23% | +0.26% | 4.89 | | | | 62% |
Beat 99.9% of random 4-day holds. Years: 15 of 17 positive; 2022 -2.2%, 2026 -6.9%.
Size: about $105/year on $3,000 (about 3.5%/yr), with the money free the other ~17 days a month.

**Test 3. Ledger checker on the spread backtests.**
- A: t 3.27 on 19 trades; bar for the ~12 versions tried when A was chosen is 2.63 (passes). Without its 10 best trades: +$216.
- B: t 4.33; bar for 288 tries is 3.57 (passes). Without its 10 best trades: +$1,456. Survives twice our costs.
- Both flagged for a small sample (19 trades). The 288 versions were highly correlated, so that bar is strict.

## Micro-futures rules on NQ 1-minute data, tested 2026-12-31

Data: user-supplied NQ 1-minute bars 2022-12-26 to 2025-12-11 (735 full sessions). Regular session only, 1 MNQ,
$3 a round trip. Rules and pass bar written first: research/prereg-futures-2026-12-31.md. Code: research/futures_backtest.py.

| | Trades | Net per MNQ | $ a trade | 2023 | 2024 | 2025 | t (bar 2.5) | Beats random | Without 10 best days | Max drop |
|---|---|---|---|---|---|---|---|---|---|---|
| Rule 1: channel breakout + prior-day filter | 679 | -$1,220 | -$1.80 | -$1,626 | +$6,076 | -$5,917 | -0.23 | 49% | -$9,646 | -$8,782 |
| Rule 2: noise-band momentum | 665 | +$9,994 | +$15.03 | +$3,523 | +$2,778 | +$3,694 | 1.85 | 94.7% | +$142 | -$3,048 |

- Rule 1: closed. No edge, and random entries did as well.
- Rule 2: missed the pass bar on t, on random entries (94.7% vs 95%) and on the best-days test, but was positive in every year
  and at twice the cost. A near miss, matching the ledger's own verdict on this idea (level 4, "ten days made 90% of the
  profit"). Per the pre-registration it is not tuned. Next step is new data only: ES, NQ before 2023 and after 2025-12-11,
  and a forward paper record with the settings frozen.
