"""Change-point-gated pairs trading on a relative-price (ratio) series.

Anchored to Dou, Gavioli-Akilagun, Tiwari & Yao "Pairs Trading: A Change Point
Perspective" (arXiv 2612.35567): pairs profit requires the spread between two
cointegrated assets to mean-revert, but crises and regime shifts can break the
cointegration for long stretches (and it can later return). They cast *when to
pause* and *when to resume* a pairs trade as ONLINE CHANGE-POINT DETECTION of the
switch between STRONG and WEAK mean reversion in the spread, and report a marked
Sharpe improvement over the unmonitored pairs strategy.

Here the "asset" is the cached BTC/ETH price-ratio series (close = BTC / ETH); its
per-bar pct-change ~= the return of a dollar-neutral long-BTC / short-ETH pair.
The repo's unconditional `pairs_meanrev` (z-score fade) was REJECTED on this exact
series (2026-09-23): the ratio trends with ETH/BTC-dominance rotations rather than
reverting to a stable band, so the fade is run over by every rotation. This
strategy adds the paper's missing piece: a reversion-strength regime gate that
pauses the fade when the spread stops mean-reverting.

Mechanism, look-ahead-free (the engine shifts positions by one bar):
  spread/dev  d_t = log(ratio) - rolling_mean(log(ratio), lookback)   # deviation from equilibrium
  z-score     z_t = d_t / rolling_std(log(ratio), lookback)
  base fade       = -1 if z_t > entry (rich: short BTC / long ETH);
                    +1 if z_t < -entry (cheap: long BTC / short ETH); else 0
  reversion   phi = rolling AR(1) coefficient of d_t over cp_window:
                    phi_t = Cov(d_t, d_{t-1}) / Var(d_{t-1})          # d_t ~ phi * d_{t-1}
  STRONG reversion  <=> phi_t <= phimax   (deviation decays: mean reversion present)
  WEAK / broken     <=> phi_t  > phimax   (deviation persists/explodes: cointegration lapsed)
  GATE: take the base fade only in the strong-reversion regime; FLAT otherwise.

phimax = 1.0 is the built-in CONTROL: an explosive phi > 1 is rare, so the gate is
then ~always open and cp_pairs ~ pairs_meanrev. The sweep therefore measures
directly whether the change-point gate adds value (apples-to-apples, exactly like
`trend_leverage`'s gamma=1 symmetric control).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .base import Strategy


class CPPairs(Strategy):
    name = "cp_pairs"

    @staticmethod
    def param_grid() -> list[dict]:
        grid = []
        for lookback in (40, 60, 90):
            for entry in (1.0, 1.5):
                for cp_window in (60, 120):
                    for phimax in (0.80, 0.90, 1.00):   # 1.00 ~ ungated control
                        grid.append({"lookback": lookback, "entry": entry,
                                     "cp_window": cp_window, "phimax": phimax})
        return grid

    def signals(self, df: pd.DataFrame) -> pd.Series:
        lookback = int(self.params.get("lookback", 60))
        entry = float(self.params.get("entry", 1.0))
        cp_window = int(self.params.get("cp_window", 120))
        phimax = float(self.params.get("phimax", 0.90))

        logc = np.log(df["close"].astype(float))
        mean = logc.rolling(lookback).mean()
        std = logc.rolling(lookback).std()
        dev = logc - mean                              # deviation from rolling equilibrium
        z = dev / std.replace(0.0, np.nan)

        # base z-score fade (identical rule to pairs_meanrev)
        base = pd.Series(0.0, index=df.index)
        base[z > entry] = -1.0                         # ratio rich  -> short BTC / long ETH
        base[z < -entry] = 1.0                         # ratio cheap -> long BTC / short ETH

        # rolling AR(1) reversion coefficient of the deviation:
        #   phi = Cov(d_t, d_{t-1}) / Var(d_{t-1})
        d_lag = dev.shift(1)
        cov = dev.rolling(cp_window).cov(d_lag)
        var = d_lag.rolling(cp_window).var()
        phi = cov / var.replace(0.0, np.nan)

        strong = phi <= phimax                         # change-point gate: strong-reversion regime
        pos = base.where(strong, 0.0)                  # trade only in-regime, else flat
        return pos.fillna(0.0)
