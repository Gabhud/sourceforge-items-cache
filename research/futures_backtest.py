import pandas as pd, numpy as np, sys
PT, COST = 2.0, 3.0   # MNQ $ per point, $ per round trip
d = pd.read_parquet('nq1m.parquet')[['t','open','high','low','close','volume']]
tm = d.t.dt.hour*60 + d.t.dt.minute
rth = d[(tm >= 9*60+31) & (tm <= 16*60)].copy()        # bars labelled by their END minute: 09:31..16:00
rth['date'] = rth.t.dt.date; rth['m'] = rth.t.dt.hour*60 + rth.t.dt.minute
days = [g.reset_index(drop=True) for _, g in rth.groupby('date') if len(g) >= 380]
E1555 = 15*60+55

def walk_stop(g, i0, side, stop, end=E1555):
    """from bar i0 (entry at its open) walk 1-min bars; return (exit_price, exit_time)."""
    for k in range(i0, len(g)):
        b = g.iloc[k]
        if side > 0 and b.low <= stop:  return (min(stop, b.open), b.t)
        if side < 0 and b.high >= stop: return (max(stop, b.open), b.t)
        if b.m >= end: return (b.close, b.t)
    b = g.iloc[-1]; return (b.close, b.t)

def rule1():
    tr = []
    for di in range(1, len(days)):
        y, g = days[di-1], days[di]
        mid = (y.high.max() + y.low.min()) / 2; ok = 1 if y.close.iloc[-1] > mid else -1
        g5 = g.assign(b=(g.m - (9*60+31)) // 5).groupby('b').agg(t=('t','last'), m=('m','last'), high=('high','max'),
                                                                   low=('low','min'), close=('close','last'))
        for j in range(12, len(g5)):
            bar = g5.iloc[j]
            if bar.m > 15*60+50: break
            hi, lo = g5.high.iloc[j-12:j].max(), g5.low.iloc[j-12:j].min()
            sig = 1 if bar.close > hi else (-1 if bar.close < lo else 0)
            if sig and sig == ok:
                i0 = int(np.searchsorted(g.m.values, bar.m, side='right'))   # next 1-min bar
                if i0 >= len(g): break
                ent = g.open.iloc[i0]; stop = lo if sig > 0 else hi
                px, xt = walk_stop(g, i0, sig, stop)
                tr.append(dict(entry_time=g.t.iloc[i0], exit_time=xt, side=sig, entry_price=ent, exit_price=px))
                break
    return pd.DataFrame(tr)

def rule2():
    tr = []; checks = list(range(10*60, 15*60+31, 30))
    # |close_m/open-1| per day per minute
    mov = []
    for g in days:
        o = g.open.iloc[0]; s = pd.Series((g.close/o - 1).abs().values, index=g.m.values); mov.append(s)
    for di in range(15, len(days)):
        g = days[di]; o = g.open.iloc[0]; pc = days[di-1].close.iloc[-1]
        sig_ = pd.concat(mov[di-14:di], axis=1).mean(axis=1)
        tp = (g.high + g.low + g.close) / 3; vwap = (tp*g.volume).cumsum() / g.volume.cumsum()
        pos, ent, et = 0, None, None
        for c in checks:
            k = int(np.searchsorted(g.m.values, c)); 
            if k >= len(g) or g.m.iloc[k] != c or c not in sig_.index: continue
            px = g.close.iloc[k]; ub = max(o, pc)*(1+sig_[c]); lb = min(o, pc)*(1-sig_[c])
            if k+1 >= len(g): break
            nxt = g.open.iloc[k+1]; nt = g.t.iloc[k+1]
            if pos > 0 and px < max(ub, vwap.iloc[k]) or pos < 0 and px > min(lb, vwap.iloc[k]):
                tr.append(dict(entry_time=et, exit_time=nt, side=pos, entry_price=ent, exit_price=nxt)); pos = 0
            if pos == 0:
                s = 1 if px > ub else (-1 if px < lb else 0)
                if s: pos, ent, et = s, nxt, nt
        if pos:
            k = int(np.searchsorted(g.m.values, E1555)); k = min(k, len(g)-1)
            tr.append(dict(entry_time=et, exit_time=g.t.iloc[k], side=pos, entry_price=ent, exit_price=g.close.iloc[k]))
    return pd.DataFrame(tr)

if __name__ == '__main__':
    pd.concat(days)[['t','close']].rename(columns={'t':'time'}).to_csv('bars_rth.csv', index=False)
    for nm, f in (('rule1', rule1), ('rule2', rule2)):
        t = f(); t.to_csv(f'{nm}.csv', index=False)
        net = t.side*(t.exit_price-t.entry_price)*PT - COST
        yr = net.groupby(pd.to_datetime(t.entry_time).dt.year).agg(['count','sum','mean']).round(1)
        print(nm, len(t), 'trades, net $', round(net.sum()), 'avg', round(net.mean(),1), 'win', f"{(net>0).mean():.0%}")
        print(yr.to_string())
