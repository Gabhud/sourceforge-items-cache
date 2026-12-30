# Paper trading dashboard

Live page: https://claude.ai/artifact/J2PPSu7iuH96K36be4AY2c (artifact slug 89dce5c0-e136-485b-a094-d14895e99d71)

The page (index.html, also stored in the artifact as files/index.html) draws five datasets, each an attached JSON file:
scoreboard, equity, trades, upcoming (rewritten daily) and backtest (fixed, from paper/backtest_curves.json).

Daily refresh, after the ledger is updated:
1. python3 paper/export_dashboard.py paper/dashboard/out
2. upload_asset the four files in paper/dashboard/out (scoreboard.json, equity.json, trades.json, upcoming.json).
3. For each, db_get datasets/<id> for its version, then db_write op update with
   {source: {url: <new /_blob/ url>}, updated: {at: <now, ISO UTC>, by: "Claude (daily paper-trading run)"}}.
   Old files stay attached (earlier versions read them).
