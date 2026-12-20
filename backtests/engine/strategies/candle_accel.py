"""Candle Acceleration — the daily, single-asset, benchmark-free signal from
Khoong, "Novel Physics-Inspired Trading Signals from OHLCV Data" (arXiv:2612.08094,
Sec 4.1).

The paper proposes a family of OHLCV-only, long-or-flat signals (Candle
Acceleration, Acceleration-Gap COR, Critical Slowing, Spin Consensus, Volume
Propulsion, Oscillator Well), tested on 8 US equity tickers at intraday intervals
against SPY. Its own verdict is a **drawdown trade-off, not outperformance**: the
physics family cuts median max-drawdown vs RSI comparators but has lower median
return and Sharpe at 15m/30m/1h — and that is at ZERO fees/slippage, with cadence
and parameters tuned on the same scored paths.

Of the family, **Candle Acceleration (Sec 4.1)** is the only signal that is
single-asset and benchmark-free (the others carry a market-beta / SPY term), so it
is the one that maps cleanly onto this repo's single-series daily BTC-USD cache.

Verbatim mechanism (Sec 3.1-3.2 common rules + Sec 4.1):
  * body  B_t = C_t - O_t ;  Q_t = V_t * B_t  (signed volume-weighted candle body)
  * a_t   = Q_{t-1} / |Q_{t-2}|  (acceleration ratio of the volume-weighted body;
            undefined if Q_{t-2} = 0). Lookback = 2 bars, PAST-only.
  * up    U_t = 1{C_t > C_{t-1}}
  * Long entry: a_t >= K AND a_t > 0 AND U_t = 1.  (a_t>0 requires Q_{t-1}>0, i.e.
            the prior bar was an up-body with positive volume.)
  * Exit: a valid a_t that fails entry, or U_t = 0. There is NO max-hold for this
          rule, so the position reduces to a stateless gate: long iff the entry
          condition holds at bar t, flat otherwise.
  * Long-or-flat only (no shorts). The paper executes at the open of bar t+1; this
    engine shifts the whole position series by one bar and uses close-to-close
    returns — the repo's standing approximation.

Why this is a GENUINELY NEW object for the book (not a relabelled trend):
  * `tsmom`/`trend_filter`/`donchian`/`trend_leverage` are all 1st-order price
    trend (sign/level of past returns). Candle Acceleration is **2nd-order and
    volume-weighted**: a ratio of consecutive (volume x body), i.e. is the
    buying-pressure *accelerating*. Neither the acceleration (ratio-of-ratios)
    structure nor the volume weighting has been tested here before.

Falsifiable prediction (repo thesis + the paper's own framing): on daily
single-series BTC the acceleration gate will behave like every prior single-series
signal — collapse out-of-sample to a crash-insurance exposure dial (lower
drawdown, no return alpha) and FAIL the deflated-Sharpe gate, NOT beating
buy-and-hold. That would be the 22nd straight daily-crypto non-advance and would
*confirm* (not falsify) Khoong's "drawdown trade-off, not outperformance." If the
deflated-SR gate PASSES out-of-sample and the strategy beats B&H risk-adjusted,
that would falsify "daily single-series crypto is tapped out" and say that
volume-weighted body acceleration carries a real daily BTC edge.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .base import Strategy

# The paper's K grid for Candle Acceleration (Sec 4.1), verbatim.
_K_GRID = (0.0, 0.1, 0.25, 0.4, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0)


def _acceleration(df: pd.DataFrame) -> tuple[pd.Series, pd.Series]:
    """Return (a_t, up_t). Both are look-ahead-free: a_t uses bars t-1, t-2; the
    engine's shift(1) then enters at t+1."""
    open_ = df["open"].astype(float)
    close = df["close"].astype(float)
    vol = df["volume"].astype(float)

    body = close - open_
    q = vol * body                       # signed volume-weighted candle body
    num = q.shift(1)                      # Q_{t-1}
    den = q.shift(2).abs()               # |Q_{t-2}|
    a = num / den.replace(0.0, np.nan)   # undefined when Q_{t-2} == 0
    up = close > close.shift(1)          # U_t
    return a, up


