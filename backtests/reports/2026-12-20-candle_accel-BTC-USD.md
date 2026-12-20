# Backtest Report — candle_accel on BTC-USD — 2026-12-20



**Idea source:** 2026-12-20 Khoong Candle Acceleration (arXiv:2612.08094, Sec 4.1)  
**Verdict:** MIXED — weak edge, needs more data/robustness  
**Best params (stage-1 winner):** `{'k': 0.25}`  
**Data source:** cache

## Metrics
| Split | Sharpe | CAGR | MaxDD | Deflated-SR prob | Periods |
| --- | --- | --- | --- | --- | --- |
| Train (in-sample, best of grid) | 0.805 | 0.1793 | -0.4984 | 0.721 | 2045 |
| Test (out-of-sample, realistic costs) | 0.308 | 0.0379 | -0.2118 | 1.0 | 857 |
| Full sample (winner) | 0.336 | 0.0524 | -0.5891 | 0.272 | 2922 |

## Stage-1 sweep (top configurations on train)
| Rank | Params | Sharpe | CAGR | MaxDD | Deflated-SR prob |
| --- | --- | --- | --- | --- | --- |
| 1 | `{'k': 0.25}` | 0.805 | 0.1793 | -0.4984 | 0.721 |
| 2 | `{'k': 0.1}` | 0.785 | 0.1864 | -0.5574 | 0.698 |
| 3 | `{'k': 1.0}` | 0.769 | 0.143 | -0.4347 | 0.69 |
| 4 | `{'k': 1.25}` | 0.765 | 0.134 | -0.367 | 0.687 |
| 5 | `{'k': 0.0}` | 0.741 | 0.1783 | -0.5152 | 0.649 |

## Notes & caveats
- Fails deflated-Sharpe (<0.95): likely overfit to the search grid.
- stage1 backend=vectorbt, stage2 engine=backtrader, grid=14 combos, data source=cache.

## Interpretation
- **Deflated-SR prob** is the probability the true Sharpe > 0 after penalising for the number of configurations tested. Treat < 0.95 as "not convincingly better than luck."
- A result is only worth advancing if it **survives the out-of-sample split** with positive Sharpe *and* passes the deflated-SR gate.

## Human read — MIXED, leans REJECT (do not advance)

**One-line verdict:** Khoong's Candle-Acceleration signal (arXiv:2612.08094, Sec 4.1) behaves on daily single-series BTC exactly as the paper frames its whole family — a **drawdown trade-off, not outperformance** — and is the **22nd straight daily-crypto non-advance**.

**What it is.** A genuinely new object for this book: a *2nd-order, volume-weighted* candle signal, `a_t = (V_{t-1}·body_{t-1}) / |V_{t-2}·body_{t-2}|`, long-or-flat on up-closes when `a_t ≥ K` (prior bar must be an up-body with volume, so `a_t>0`). Distinct from every 1st-order trend/momentum strategy already in the book (`tsmom`, `trend_filter`, `donchian`, `trend_leverage`). Self-test forced red first: the `a_t` math (a2=1, a3=2, a4=1.5, a6<0) was confirmed exact, the long-or-flat invariant holds, the `a_t>0` gate keeps a prior-down-body bar flat even on an up-close, and a deliberate look-ahead mis-shift (`q.shift(0)/q.shift(1)`) was shown to turn that check red for the predicted reason (buggy a2=2.000 vs correct 1.000). Real cached BTC-USD, 2922 bars (2018→2026), stage-1 vectorbt sweep of the paper's 14-value K grid, stage-2 backtrader OOS at ~15 bps/side.

**Why it does not advance.**
1. **Fails deflated-SR.** Train (k=0.25) 0.721, full-sample 0.272 — both well below 0.95. The OOS 1.0 is vacuous (single winning config carried forward, no multiple-comparison penalty at Sharpe>0).
2. **Does not beat buy-and-hold.** Reconciled by direct 252-ann computation on the same cache: **BTC B&H full Sharpe 0.639 / CAGR 21.4% / MaxDD −76.6%** vs candle_accel winner **0.336 / 5.2% / −58.9%** — trails on every axis. And **OOS the strategy's Sharpe (0.308) is statistically indistinguishable from B&H over the same 857-bar window (0.304)** while the strategy sits out 80% of it — i.e. no risk-adjusted outperformance, just less exposure.
3. **The only survivor is the exposure dial.** Winner is in the market just **19.5% of the time** (long-or-flat, flat on every down day by construction), buying OOS MaxDD −21.2% vs B&H −52.6% over the same window. That is crash insurance, not alpha — the identical signature to `vol_regime`/`trend_filter`/`gp_aim`/`trend_leverage`.

**The confirming tell on the new mechanism.** The genuinely-new *acceleration-magnitude* gate adds almost nothing: the loose k=0.25 (Sharpe 0.805) barely beats k=0.0 (rank 5, 0.741) in-sample — ~0.06 Sharpe — and the ranking is roughly flat-to-declining in K thereafter (tighter acceleration bands give lower CAGR). So once you strip the ~0.06 in-sample threshold effect that dies OOS, what remains is a **volume-gated 2-bar up-continuation filter** that happens to be long ~1 day in 5 — a low-exposure version of the trend axis this repo has rejected six times. The 2nd-order volume weighting does not manufacture a daily return signal where the 1st-order trend had none.

**Relation to the paper — confirms, does not falsify.** Khoong 2612.08094 never claims daily-return alpha; its own verdict across 8 US equity tickers and 4 intraday intervals is lower median return/Sharpe with smaller drawdowns, at **zero fees/slippage** and with cadence/params tuned on the same scored paths. On daily BTC with realistic costs the drawdown-trade-off profile survives and the (already absent) return edge stays absent — a faithful confirmation of the paper's framing and of this repo's standing "daily single-series crypto is tapped out" thesis.

**Standing conclusion (unchanged, now ~11× overdue).** The blocker is data **resolution**, not the signal object: a brand-new 2nd-order volume signal still collapses to an exposure dial on daily single-series BTC. Three *external* findings in the same 2026-12-20 digest independently reach the same daily-BTC null (ML next-day direction OOS AUC 0.49–0.54, 2612.18797; frozen hourly-BTC forecasters all net-negative at 10 bps, 2612.03609; look-ahead-free LLM index forecasts beat neither no-change nor B&H, 2612.04972). The highest-leverage next build remains the **hourly / multi-coin OHLCV loader** — the only thing that would let Khoong's benchmark-dependent companion signals (Volume Propulsion, Acceleration-Gap COR) and the window's cross-sectional risk cluster (higher-moment shrinkage, GIDF stat-arb) even be tested.