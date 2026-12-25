# Backtest Report — cp_pairs on BTCETH-RATIO — 2026-12-25



**Idea source:** 2026-12-25 "Pairs Trading: A Change Point Perspective" (2612.35567)  
**Verdict:** REJECT — no edge after costs and OOS  
**Best params (stage-1 winner):** `{'lookback': 40, 'entry': 1.0, 'cp_window': 120, 'phimax': 0.9}`  
**Data source:** cache

## Metrics
| Split | Sharpe | CAGR | MaxDD | Deflated-SR prob | Periods |
| --- | --- | --- | --- | --- | --- |
| Train (in-sample, best of grid) | 0.468 | 0.0194 | -0.0625 | 0.151 | 2004 |
| Test (out-of-sample, realistic costs) | 0.744 | 0.0096 | -0.0032 | 1.0 | 840 |
| Full sample (winner) | -0.277 | -0.0357 | -0.3612 | 0.002 | 2864 |

## Stage-1 sweep (top configurations on train)
| Rank | Params | Sharpe | CAGR | MaxDD | Deflated-SR prob |
| --- | --- | --- | --- | --- | --- |
| 1 | `{'lookback': 40, 'entry': 1.0, 'cp_window': 120, 'phimax': 0.9}` | 0.468 | 0.0194 | -0.0625 | 0.151 |
| 2 | `{'lookback': 90, 'entry': 1.0, 'cp_window': 120, 'phimax': 0.9}` | 0.397 | 0.006 | -0.011 | 0.058 |
| 3 | `{'lookback': 90, 'entry': 1.5, 'cp_window': 120, 'phimax': 0.9}` | 0.342 | 0.0035 | -0.001 | 0.011 |
| 4 | `{'lookback': 60, 'entry': 1.0, 'cp_window': 120, 'phimax': 0.9}` | 0.333 | 0.012 | -0.0472 | 0.071 |
| 5 | `{'lookback': 90, 'entry': 1.5, 'cp_window': 60, 'phimax': 1.0}` | 0.287 | 0.0303 | -0.3777 | 0.09 |

## Notes & caveats
- Fails deflated-Sharpe (<0.95): likely overfit to the search grid.
- stage1 backend=vectorbt, stage2 engine=backtrader, grid=36 combos, data source=cache.

## Human read (verdict: REJECT — the gate works exactly as the paper claims, but confirms there is no reverting-regime return to harvest on daily BTC/ETH)

**Anchor.** Dou, Gavioli-Akilagun, Tiwari & Yao, *"Pairs Trading: A Change Point Perspective"* ([2612.35567](https://arxiv.org/abs/2612.35567), q-fin.TR / stat.ME). Their thesis: pairs profit needs the spread to mean-revert, crises/regime shifts can break cointegration for long stretches (and it can return), so *when to pause* and *when to resume* is an **online change-point detection** of the switch between **strong and weak mean reversion**; their monitored strategy posts a marked Sharpe gain over the unmonitored one.

**What `cp_pairs` is.** The repo's unconditional `pairs_meanrev` z-score fade was REJECTED on this very BTC/ETH-ratio series (2026-09-23: train Sharpe −0.001, OOS −0.555) precisely because the ratio *trends* with ETH/BTC-dominance rotations rather than reverting. `cp_pairs` adds the paper's missing piece: a **reversion-strength regime gate** — a rolling AR(1) coefficient of the spread deviation, φ_t = Cov(d_t,d_{t-1})/Var(d_{t-1}); trade the identical z-fade **only** when φ_t ≤ φmax (strong reversion), else flat. `φmax=1.0` is a built-in ungated control (≡ `pairs_meanrev`, verified bit-exact on all 2864 bars where the gate is open). Self-test forced red first: the AR(1) estimator recovers φ≈0.53 on a κ=0.5 OU and φ≈0.96 on a trend; a deliberately **flipped gate** (φ≥φmax) collapses trend-regime flat-fraction from 97.5% → 34.2% — the predicted red.

**The gate works — and that is the finding.** Stage-1 winner `lookback=40, entry=1.0, cp_window=120, φmax=0.9`. Direct 252-ann reconciliation on the full 2864-bar cache (fee 10 bps + slippage 5 bps/unit turnover):

| Strategy | Sharpe | CAGR | MaxDD | in-market | turnover |
| --- | --- | --- | --- | --- | --- |
| BTCETH-RATIO B&H (long-BTC/short-ETH) | **+0.288** | **+3.67%** | −81.3% | 100% | — |
| **cp_pairs winner (φmax 0.9)** | **−0.277** | **−3.57%** | **−36.1%** | **4.1%** | 76 |
| cp_pairs ungated control (φmax 1.0) | −0.736 | −22.7% | −95.5% | 51.4% | 423 |
| prior `pairs_meanrev`(40,1.0) | −0.708 | −22.9% | −95.6% | 54.1% | 423 |

The change-point gate is a **large, real improvement over the unmonitored fade** — exactly Dou-Yao's claim: full-sample Sharpe −0.736 → −0.277, CAGR bleed −22.7% → −3.6%, MaxDD −95.5% → −36.1%, by correctly diagnosing the spread as **non-reverting ~96% of the time** and pausing (in-market 51% → 4%, turnover 423 → 76). OOS it even flips positive (test Sharpe **+0.744**, but CAGR only +0.96%, MaxDD −0.32% — it barely traded; deflated 1.0 is the vacuous single-config value).

**Why it still REJECTs.** The gate removes the catastrophe but does not create a return: full-sample Sharpe stays **−0.277 / CAGR −3.57%**, **fails deflated-SR (0.002)**, and **does not beat buy-and-hold** (ratio B&H +0.288 / +3.67%). The monitor correctly finds that the daily BTC/ETH spread is *almost never* in a strong-reversion regime, so the few windows it does trade carry no net edge after costs — the improvement is entirely **drawdown/exposure reduction, not alpha**, the same crash-insurance signature every daily-crypto test lands on.

**Confirms, does not falsify** Dou-Yao: their edge lives on genuinely cointegrated equity pairs with a real reverting spread, at a frequency where reverting windows carry return. The BTC/ETH ratio has no stable cointegration (the gate *proves* it — strong-regime only ~4% of days), so a correctly-gated pairs trade has almost nothing to harvest. This is the pairs-axis analogue of `gp_aim` (2026-10-21): the second test to **confirm an anchor paper's mechanism in-sample** (the monitor does what it says) while still failing the repo's return bar.

**23rd straight daily-crypto non-advance.** The cross-sectional/pairs axis is now exhausted from both angles — unconditional z-fade (09-23) and change-point-gated (today). The blocker is unchanged and ~12× overdue: an **hourly / multi-coin loader**. Dou-Yao's monitor is the right implementation layer to carry onto an intraday feed with a wider, genuinely cointegrated crypto cross-section (where reverting windows would carry return). **Do not advance `cp_pairs` as a return strategy** on daily BTC/ETH.

## Interpretation
- **Deflated-SR prob** is the probability the true Sharpe > 0 after penalising for the number of configurations tested. Treat < 0.95 as "not convincingly better than luck."
- A result is only worth advancing if it **survives the out-of-sample split** with positive Sharpe *and* passes the deflated-SR gate.