class CandleAccel(Strategy):
    name = "candle_accel"

    @staticmethod
    def param_grid() -> list[dict]:
        # Sweep only the entry threshold K, exactly the paper's Sec 4.1 grid.
        return [{"k": k} for k in _K_GRID]

    def signals(self, df: pd.DataFrame) -> pd.Series:
        k = float(self.params.get("k", 0.0))
        a, up = _acceleration(df)
        entry = a.notna() & (a >= k) & (a > 0) & up
        return entry.astype(float)       # 1.0 = long, 0.0 = flat (never short)


if __name__ == "__main__":
    # ponytail: force the PREDICTED structural behaviour red first.
    #   (1) long-or-flat invariant: positions must be in {0,1}, never -1;
    #   (2) the a_t>0 gate must KILL a long when the prior bar was a down-body,
    #       even on an up-close (if the gate were dropped, this goes long -> red);
    #   (3) entries must FIRE on a hand-built accelerating up-sequence at K=0;
    #   (4) the threshold must BITE: long-count is monotone non-increasing in K.
    # Build bars so Q_t = V_t*(C_t-O_t) is exactly known.
    idx = pd.date_range("2020-01-01", periods=7, freq="D")
    # open, close chosen so bodies are +1,+1,+2,+3,+4,-2,+4 ; volume flat at 10.
    opens = [99.0, 100.0, 101.0, 103.0, 106.0, 110.0, 108.0]
    closes = [100.0, 101.0, 103.0, 106.0, 110.0, 108.0, 112.0]
    vol = [10.0] * 7
    df = pd.DataFrame(
        {"open": opens, "high": [max(o, c) for o, c in zip(opens, closes)],
         "low": [min(o, c) for o, c in zip(opens, closes)], "close": closes,
         "volume": vol},
        index=idx,
    )
    # Q = [10,10,20,30,40,-20,40];  a_t = Q_{t-1}/|Q_{t-2}|:
    #   a2=10/10=1, a3=20/10=2, a4=30/20=1.5, a5=40/30=1.333, a6=-20/40=-0.5
    a, up = _acceleration(df)
    assert abs(a.iloc[2] - 1.0) < 1e-9 and abs(a.iloc[3] - 2.0) < 1e-9, "a_t math wrong"
    assert abs(a.iloc[4] - 1.5) < 1e-9, "a_t math wrong"
    assert a.iloc[6] < 0, "bar6 acceleration should be negative (prior bar was a down-body)"

    pos0 = CandleAccel(k=0.0).signals(df)
    assert set(pos0.dropna().unique()) <= {0.0, 1.0}, "long-or-flat: positions must be {0,1}"
    # (2) gate: bar6 is an up-close (112>108) but prior body was negative -> a6<0 -> FLAT.
    assert pos0.iloc[6] == 0.0, "a_t>0 gate must keep bar6 flat despite the up-close (red if gate dropped)"
    # (3) entries fire on the accelerating up-run at K=0.
    assert pos0.iloc[2] == 1.0 and pos0.iloc[3] == 1.0 and pos0.iloc[4] == 1.0, "entries must fire at K=0"
    # (4) threshold bites: long-count monotone non-increasing in K.
    counts = [int(CandleAccel(k=k).signals(df).sum()) for k in _K_GRID]
    assert all(counts[i] >= counts[i + 1] for i in range(len(counts) - 1)), \
        f"long-count must be non-increasing in K, got {counts}"
    assert counts[0] > counts[-1], f"K=0 must fire more than K=4, got {counts[0]} vs {counts[-1]}"

    print(f"OK: candle_accel self-test — positions in {{0,1}}, a_t>0 gate holds, "
          f"entries fire at K=0, long-count by K = {counts}")
