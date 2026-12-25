# Quant Scout Digest — 2026-12-25

_5-day window since the 2026-12-20 run (ceiling 2612.29xxx). Swept all five q-fin
listings (TR / PM / ST / CP / RM) for December-2026 IDs ≥ 2612.30000 — the
Christmas-week batch, submissions ~18–24 Dec. ~30 unique qualifying papers; the
listings top out at 2612.39489 (q-fin.TR). Provenance tagged **read** throughout —
titles, authors and subjects confirmed on each `/abs/` page, abstracts read (not
verbatim; non-preapproved source, so paraphrased). **Recurring arXiv quirk (same as
12-20):** several 2612-prefixed IDs show v1 submission dates in Oct/Nov 2026 — I
report the ID as the canonical handle and do not try to reconcile the date._

## TL;DR
- **A quiet, derivatives/microstructure/risk-theory-heavy holiday batch — and the
  LLM honest-evaluation thread that dominated Sep–Dec is absent above 2612.29xxx
  this window.** No new leakage/deflation/agentic-audit paper surfaced; watch for it
  to resume in January.
- **Backtest: `cp_pairs` on BTCETH-RATIO → REJECT, but it CONFIRMS the anchor's
  mechanism** (only the 2nd test here to do so, after `gp_aim`). Dou-Yao's
  change-point gate lifts the BTC/ETH z-fade from full Sharpe **−0.736 → −0.277**
  and MaxDD **−95.5% → −36.1%** by correctly diagnosing the spread as non-reverting
  ~96% of the time and pausing (in-market 51% → 4%) — yet it never clears zero or
  beats B&H (+0.288 / +3.67%). **Drawdown/exposure reduction, not alpha; 23rd
  straight daily-crypto non-advance.** The pairs axis is now exhausted from both
  angles (unconditional 09-23, change-point-gated today).
