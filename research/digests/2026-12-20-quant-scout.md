# Quant Scout Digest — 2026-12-20

_Window: the 5-week gap since the 2026-11-14 run (ceiling then ~2611.166xx; next-ceiling flag was 2611.17170). Swept the late-November tail (2611.17xxx→2611.41xxx) and the full December batch (2612.00xxx→2612.29xxx) across q-fin.TR / PM / ST / CP / RM `/2026-11` and `/2026-12` full listings. Provenance: every item below was read at the **abstract** level on its arXiv `/abs/` page (rung = **read**, not **ran**); headline numbers are the papers' own self-reported figures, not reproduced here. A recurring arXiv quirk this window: several December-prefixed IDs show a November submission date on the abs page (cross-list/announcement timing) — the arXiv ID is cited as canonical and the discrepancy is noted where it matters._

## TL;DR
- **The honest-evaluation thread goes from "how to judge a search" to "how to audit a literature and a codebase" — and it is the dominant signal of the window.** Henry Zhang's **pre-registered audit of 91 LLM-trading papers** (2611.18934) finds 51% deduct no trading costs, a median 12-month test window, and only **5 of 91** papers combine deducted costs + a leakage control + a reported trial count; Ye Yang's **QuantLib defect census** (2612.08991) finds ~29% of a decade of real bug-fixes were catchable by a specification-level property; and **three independent audit harnesses** (PEG-Bench 2612.23048, QuantCortex 2611.39297, "Evaluation Choices Account for the Reported Edge" 2612.17389) each show a reported edge flips sign or vanishes when you fix one evaluation choice (post-cost labels, accounting assumptions, the smoothed label).
- **"Undated but Datable" (Oda/Izumi, 2612.28838) is the cleanest leakage demonstration yet:** a date-masked LLM predicts 10-year JGB 20-day direction at 77.2% — but **81.2% when it places the article in the right year vs 50.4% when it places it in the wrong year**, so the "edge" is latent date identification. Replicated on US Treasuries and GPT-5.5. The forward-looking fix: report accuracy split by whether the model dated the input correctly.
- **Three more BTC/daily honest-negatives arrived from outside the repo and match its own 21-reject thread exactly:** ML on BTC next-day direction (2612.18797) gets OOS AUC **0.49–0.54**; frozen hourly-BTC forecasters (Wołyniak/Ślepaczuk 2612.03609) **all lose net capital at 10 bps** while B&H returned +918%; and five pre-period LLMs forecasting the Nasdaq-100 look-ahead-free (2612.04972) **extrapolate the last return, beat neither no-change nor buy-and-hold**.
- **Genuinely new microstructure mechanism:** Ramachandran (2611.24028) derives **rough volatility endogenously from algorithmic market making** — MM desks as asynchronous SGD → a Dean–Kawasaki SPDE for book volume, heterogeneous lookbacks → power-law order-flow memory → rough vol, validated on ~790M Binance orders. Cartea et al. (2612.18365) show a market maker may **rationally decline to use her own signal** because quoting on it leaks information to the informed trader.
- **Backtest: `candle_accel` on BTC-USD** — faithful daily translation of the single-asset, benchmark-free Candle-Acceleration signal (Sec 4.1) from Khoong's "Physics-Inspired Trading Signals from OHLCV" (2612.08094): a volume-weighted candle-body **acceleration ratio** `a_t = (V_{t-1}·body_{t-1}) / |V_{t-2}·body_{t-2}|`, long-or-flat on up-closes when `a_t ≥ K`. See the verdict in the backtest section — a genuinely new OHLCV object (2nd-order, volume-weighted) vs the repo's 1st-order trend tests, and the paper itself frames its whole signal family as a **drawdown trade-off, not outperformance** (zero-cost, intraday equities).

## Findings by focus area

### ML / AI for alpha