- **Strongest cluster is derivatives tooling:** one-pass **neural de-Americanisation**
  (American→pseudo-European IV, >99% repriced inside the spread, >10× faster,
  Jacquier/Gonon); **additive-mixture SPX/VIX joint calibration** (NIG/CGMY, −60% VIX
  error, 10× faster than quintic-OU); **FNUG** anchored option hedging (−16.9% CVaR95
  on real SPX 2018-25, survives block bootstrap, ICAIF'26, code).
- **Microstructure:** tracked player **Çetin**'s Kyle-Back mean-field with a *large
  population of insiders* (linear-Volterra pricing, ε_N-Nash); **Firoozye/Treleaven**
  queue-position estimation from L2 with formally-verified L3 supervision (median
  error 6.6% → 3.0%, O(1)/event).
- **Cross-sectional (both blocked on a multi-name feed):** **APS** multi-resolution
  *price-path* signals beyond momentum double the linear model's rank-corr on US
  large-caps (predictive, no costs); tracked **Gawronsky/Huang** "Firms Are
  Portfolios" LM-embedding diversification measure.

## Findings by focus area

### ML / AI for alpha

- **Pairs Trading: A Change Point Perspective** — Dou, Gavioli-Akilagun, Tiwari & Qiwei Yao (q-fin.TR / stat.ME) — [2612.35567](https://arxiv.org/abs/2612.35567)
  - **What it is:** Pairs profit requires the spread between cointegrated assets to mean-revert; crises/regime shifts break cointegration for long stretches (and it can return). The authors cast *when to pause* and *when to resume* a pairs trade as **online change-point detection** of the switch between strong and weak mean-reversion in the spread, derive bounds on expected detection delay (minimax-optimal up to log terms), and report a marked Sharpe gain over the unmonitored strategy.
  - **Why it matters for trading:** The exact fix for why this repo's unconditional `pairs_meanrev` was rejected — it directly monitors and pauses when the spread stops reverting. The backtest anchor this run.
  - **Scores:** Novelty 4/5 · Credibility 4/5 (Qiwei Yao, LSE) · Relevance 5/5 · Actionability 5/5
  - **Next step:** **backtest (done — see `backtests/reports/2026-12-25-cp_pairs-BTCETH-RATIO.md`).**

- **APS: Multi-Resolution Neural and Linear Price-Path Signals Beyond Momentum in Large U.S. Stocks** — Sumani, Jain, Agrawal, Ramtani (q-fin.ST / cs.LG) — [2612.31420](https://arxiv.org/abs/2612.31420)
  - **What it is:** A cross-sectional stock-ranking signal from past prices/volume only. APS-Linear = regularized linear model on 69 monthly price-path features; APS-MRCR = conv-recurrent net reading 60 daily bars + market co-movement with an uncertainty-aware gate. On 501 US large-caps (Jan 2017–Jun 2026) APS-MRCR ~doubles the linear model's next-month rank-corr (0.032 vs 0.014) and is significant in Fama-MacBeth controlling momentum/short-term-reversal/size (t 2.0–3.6) where linear is not; strongest in smaller firms.
  - **Why it matters for trading:** A genuinely price-only cross-sectional signal claimed to be *orthogonal to* momentum/reversal — the kind of multi-resolution object the repo's single-series `multiscale_move` could not test.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 4/5 · Actionability 3/5 (predictive not causal; **no transaction costs or capacity** in the abstract)
  - **Next step:** backtest — but needs the multi-name cross-sectional feed (same blocker).

- **Online portfolio selection with regret O(d log T) in memory and time per round independent of T** — Jouanne, Santoni, Scullin (q-fin.ST) — [2612.38058](https://arxiv.org/abs/2612.38058)
  - **What it is:** Matches Cover's universal-portfolio O(d log T) regret but with memory and per-round cost **polynomial in d and independent of T** (merges low-leverage rounds into a matrix, soft restarts); main theorem machine-checked in Lean 4.
  - **Why it matters for trading:** The theory ceiling for the `online_window` aggregator lineage — a tractable universal portfolio. Caveat: the authors stress very large constants and no empirical returns.
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 2/5 · Actionability 2/5
  - **Next step:** read.

- **RNAD: A Regime-Normalized, Tail-Robust and Direction-Aware Loss for Deep Time-Series Forecasting** — Saidd (cs.LG / q-fin.ST) — [2612.31595](https://arxiv.org/abs/2612.31595)
  - **What it is:** A model-agnostic training loss = online vol-normalization + tail-gated quadratic/Charbonnier blend + near-zero-gated directional supervision; lowest RMSE across 9 assets × 4 backbones (PatchTST/iTransformer/N-HiTS/TimeXer), +2.39/+1.41 pp directional accuracy on US500/USDJPY; ablations credit most gain to the directional term. Forecasting-error/direction only — no trading result.
  - **Why it matters for trading:** A reusable loss if the repo ever builds a forecasting layer; the honest "directional supervision does the work" ablation is useful.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 3/5
  - **Next step:** read / shelve.

- **Beyond DeepLOB: Novel Deep Learning Architectures for Mid-Price Prediction of Limit Order Book** — Muralidharan (cs.LG / q-fin.CP / q-fin.TR) — [2612.31148](https://arxiv.org/abs/2612.31148)
  - **What it is:** Three DeepLOB mods — PVSLOB (stream-specific normalization), VGLOB (FiLM conditioning on spread + imbalance), SAL (sparse attention). On FI-2010, PVSLOB Macro-F1 92.41 vs 89.18 baseline at the 100-event horizon; VGLOB best at 10-event. **Classification accuracy only; no backtest.**
  - **Scores:** Novelty 2/5 · Credibility 3/5 · Relevance 2/5 · Actionability 2/5
  - **Next step:** shelve.

### Microstructure & execution

- **Online Queue-Position Estimation from Level-2 Order Books Using Level-3 Supervision** — Firoozye & Treleaven (q-fin.TR / cs.LG / q-fin.ST) — [2612.36065](https://arxiv.org/abs/2612.36065)
  - **What it is:** Queue-position tracking from aggregated L2 depth as online estimation trained by DAgger imitation on **L3 ground truth** (reconstructed with a formally-verified Rocq/OCaml matching engine, the Verified Market Simulator, Litchev et al. 2026); O(1)/event, sub-µs. One L2-observable signal — matching a cancel's size against recent same-level additions — drives most of the gain; a `d/(Q−s)` loss weighting cuts median position error from 6.57% (best fixed rule) to **2.98%** across 71 US equities + CME E-mini; Brier 0.0550 on interior cancellations. Honest caveats: L10 truncation fakes non-FIFO, 1–100 ms snapshot coalescing degrades size-matching.
  - **Why it matters for trading:** Queue position is the core latent state for passive fills; a cheap L2-only estimator with verified labels is real execution infrastructure.
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 4/5 · Actionability 3/5 (needs an L2/L3 feed)
  - **Next step:** read / replicate when an intraday LOB testbed exists.

- **A Kyle-Back mean-field model with a large population of insiders** — Armilio, Campi & Umut Çetin (q-fin.MF / math.OC / math.PR / q-fin.TR) — [2612.30973](https://arxiv.org/abs/2612.30973)
  - **What it is:** Continuous-time Kyle-Back with N insiders on correlated Gaussian signals + quadratic costs; Kalman-Bucy filtering reduces the mean-field equilibrium to a 2D ODE; equilibrium strategy linear in signal/price, pricing rule a **linear Volterra functional of aggregate order flow**; for large N an ε_N-Nash / δ_N-rational equilibrium with ε_N+δ_N→0 (rate improves under perfectly-correlated signals). Theory, no data.
  - **Why it matters for trading:** Tracked player (Çetin). Extends the single-insider Kyle lineage to a *crowd* of informed traders — the right model for a venue with many signal-sharing desks; the linear-Volterra pricing rule echoes the Leclère-Rosenbaum impact structure.
  - **Scores:** Novelty 3/5 · Credibility 4/5 · Relevance 3/5 · Actionability 1/5
  - **Next step:** read.

- **Engineered Price Integration and Locally Formed Trading: Evidence from Onchain Perpetuals** — Wen-Ting Wang (q-fin.TR / q-fin.PR) — [2612.34649](https://arxiv.org/abs/2612.34649)
  - **What it is:** What do onchain FX/gold perpetuals trade at when the reference market is closed? 7.36M trades, one shared-reference venue. Open-session trade-weighted median absolute premiums 2.2 bps (EUR), 4.3 (JPY), 5.4 (gold); during closures execution sits ~2–6× further from the last external quote; over 13–17 weekends/contract (author labels exploratory) local weekend moves usually share the sign of the external reopening gap; lagged reference events add little beyond the venue's own trade history.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read (closure-premium / price-discovery on 24/7 venues).

- **Loss-Versus-Rebalancing for Proprietary AMMs: A Local-Time Comparison with CFMMs** — Di Paolo, Muñoz González & Pinasco (q-fin.TR / cs.CE / math.PR) — [2612.39489](https://arxiv.org/abs/2612.39489)
  - **What it is:** LVR of a curve = half the price's local time integrated against the depth measure; for a PropAMM re-centred each update, LVR becomes a per-window charge = the **Bachelier strangle** `2σ√L·ψ(h/(σ√L))` (info lag L, half-spread h), falling with shorter lag; a CFMM's σ²/8 LVR is block-length-invariant; a builder-ordering timing condition can give zero gross LVR under equal latency. Theory.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 2/5 · Actionability 1/5
  - **Next step:** read (AMM LP economics; Bundi/Ghasemlu lineage).

- **Opening Wide, Moving Fast: Polymarket Spread Dynamics** — Jornell, Perez, Saguillo (q-fin.GN / cs.CE / q-fin.TR) — [2612.35574] — _brief:_ prediction-market bid-ask spread dynamics; continues the Polymarket/prediction-market microstructure thread (Portnaya, Moallemi). Next: read if the prediction-market thread deepens.

### Risk & portfolio

- **Firms Are Portfolios: Measuring Corporate Diversification with Language-Model Representations** — Gawronsky & Huang (q-fin.RM) — [2612.33512](https://arxiv.org/abs/2612.33512)
  - **What it is:** Model a firm's latent activities as the spherical distribution of LM embeddings of its news, derive a geometric diversification measure. On 100 US equities (2016–26) wider pre-2023 news breadth predicts lower idiosyncratic variance (significance varies by encoder family); doubling news-implied market distance lowers systematic-variance share 12.9 pts uncontrolled → 3.46 pts (CI spans zero) with controls → 6.08 pts adding prior beta; frozen 2016–22 slopes rank OOS (demeaned R² 25.9%) but miss the post-2022 factor-share shift.
  - **Why it matters for trading:** Tracked player (Gawronsky/Huang); extends their news-embedding-field lineage to a single-name diversification/idio-risk measure — honest about the post-2022 drift.
  - **Scores:** Novelty 4/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read.

- **Distance to Drift for Financial Boundary Monitoring** — Karasan & Weber (q-fin.RM / stat.ML) — [2612.39067](https://arxiv.org/abs/2612.39067)
  - **What it is:** A "Distance to Drift" linking volatility-scaled distance from a review boundary to crossing probability / time-to-cross / monitoring priority; Brownian first-passage + boundaries calibrated on rolling quantiles of past largest departures. On 150 series, adaptive boundaries crossed 0.85–1.19× the target rate (vs up to 3× for normal-based); analytical crossing probabilities beat a constant forecast in all 16 sample-horizon settings. Code on GitHub.
  - **Why it matters for trading:** A principled, self-calibrating regime/boundary monitor — adjacent to the crash-insurance exposure gates this repo keeps landing on; the rolling-quantile boundary echoes `vol_regime`'s self-adapting gate.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 3/5
  - **Next step:** read / candidate overlay (not a 4th vol-quantile gate — a calibrated first-passage monitor).

- **Beyond regulatory VaR: The impact of internal ES on portfolio selection** — Alexander, Laudagé & Sass (q-fin.MF / q-fin.PM / q-fin.RM) — [2612.30892](https://arxiv.org/abs/2612.30892)
  - **What it is:** Portfolio selection under a VaR+ES adjusted measure (insurers face regulatory VaR but manage to internal ES); the Pareto-optimal set from scalarization can **jump discontinuously** as risk aversion varies → favors the mean-risk formulation when risk aversion is uncertain; Solvency-II case cuts the probability of certain losses at higher capital cost.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 2/5 · Actionability 2/5
  - **Next step:** read.

- **Choquet quantiles: minimal axioms, worst-case representations and risk sharing** — Assa (q-fin.RM) — [2612.33680](https://arxiv.org/abs/2612.33680)
  - **What it is:** Extends Liu-Mao-Wang: a functional is a Choquet quantile iff it commutes with translations and clamps (no monotonicity/continuity assumed); characterizes which VaR levels make a Choquet quantile a worst-case VaR via LPs; inf-convolutions of worst-case VaRs need not be worst-case VaRs at the summed level.
  - **Scores:** Novelty 3/5 · Credibility 4/5 · Relevance 2/5 · Actionability 1/5
  - **Next step:** read (Ruodu-Wang-adjacent risk-measure theory).

- **Periodic Performance Evaluation, Rebalancing Costs, and Fund Risk Taking** — Bao, Shi & Yang (q-fin.PM) — [2612.39081](https://arxiv.org/abs/2612.39081)
  - **What it is:** Infinite-horizon manager judged on periodic benchmark rewards with superlinear rebalancing costs, performance-induced liquidation and voluntary exit; constrained-viscosity existence/uniqueness; numerically, rebalancing costs curb risk-shifting on underperformance while weight-inheritance pulls exposure toward the next period's starting weight when ahead. Theory/numerics.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 2/5 · Actionability 1/5
  - **Next step:** read.

- **Inference beyond Model Classes: Actuarial Workflows under the EU AI Act** — Hatzesberger, Poretschkin & Schmiedt (q-fin.RM / stat.AP) — [2612.30956] — _brief:_ asks whether GLM/GAM actuarial workflows count as "AI systems" under the EU AI Act; same model class can arise at different inference levels, invisible from the final estimator or predictive performance; governance reference (code on GitHub). Relevant to Tin's model-risk/compliance lens, not to signal research.

### Asset class / market & derivatives

- **Neural De-Americanisation for Implied Volatility** — Wiedemann, Jacquier & Gonon (q-fin.CP) — [2612.37692](https://arxiv.org/abs/2612.37692)
  - **What it is:** A transformer maps an American option chain directly to pseudo-European implied vols + carry in one forward pass (trained on a synthetic prior: generative vol-surface model + samplers for rates/carry/dividends/quotes), replacing repeated numerical American pricing. On OOS 2025 chains for 19 US equities, **>99% of contracts reprice inside the quoted spread** (near-the-money >3m puts 98% vs 88% classical), CPU inference >10× faster.
  - **Why it matters for trading:** De-Americanisation is a standard pre-step to extract clean IV from US single-stock options; a fast, accurate neural version is strong practical tooling (Horvath/Buehler-adjacent deep-vol lineage).
  - **Scores:** Novelty 4/5 · Credibility 4/5 (Jacquier, Gonon — Imperial) · Relevance 3/5 · Actionability 2/5
  - **Next step:** read.

- **Additive Mixtures for Fast S&P 500/VIX Joint Calibration** — Azzone, Moulierac & Sbaiz (q-fin.MF / q-fin.CP) — [2612.37581](https://arxiv.org/abs/2612.37581)
  - **What it is:** Log-price as an additive process with time-inhomogeneous NIG/CGMY Lévy-mixture increments, SPX+VIX priced in closed form; fits both smiles better than Heston/Bates/quintic-OU, cuts overall calibration error 25–50% and VIX error ~60%, **>10× faster**, calibrated law stable across consecutive days (works even acting on a single parameter).
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read (the SPX/VIX joint-calibration thread, cf. Che/Acharya 09-09, Bouchaud IV-field 12-20).

- **FNUG: Factor-Neutral Update Gating for Anchored Option Hedging** — Zhong, Ouyang & Wu (q-fin.RM / q-fin.CP / stat.ML; ICAIF'26) — [2612.30542](https://arxiv.org/abs/2612.30542)
  - **What it is:** Learns bounded, delta-vega-neutral adjustments around a least-squares delta-vega hedge, scaled by a trust gate, with a tail-loss + anchor-underperformance objective. On real SPX 2018–25 (observed marks/spreads/costs) it cuts CVaR95 **16.9%** vs LSDeltaVega in the primary ATM-call setting (survives a paired moving-block bootstrap), beats LSDeltaVega in all 27 liability-cost-seed settings and the IVGrid comparator in 22/27. Code on GitHub.
  - **Why it matters for trading:** Honest, real-data, bounded-around-a-classical-anchor hedging with a trust gate and a tail objective — the "don't let the net wander off the analytic hedge" design the repo's own crash-insurance findings keep pointing at.
  - **Scores:** Novelty 3/5 · Credibility 4/5 · Relevance 3/5 · Actionability 3/5
  - **Next step:** read / replicate (needs an options feed).

- **Yield, Exit Liquidity and Looping in Tokenised Real-World-Asset Funds: A Stock-Flow Simulation of Seventeen Funds on Solana Lending Venues** — Kampakis & Stankevičius (q-fin.CP) — [2612.31416](https://arxiv.org/abs/2612.31416)
  - **What it is:** Stock-flow sim of 17 tokenised RWA funds (T-bills, EM sov, consumer/auto loans, receivables, trade finance, GPU loans, reinsurance, private credit, crypto-carry) on Kamino/Loopscale, 9 conditions × 100 MC paths. Median scores: crypto-carry 84.2, nOPAL 80.5, auto 78.7, T-bill 70.0; gated private-credit ranks last (lock-in during runs); looping hurts slow-settling assets (ONyc 89.6→70.1); 12/13 higher-yield funds cover forced-exit+vol costs. Conclusion: tokenisation changes *how shares move*, not how fast the underlying settles. Simulated, not realized.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read (DeFi/RWA structure & exit-liquidity).

- **Do Large Return Movements Strengthen Global Equity Connectedness? Evidence from Developed Markets and India** — Chauhan et al. (q-fin.CP) — [2612.32135] — _brief:_ VAR connectedness on abs/squared/cubed/4th-power returns, 6 indices 2015–26; total spillover 34.45% (abs) → ~49–52% (higher powers); DAX/FTSE net transmitters, Nifty/Nikkei/Hang Seng absorbers. No robustness/split caveats. Next: shelve.

- **SHARP: Structured Hierarchical Agentic Reasoning for Corporate Bond Pricing** — Ma et al. (cs.AI / cs.MA / q-fin.CP / q-fin.PR) — [2612.37911] — _brief:_ agentic multi-step reasoning for corporate-bond pricing; the lone agentic-finance paper this window (not an honest-eval/audit one). Next: read if the agentic-pricing thread grows.

## New resources & tooling
- **Verified Market Simulator** (Litchev et al. 2026) — a formally-verified Rocq/OCaml exchange-matching engine, used by Firoozye/Treleaven to generate L3 ground truth — the kind of correct-by-construction infra a future intraday LOB testbed here would want. [via 2612.36065]
- **Distance to Drift** — GitHub code for the boundary-monitoring method (Karasan/Weber). [2612.39067]
- **FNUG** — GitHub code, real-SPX anchored option hedging (ICAIF'26). [2612.30542]
- **Actuarial-workflow / EU-AI-Act** — GitHub code for the inference-level comparison. [2612.30956]

## Watchlist updates
_New players/authors worth tracking (added to `watchlist.md`):_
- **Baojun Dou / Shakeel Gavioli-Akilagun / Sudhir Tiwari / Qiwei Yao (LSE)** — change-point pairs trading; online detection of the strong↔weak mean-reversion switch (this run's backtest anchor).
- **Nick Firoozye & Philip Treleaven (UCL)** — queue-position estimation from L2 via verified-L3 supervision; the Verified Market Simulator.
- **Pierpaolo Armilio & Luciano Campi** — Kyle-Back mean-field with a large insider population (with tracked Çetin).
- **Antoine Jacquier & Lukas Gonon (Imperial)** (+ Wiedemann) — neural de-Americanisation; generative-prior one-pass IV extraction.
- **Michele Azzone** (+ Moulierac, Sbaiz) — additive-mixture (NIG/CGMY) fast SPX/VIX joint calibration.
- **Abdullah Karasan & Gerhard-Wilhelm Weber** — Distance-to-Drift first-passage boundary monitoring.
- **Tenghan Zhong** — anchored option hedging (FNUG) + shared-input heavy-tail model-selection theory (2612.30107).
- **Sparsh Sumani et al.** — APS multi-resolution price-path cross-sectional signals.

## Open questions / threads to pull next run
- **The honest-evaluation / leakage-audit thread is silent above 2612.29xxx** — the first clearly-quiet window for it since ~August. Is it a Christmas lull or a genuine pause? Prioritise a January re-sweep for the next Zhang/Gençay/Giesecke/Benhamou-style artifact.
- **`cp_pairs` closes the daily pairs axis but re-sharpens the one open lead:** Dou-Yao's change-point monitor *works* (it correctly gates the non-reverting BTC/ETH spread) — so carry it onto the **hourly / multi-coin** feed with a genuinely cointegrated crypto cross-section, where the reverting windows it detects would actually carry return. Unblock now ~12× overdue.
- **An intraday LOB testbed is now concretely specifiable:** Firoozye/Treleaven's verified L3 simulator + the L2-only queue-position signal are exactly the infra to build one — the natural home for the LOB/execution thread (DeepLOB mods, MBOFormer, impact benchmarks) the daily cache can never reach.
- **APS (cross-sectional US-equity price-path signal) needs the same multi-name feed** the pairs/cross-sectional axis has waited on since August — a possible shared unblock.
- **Derivatives tooling is maturing fast** (neural de-Americanisation, additive-mixture SPX/VIX, FNUG) but all need an options feed; worth deciding whether the repo ever opens an options data lane or stays spot/futures only.