- **Expected Returns and Large Language Models** — Yifei Chen, Bryan Kelly, Dacheng Xiu, 11 Dec 2026 — [2612.17923](https://arxiv.org/abs/2612.17923)
  - **What it is:** Two kinds of LLM "economic embeddings" of US financial news — off-the-shelf flexible embeddings (OSE) and regularized interpretable embeddings (RIE) that score prespecified economic attributes via conditional answer probabilities. Both extract complementary short-horizon return signals; among RIE attributes, **cash-flow news and revisions-to-expectations are most tied to next-day returns**; news-continuation coexists with short-term reversal and lasts longer in small caps; predictability persists past reported model knowledge cutoffs.
  - **Why it matters for trading:** Kelly/Xiu is about as credible as empirical asset pricing gets; the OSE-vs-RIE split is a usable template for "interpretable vs black-box" text alpha. But it is a *news-text* signal — not price-buildable in this repo's daily OHLCV cache.
  - **Scores:** Novelty 4/5 · Credibility 5/5 · Relevance 4/5 · Actionability 2/5 (needs a news feed + LLM embedding pipeline)
  - **Next step:** read / shelve (no price-only translation; candidate for an LLM-news axis if a text feed is ever wired in)

- **Don't Model the Price, Model the Investors: Price Forecasting through Agent Role Learning with On-Policy Distillation (RoleCast)** — Kelvin J.L. Koa, Ziling Liu, …, Michael Wooldridge, Ke-Wei Huang, 27 Nov 2026 — [2611.37390](https://arxiv.org/abs/2611.37390) — _ICAIF 2026 Workshop Best Paper_
  - **What it is:** Represents the market as investor archetypes; trains an LLM agent per archetype to simulate portfolio actions from real 13F disclosures, aggregates into simulated demand, and maps demand → price via a closed-form equation. Two stages: a search over candidate role-personas, then on-policy distillation where the chosen agent grades every token of a student's reasoning trace. Claims to beat SOTA reasoning-LLMs that forecast price directly on US equities.
  - **Why it matters for trading:** Tracked player (Koa); the "model the agents, not the price" framing is a structurally different forecasting prior and the 13F → demand → price map is a reusable idea. Needs 13F data + LLM agents.
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read / shelve

- **Do Large Language Models Chase Trends? Evidence from Look-Ahead-Free Daily Forecasts of the Nasdaq-100** — Yujing Liu, 3 Dec 2026 — [2612.04972](https://arxiv.org/abs/2612.04972)
  - **What it is:** A genuinely prospective test — 5 LLMs *released before* the 2 Sep 2025 → 23 Nov 2026 test window forecast the Nasdaq-100 every day at 1/5/21-day horizons, across history lengths (5/20/60d) and framings (anonymized / named / named-with-time-gated-news), with a scramble test certifying no look-ahead. 32,527 forecasts. The one-day forecast **loads positively on the latest return in 41/45 cells** (realized coefficient −0.083, median weight half-life 1.8 trading days); **no config beats a no-change forecast on MSE, directional accuracy is at chance, and no long-short rule beats buy-and-hold** after sampling error; stated 80% intervals cover only 67/60/57%.
  - **Why it matters for trading:** The definitive "LLMs extrapolate, they don't forecast" honest-negative, done with exemplary pre-registration/look-ahead hygiene. A methods must-read, and a direct companion to the repo's own daily-direction rejects.
  - **Scores:** Novelty 3/5 · Credibility 4/5 · Relevance 4/5 · Actionability 3/5 (as a guardrail, not a strategy)
  - **Next step:** read (methods); the negative result needs no backtest

### Honest evaluation & backtest methodology

- **Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers** — Henry Zhang, 13 Nov 2026 — [2611.18934](https://arxiv.org/abs/2611.18934)
  - **What it is:** A pre-registered population of 91 LLM-trading/alpha-mining papers coded on a 10-field rubric, every code backed by a script-checked verbatim quote, 20% blind-recoded by a second coder. Of the 75 with a trading test, **51% deduct no trading costs**, median test window **12 months** (a quarter ≤ 6 months), **9% report a multiplicity-adjusted result**, and only **5 of 91** combine deducted costs + a leakage control + a reported trial count. Two of five pre-registered hypotheses pass; three fail (e.g. the expected Sharpe↔window-length and Sharpe↔cost links are not detectable). Ships a six-line reporting minimum + open data.
  - **Why it matters for trading:** The direct successor to Zhang's own "Hard to Fool" (2611.06607, last digest). It quantifies exactly why the repo's own costs-first/deflated-SR discipline is the right bar — and gives a citable literature-level denominator for skepticism.
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 5/5 · Actionability 4/5
  - **Next step:** read (adopt the six-line reporting minimum as a digest/backtest checklist)

- **Undated but Datable: Masked Bond-Market News and the Limits of LLM Backtests** — Yuki Oda, Kiyoshi Izumi, 17 Dec 2026 — [2612.28838](https://arxiv.org/abs/2612.28838)
  - **What it is:** Even with explicit dates removed, Claude Opus 5.5 predicts the 20-day direction of the 10-year JGB yield at **77.2% balanced accuracy** on 300 commentaries. But when the model is asked to *date* each masked article, accuracy is **81.2% on articles it places in the correct year vs 50.4% on articles it places in the wrong year** → the apparent skill is latent publication-date identification (memorized-era leakage), not forecasting. Same pattern for GPT-5.5 and on 221 held-out US-Treasury commentaries under a stronger mask.
  - **Why it matters for trading:** The cleanest, most mechanism-level demonstration that LLM "backtests" over historical text are contaminated by the model knowing *when* it is. The proposed fix — report accuracy split by whether the model dated the input correctly — is directly adoptable.
  - **Scores:** Novelty 5/5 · Credibility 4/5 · Relevance 5/5 · Actionability 4/5
  - **Next step:** read (strongest leakage result of the window)

- **PEG-Bench: Auditing Predictive Rankings Against Post-Cost Performance** — Ke Wang, Yangyang Liang — [2612.23048](https://arxiv.org/abs/2612.23048) _(abs page dated 13 Oct 2026; Dec ID)_
  - **What it is:** A benchmark that compares predictive-accuracy rankings with post-cost proxy performance while holding forecasts fixed, on 90 days of crypto LOB data (2 assets × 2 venues, chronological 60/15/15 split, 3 horizons). LightGBM wins every predictive comparison, but **at 3 bps the top post-cost method changes in 4 of 6 settings** and the two unchanged settings are negative; all three positive leading estimates have day-level 95% intervals **spanning zero**. Smoothing/thresholding cut turnover but leave LightGBM post-cost negative.
  - **Why it matters for trading:** Concrete evidence that "best predictor ≠ best post-cost strategy," at the exact LOB resolution this repo keeps flagging as its blocked frontier. Stated limit: proxy scores apply exposures to forward-return labels, not a realized portfolio return series.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 4/5 · Actionability 3/5
  - **Next step:** read

- **QuantCortex: Auditing Financial ML Backtests with Evaluation Contracts and Executable Checks** — Jimmy Chan, Kevin Lee, 29 Nov 2026 — [2611.39297](https://arxiv.org/abs/2611.39297) — _NeurIPS 2026 TAE workshop_
  - **What it is:** Separates portfolio construction from execution and valuation and shows that **backtest accounting assumptions** — e.g. when a new holding starts earning returns — can **reverse strategy rankings** even with prices and decisions held fixed. A fund-rotation study (gradient boosting vs simple rules across sector/country funds) traces an apparent shortfall against cash to allocation + trading costs; intervals from resampling consecutive dates.
  - **Why it matters for trading:** Makes the "evaluation contract" explicit and executable — the accounting layer the repo's own engine pins down (enter next bar, costs on turnover) and that most papers leave implicit.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 4/5 · Actionability 3/5
  - **Next step:** read

- **Evaluation Choices Account for the Reported Edge of an LLM Trading Pipeline** — Minhan Cho, Jiwoong Kim, Bongho Tae, Gwanghyeon Kim — [2612.17389](https://arxiv.org/abs/2612.17389) _(abs page dated 15 Sep 2026; Dec ID)_
  - **What it is:** Reimplements Trading-R1 on US large caps 2015–2026 and varies one evaluation choice at a time (label / aggregation / universe) with the predictor fixed. **The smoothed label alone contributes +0.202 IC** (paired 95% CI [+0.165,+0.238]); the remaining pooled interval [−0.007,+0.134] includes zero; a point-in-time cross-section costs 0.99 Sharpe. Under all three corrections + an execution treatment, **no re-scorable signal is significant two-sided** (strongest, post-earnings drift, one-sided bootstrap p=0.029).
  - **Why it matters for trading:** Localizes a "reported edge" to a specific leaky label — the most surgical of this window's three audit papers.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 4/5 · Actionability 3/5
  - **Next step:** read

- **What Would a Specification Have Caught? An Empirical Census of Degenerate-State Defects in a Quant Library** — Ye Yang, 5 Dec 2026 (v2 11 Dec) — [2612.08991](https://arxiv.org/abs/2612.08991)
  - **What it is:** Classifies 274 behavior-affecting bug-fixes in QuantLib (2016–2026); in the least-biased seed batch **29.4% (37/126, 95% CI 22–38%)** were flaggable by a specification-level property (domain totality, consistency limits, model-free bounds, monotonicity); a live audit of the current tree found 30 findings, **17 already with a merged upstream fix** by 2026-12-05.
  - **Why it matters for trading:** The code-defect counterpart to Vidovich/Zerjal's live-vs-backtest defect taxonomy (2610.21846) — the specific property classes map onto assertable checks (the repo's own "force-it-red" discipline).
  - **Scores:** Novelty 4/5 · Credibility 3/5 · Relevance 3/5 · Actionability 3/5
  - **Next step:** read

- **Unanimously Bullish: Correlated Bias Among Independent LLM Trading Signals, and Why Per-Call and Portfolio Scoring Disagree** — Qiyu Zhang, 28 Nov 2026 — [2611.38503](https://arxiv.org/abs/2611.38503)
  - **What it is:** A live ledger of daily Claude/Gemini/DeepSeek calls on large US stocks: when all three name the same stock, **97.0% of calls (calm) / 95.6% (post-fall) are unanimous Buys**; errors correlate **ρ=0.96 (≈1.03 effective voters)**; the majority is right 59.9% vs 64.9% for truly independent voters. A role-split policy shows portfolio alpha +51%/yr (t=2.00) but **in-sample, not deflated, with most edge from two stocks**.
  - **Why it matters for trading:** Quantifies the hidden correlation that makes "ensemble of independent LLMs" an illusion — a crowding warning for anyone stacking model calls. Honest that the headline alpha is in-sample.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** shelve (cautionary; the one tradable overlay is in-sample and 2-stock-driven)

- **Per-Prediction Uncertainty Is Not a Regime Detector: A Detectability Bound and Two-Level Deployment** — Ursina Sanderink — [2611.27992](https://arxiv.org/abs/2611.27992)
  - **What it is:** Proves a detectability bound — score-only aggregates of per-prediction error cannot beat chance under strict concept shift; empirically, equity cross-sectional aggregates sit at **~0.55 bad-day AUROC** (vs 0.955 for a covariate-shift CIFAR-10-C control), while the constructive alternative (Y-conditioning: a partial-horizon RankIC CUSUM at **0.796**) works. Author frames the validated object as "reliability architecture, not transportable alpha."
  - **Why it matters for trading:** A formal "why your uncertainty-based regime filter doesn't work" result — complements the repo's own vol-gate rejects.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** shelve/read

### Microstructure & execution

- **Algorithmic Market Making Can Lead to Rough Volatility Through the Order Book** — Sai Niranjan Ramachandran, 18 Nov 2026 — [2611.24028](https://arxiv.org/abs/2611.24028)
  - **What it is:** Models each MM desk as moving its order distances toward targets via a first-order gradient rule, acting asynchronously as information arrives → the aggregate behaves like SGD with information-driven noise; in the continuum limit, book volume follows a **Dean–Kawasaki conservative SPDE**, and the desks' heterogeneous lookback horizons create **power-law memory in order flow → rough volatility**. Checked on simulated agents and ~790M Binance orders over 6 months.
  - **Why it matters for trading:** A genuinely new *endogenous* microfoundation for rough vol (a mechanism, not a fit) and it is explicitly scoped to MM-dominated venues like Binance perps — the regime the repo's intraday-crypto frontier lives in.
  - **Scores:** Novelty 5/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5 (daily single-series cannot test an order-book mechanism)
  - **Next step:** read / shelve (an intraday-LOB-feed item)

- **Market Making and Informed Trading: Leakage of Information and Adverse Selection** — Álvaro Cartea, Adrien Mathieu, Leandro Sánchez-Betancourt, 11 Dec 2026 — [2612.18365](https://arxiv.org/abs/2612.18365)
  - **What it is:** Equilibrium between one informed trader (knows the fundamental drift) and a monopolist market maker who cannot separate informed from price-sensitive uninformed flow. The MM reduces adverse selection by inventory-skewing quotes even without the signal; **using her signal leaks information to the informed trader**, which can sharpen his estimate and raise her adverse-selection cost — sometimes enough that she prefers **not** to use the signal.
  - **Why it matters for trading:** A sharp, counter-intuitive result on signal use under adverse selection, from a top microstructure group. Theory; no data.
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 3/5 · Actionability 1/5
  - **Next step:** read

- **Field theory and intrinsic metric of the implied volatility surface** — Victor Le Coz, Pavel Ioselevich, Jean-Philippe Bouchaud, 15 Dec 2026 — [2612.25552](https://arxiv.org/abs/2612.25552)
  - **What it is:** Models daily IV-surface moves as a Gaussian field with a stiffness penalizing deformations in maturity/strike; a 5-parameter local operator reproduces all **11,628 pairwise correlations** of a 153-node surface on 14 underlyings (2012–2026) to **~1.3% typical error** (near sampling noise), plus three stylized facts (membrane-like modes, power-law eigenvalue decay, power-law ridge curvature); parameters near-universal and stable (nat-gas excepted).
  - **Why it matters for trading:** Tracked player (Bouchaud); a parsimonious, near-universal IV-surface dynamics model — a reference for vol-surface RV/hedging work.
  - **Scores:** Novelty 4/5 · Credibility 5/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read

### Risk & portfolio

- **Nonlinear Shrinkage for Higher Moments Estimation in Large Portfolios** — Paul Ruelloux, Christian Bongiorno, Damien Challet, 20 Nov 2026 — [2611.27274](https://arxiv.org/abs/2611.27274)
  - **What it is:** Tensor-decomposition filters that extend cross-validated covariance cleaning and the Average Oracle to even-order co-moment tensors (cokurtosis); on Russell-1000 constituents, they beat sample estimators OOS on correlation and cokurtosis (relative Frobenius error) and on portfolio volatility/kurtosis when the objective penalizes both variance and 4th moment.
  - **Why it matters for trading:** Pushes the tracked Bongiorno/Challet covariance-cleaning lineage into higher moments — a concrete tail-aware estimation upgrade for cross-sectional books.
  - **Scores:** Novelty 4/5 · Credibility 4/5 · Relevance 3/5 · Actionability 2/5 (cross-sectional; needs a multi-asset feed)
  - **Next step:** read / shelve (cross-sectional frontier)

- **Graph-Informed Deep Factor Model for Statistical Arbitrage (GIDF)** — Evelyn Zhu, Mucheng Zhu, Brendan Martin, Mihai Cucuringu, 25 Nov 2026 (v2 28 Nov) — [2611.34209](https://arxiv.org/abs/2611.34209)
  - **What it is:** A nonlinear single-factor model whose per-stock loadings depend on a latent network (reconstructed by "FADE" after removing dominant correlation eigenmodes), combined with a signed-edge graph-attention mechanism over firm characteristics + macro to separate idiosyncratic mean-reversion from co-movement. On daily US equities 2015–2024, reports **OOS Sharpe 1.78** under the canonical Avellaneda–Lee rule, beating classical factor + SOTA deep models.
  - **Why it matters for trading:** Tracked player (Cucuringu); a concrete stat-arb pipeline. Caveat: the abstract reports Sharpe **with no mention of transaction costs** — the exact gap every audit paper in this digest flags.
  - **Scores:** Novelty 3/5 · Credibility 4/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read (verify cost treatment before taking the 1.78 seriously)

- **Decoupled Schur Allocation: A Two-Channel Bridge between Risk Parity and Minimum Variance** — Petar Knežević, Petra Posedel Šimović — [2612.25190](https://arxiv.org/abs/2612.25190) _(abs page dated 14 Oct 2026; Dec ID)_
  - **What it is:** A recursive allocator linking HRP to unconstrained min-variance via two parameters (risk-metric deformation + target residualization); proves exact endpoint recovery, spectral bounds, analyticity. Across 7 universes, the best **retrospectively selected** diagonal cuts volatility 7.4–40.0% vs tree-matched HRP, but an interior parameter beat min-variance in only **1 of 7 universes and does not survive multiple-comparison correction**; leverage constraints erode the gains.
  - **Why it matters for trading:** Extends Cotton's Schur-complement bridge into a tunable RP↔min-var knob, and is commendably honest that the headline improvement is retrospective and fragile.
  - **Scores:** Novelty 3/5 · Credibility 3/5 · Relevance 3/5 · Actionability 2/5
  - **Next step:** read / shelve

### Asset class / crypto

- **What Can Machine Learning Learn About Bitcoin's Next-Day Direction?** — Suwanphibun, Prakash, Soo, 11 Dec 2026 — [2612.18797](https://arxiv.org/abs/2612.18797)
  - **What it is:** An ML study of BTC next-24h direction that returns a clean honest-negative: **OOS AUC 0.49–0.54**, with the best development-set model dropping to **0.503** out-of-sample — i.e. no daily BTC directional predictability. No trading rule proposed.
  - **Why it matters for trading:** External, independent confirmation of this repo's central finding (21 straight daily-crypto non-advances). A citable "the daily BTC well is dry" result rather than another in-house reject.
  - **Scores:** Novelty 2/5 · Credibility 3/5 · Relevance 4/5 · Actionability 2/5
  - **Next step:** shelve (the negative needs no backtest; cite it as external corroboration)

- **From Forecast Error to Trading Outcomes: A Chronological Decision-Layer Evaluation of Frozen Models in Hourly Bitcoin** — Wołyniak, Ślepaczuk, 2 Dec 2026 — [2612.03609](https://arxiv.org/abs/2612.03609)
  - **What it is:** Runs frozen forecasters through an explicit trading decision-layer on hourly BTC; **every annual-selected procedure loses net capital at 10 bps** while buy-and-hold returns +918.57%. The gap between good forecast error and positive trading outcome is the whole point.
  - **Why it matters for trading:** The Bysik/Słepaczuk execution-realistic lineage, at hourly resolution; another "forecast skill ≠ net PnL after costs" data point, and a model for the decision-layer the repo would need for an hourly feed.
  - **Scores:** Novelty 2/5 · Credibility 3/5 · Relevance 4/5 · Actionability 2/5
  - **Next step:** read (decision-layer design for a future hourly loader)

- **Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test** — Zhang, 1 Dec 2026 — [2612.02319](https://arxiv.org/abs/2612.02319)
  - **What it is:** A pre-specified null on whether spot-crypto-ETF options flow predicts weekend crypto returns; the null mostly holds, the one post-hoc standout cell **does not clear a Bonferroni bar**, and a forward rule is pre-registered on OSF.
  - **Why it matters for trading:** Model pre-registration discipline on a crypto signal; needs ETF options-flow data (not in the cache).
  - **Scores:** Novelty 2/5 · Credibility 3/5 · Relevance 3/5 · Actionability 1/5
  - **Next step:** shelve

- **The Consensus Trap: LLM-Driven Algorithmic Trading, Crowding, and Fragility in Digital Asset Markets** — Yang, 3 Dec 2026 (v2 6 Dec) — [2612.05866](https://arxiv.org/abs/2612.05866)
  - **What it is:** Argues LLM-driven trading agents converge on similar signals → crowding and fragility in crypto; an event-study around an LLM-launch date with a crowding-based risk overlay claimed in a backtest (signal not defined in the abstract).
  - **Why it matters for trading:** Thematic companion to "Unanimously Bullish" (2611.38503) on the systemic-crowding risk of homogeneous model signals.
  - **Scores:** Novelty 2/5 · Credibility 2/5 · Relevance 2/5 · Actionability 1/5
  - **Next step:** shelve

### Backtest anchor

- **Novel Physics-Inspired Trading Signals from OHLCV Data: Acceleration, Relative Rebound, Critical Slowing, Consensus, and Volume Propulsion** — W.K. Khoong — [2612.08094](https://arxiv.org/abs/2612.08094) _(abs page submission dated 20 Nov 2026; Dec ID)_
  - **What it is:** A family of **OHLCV-only, long-or-flat** signals tested on 8 US equity tickers at 4 intraday intervals (15m–4h) against SPY: Candle Acceleration (volume×body acceleration ratio), Acceleration-Gap COR (vs SPY), Critical Slowing (rising lag-1 autocorr + variance ratio + drift), Spin Consensus (multi-horizon sign agreement), Volume Propulsion (volume-weighted body minus beta×market), plus Oscillator Well. The paper's own verdict is a **drawdown trade-off, not outperformance**: the physics family cuts median max-drawdown 7–15.5 pts vs RSI comparators but has **lower median return and Sharpe** at 15m/30m/1h — and this is at **zero fees/slippage**, with cadence and parameters tuned on the same scored paths.
  - **Why it matters for trading:** Candle Acceleration (Sec 4.1) is a genuinely new object for this repo — a *2nd-order, volume-weighted* candle-body ratio, distinct from every 1st-order trend/momentum strategy already rejected, and the only signal in the family that is **single-asset and benchmark-free**, so it maps cleanly onto the daily BTC-USD cache. The others need a market benchmark (SPY beta terms) and belong to the blocked cross-sectional/intraday frontier.
  - **Scores:** Novelty 4/5 · Credibility 2/5 · Relevance 4/5 · Actionability 4/5 (one signal is directly buildable on cached data)
  - **Next step:** **replicate/backtest** → `candle_accel` on BTC-USD (see below)

## New resources & tooling
- **QuantCortex** (2611.39297) — evaluation-contract + executable-check harness for ML backtests (accounting-layer audit).
- **PEG-Bench** (2612.23048) — predictive-ranking-vs-post-cost benchmark on crypto LOB data.
- **QuantLib specification census artifact** (2612.08991 / Zenodo DOI 10.5281/zenodo.24670850) — taxonomy + checklist of specification-catchable quant-library defects.
- **Open data / code:** Zhang's 91-paper audit dataset + six-line reporting minimum (2611.18934); Liu's look-ahead-free LLM-forecast repo (2612.04972).

## Watchlist updates
New authors/players worth tracking (added to `watchlist.md`):
- **Henry Zhang** — bounded agentic research loops + pre-registered literature audits (the honest-evaluation thread's most prolific practitioner; 2611.06607, 2611.18934).
- **Yuki Oda / Kiyoshi Izumi (Univ. of Tokyo)** — "datable masked news" LLM-backtest leakage diagnostics (2612.28838).
- **Yifei Chen / Bryan Kelly / Dacheng Xiu** — LLM economic embeddings for expected returns; interpretable-vs-flexible text alpha (2612.17923).
- **Sai Niranjan Ramachandran** — algorithmic-MM → endogenous rough volatility via Dean–Kawasaki SPDE (2611.24028).
- **Ursina Sanderink** — detectability bounds for uncertainty-as-regime-detector; reliability architecture (2611.27992, 2603.13252).
- **W.K. Khoong** — physics-inspired OHLCV signal family; the 2026-12-20 `candle_accel` anchor (2612.08094).
- **Álvaro Cartea / Leandro Sánchez-Betancourt** — informed-trading / signal-leakage market-making equilibria (2612.18365).
- **Ke Wang / Yangyang Liang** (PEG-Bench) and **Jimmy Chan / Kevin Lee** (QuantCortex) — backtest-audit harness authors.

## Open questions / threads to pull next run
- **The honest-evaluation thread has now produced a literature audit (91 papers), a codebase audit (QuantLib), and three evaluation-choice audits in one window.** The open question is whether any *proposer-side* method this quarter survives one of these auditors end-to-end — none in this batch was run through its own harness to a positive post-cost, multiplicity-adjusted result.
- **The intraday / multi-coin loader is now the only thing standing between this repo and the live frontier — and the evidence is overwhelming.** Three of this window's crypto findings (PEG-Bench LOB, Ramachandran's ~790M-order Binance mechanism, Wołyniak/Ślepaczuk hourly BTC) and the entire cross-sectional risk cluster (higher-moment shrinkage, GIDF stat-arb, Decoupled Schur) live at resolutions the daily single-asset cache cannot reach. The 22nd straight daily-crypto non-advance (below) is the clearest possible signal that the blocker is **data resolution, not model**.
- **Candle Acceleration's companion signals (Volume Propulsion, Acceleration-Gap COR) are buildable the moment a market benchmark is available** — their beta/`W_t` terms need a reference series (SPY for equities; a BTC-benchmark or an equal-weight crypto index for crypto). Worth a cross-sectional crypto test when the multi-coin loader lands.
- **Oda/Izumi's "date-identification split" is a cheap, general LLM-backtest guardrail** — if an LLM-text axis is ever added here, report accuracy split by whether the model dated the masked input correctly.
