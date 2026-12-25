# Watchlist — Quant Scout config

This is the tunable control file for the scout. Edit freely; it is re-read on every
run. Add players, sources, categories, or keywords to steer what gets surfaced.

---

## Focus areas (priorities)
1. **ML / AI for alpha** — machine learning, deep learning, RL, LLMs for signal
   generation, forecasting, alpha mining, feature engineering.
2. **Microstructure & execution** — market microstructure, order flow, Kyle/PIN-type
   models, optimal execution, market making, HFT, transaction-cost analysis.
3. **Risk & portfolio** — factor models, portfolio construction, risk management,
   regime detection, drawdown/crash mitigation.
4. **Asset class / market** — equities, futures, FX, crypto, options & derivatives.
   *(User to refine which markets matter most — add notes here.)*

---

## Sources to scan (in priority order)
- **arXiv** q-fin categories: `q-fin.TR` (trading & microstructure), `q-fin.PM`
  (portfolio mgmt), `q-fin.ST` (statistical finance), `q-fin.CP` (computational),
  `q-fin.RM` (risk), plus `econ.GN`, `cs.LG`, `stat.ML` when finance-applied.
- **SSRN** — finance working papers (factor research, microstructure).
- **Scholar Gateway (MCP)** — academic search across journals.
- **GitHub** — high-star quant repos, new strategy/library releases.
- **Quant blogs / newsletters** — practitioner writeups, firm research notes.
- **Discovery layers** — alphaXiv (alphaxiv.org), Cool Papers (papers.cool), and curated
  indexes like `wangzhe3224/awesome-systematic-trading` (added 2026-06-16).

---

## Global players to track
Firms, labs, and authors whose output is worth following. Grow this list over time.

| Player | Type | Why track |
| --- | --- | --- |
| Zura Kakushadze (Quantigic Solutions) | Author/firm | Alpha formulas, factor models |
| Guido Baltussen / Robeco | Author/firm | Factor & momentum research |
| AQR Capital | Firm | Factor investing, academic-grade research |
| Two Sigma / Jane Street / Jump | Firm | ML, microstructure, execution (public writeups) |
| Marcos López de Prado | Author | ML for finance, backtesting pitfalls |
| QuantaAlpha team (Tsinghua/PKU/CAS/CMU/HKUST) | Academic consortium | LLM-driven alpha mining (added 2026-06-16) |
| FinStep-AI | Lab | RL alpha screening — Alpha-R1 (added 2026-06-16) |
| Fabrizio Lillo (Scuola Normale Superiore) | Author | Market microstructure, price impact, adverse selection (added 2026-06-16) |
| Stefan Zohren / Oxford-Man Institute | Author/lab | Deep learning for systematic macro; Momentum Transformer lineage (added 2026-06-16) |
| John Graham & Campbell Harvey (Duke/Fuqua) | Authors | LLM-as-expectations-data; foundational factor/asset-pricing (added 2026-06-17) |
| Tim Gebbie & Chris Angstmann (UCT/UNSW) | Authors | Reaction–diffusion microstructure; trade-sign memory, square-root impact, Epps effect (added 2026-06-17) |
| Peter Cotton | Author | High-dimensional covariance shrinkage / portfolio damping (added 2026-06-17) |
| Blanka Horvath & Hans Buehler | Authors | Deep hedging / volatility-surface learning; differentiable IV (added 2026-06-17) |
| Michael Ludkovski (UCSB) | Author | Computational finance; RL for optimal stopping (added 2026-06-17) |
| Christoph Schmidhuber (ZHAW) | Author | Econophysics; trend-conditioned vol/correlation forecasting, critical phenomena (added 2026-06-20) |
| HKU Data Science Lab (HKUDS) | Lab | Agentic-finance frameworks & open-source tooling — Vibe-Trading (added 2026-06-20) |
| Cathy Yi-Hsuan Chen / Fengxiang He | Authors | LLM-agent on-chain/DeFi risk supervision — DeXposure-Claw (added 2026-06-20) |
| Matthew Francis Dixon | Author | Agentic-AI model risk for finance — POMDP belief-VaR, agentic validation frameworks (added 2026-06-21) |
| Li Xia | Author | Geometric theory of LLM-guided discovery / factor-mining bottlenecks (added 2026-06-21) |
| Sebastien Lleo & Wolfgang Runggaldier | Authors | Risk-sensitive stochastic control + RL for allocation; continuous-time q-learning, fractional Kelly (added 2026-06-23) |
| Bruce Mizrach (Rutgers) | Author | Market microstructure economist; on-chain/L2 transaction-cost mapping (added 2026-06-23) |
| Luca Capriotti | Author | Fast/semi-analytical pricing (path integrals, AAD) for credit & XVA (added 2026-06-23) |
| Fabio Sigrist (HSLU) | Author | Gradient boosting + spatio-temporal mixed models (gpboost); bounded-ratio credit targets (added 2026-06-23) |
| Mao Guan / Qian Chen | Authors | Leakage-aware LLM forecasting & macro-factor ranking; rigorous decision-time evaluation protocol (added 2026-06-24) |
| Useong Shin | Author | Factor-model diagnostics — construction-dependence & body-tail tests of pricing models (added 2026-06-24) |
| Ruodu Wang (Waterloo) | Author | Risk-measure theory; VaR (super)additivity, diversification limits under heavy tails (added 2026-06-24) |
| Jakub Michańków / Paweł Sakowski (UW QFRG) | Authors | ML for derivatives pricing / XVA — randomized neural networks (added 2026-06-24) |
| Diego Klabjan (Northwestern) | Author | ML for futures stat-arb; hierarchical graph learning on term structure / calendar spreads (added 2026-06-25) |
| C. Evans Hedges | Author | Scaling-laws + latency-efficient ML architectures for LOB microstructure prediction (added 2026-06-25) |
| Claudio J. Tessone / UZH Blockchain Center | Author/lab | Empirical crypto & Ethereum economics — staking, validator dynamics, on-chain carry (added 2026-06-25) |
| Leif Andersen & Andrey Itkin | Authors | Production-grade derivatives pricing — integral-equation / Volterra early-exercise methods under time-dependent stochastic vol (added 2026-06-27) |
| Svetlozar T. Rachev | Author | Heavy-tailed / CVaR portfolio construction — Student-t copula + ARMA-GARCH (added 2026-06-27) |
| Rudi Zagst / TUM Mathematical Finance | Author/lab | ML for fixed-income / term-structure forecasting & portfolio applications (added 2026-06-27) |
| Thibaut Mastrolia (UC Berkeley IEOR) | Author | Optimal control / market making; signature methods, Sig-REINFORCE quoting (added 2026-06-28) |
| Ruimeng Hu (UCSB) | Author | Mean-field games; finite-player↔MF convergence for insurance & financial markets (added 2026-06-28) |
| Xavier Fonseca | Author | Decision-theoretic covariance/portfolio estimation; exact regret geometry for GMV under heavy tails (added 2026-06-29) |
| Matloob Khushi / Josiah Poon (Univ. of Sydney) | Authors | ML for crypto forecasting; cross-asset graph-attention models — CryptoGAT (added 2026-06-29) |
| Daniele Angelini | Author | Fractional-calculus market-efficiency / rough-volatility detection; Grünwald–Letnikov Hurst regime tests (added 2026-06-29) |
| Andrei Bysik & Robert Ślepaczuk (Univ. of Warsaw QFRG) | Authors/lab | Execution-realistic crypto ML; cost-aware filters, rigorous walk-forward backtesting (added 2026-06-30) |
| Victoria Portnaya | Author | Microstructure of return predictability; sign-vs-magnitude decomposition, prediction-market mispricing (added 2026-07-01) |
| Austin Pollok & Kevin Robik | Authors | End-to-end differentiable-Sharpe portfolio policies; cross-asset futures timing; honest AI-vs-simple-rules benchmarking (added 2026-07-02) |
| Umut Çetin & Giulia Livieri | Authors | Asymmetric-information LOB theory; liquidity-tail-dependent price impact and adverse selection (added 2026-07-02) |
| Fabio Biancalana (Hayward/Lennon) | Author | Nonlinear-physics (NLS / rogue-wave) methods for extreme-event & vol-spike early warning (added 2026-07-02) |
| Peter Reinhard Hansen (UNC) | Author | Econometrics of intraday/periodic return predictability & realized volatility; Quarter-Hour Effect (added 2026-07-15) |
| Alexander Barzykin (HSBC) | Author | Electronic FX/OTC market making — RFQ pricing, reputation-feedback quoting (added 2026-07-15) |
| Ibrahim Ekren / Evangelos Nikitopoulos | Authors | Multi-asset Kyle equilibria under stochastic liquidity; optimal-transport methods in microstructure (added 2026-07-15) |
| Anand Deo / Mantu Gupta | Authors | Extreme-value & generative rare-event simulation for stress laws (SS-GEN); large-deviations tail-risk (added 2026-07-15) |
| Ciamac C. Moallemi (Columbia) | Author | Market design / market making; prediction-market volatility structure (added 2026-07-15) |
| Artur Sepp & Vladimir Lucic | Authors | Practitioner-grade trend-following theory — spectral-mass/low-freq-autocorrelation, closed-form Sharpe, cost-adjusted span selection (added 2026-07-29) |
| Charles-Albert Lehalle | Author | Execution/microstructure; fundamentals-driven covariance (CD-DFM), zero-shot asset onboarding (added 2026-07-29) |
| Igor Halperin & Andrey Itkin | Authors | Physics-informed RL for portfolio choice — HJB-via-PINN one-shot offline (SciPhy); derivatives pricing (added 2026-07-29) |
| Rosario N. Mantegna / Christian Bongiorno | Authors | Econophysics; compact-NN covariance cleaning, volatility-drag control under leverage (added 2026-07-29) |
| Josh Molnar | Author | Structural BTC cycle timing — halving clock, time-since-genesis power law; pre-registered falsifiable windows (added 2026-08-05) |
| Francesco Landolfi | Author | Distribution-aware drawdown risk — Monte-Carlo four-measure framework extending Rej-Seager-Bouchaud; fBM scaling (added 2026-08-05) |
| Robert Jacob Ryan | Author | Conformal-interval position sizing (Conformal Kelly); exemplary pre-registration / sealed-OOS protocol (added 2026-08-05) |
| Lucas Rabechini Amaral | Author | Closed-form optimal microstructure mean-reversion bands; OU gap dynamics, option-value-of-waiting (added 2026-08-05) |
| Ramon Marc Garcia Seuma | Author | Crypto-perpetual liquidation-cascade early-warning empirics; endogenous-vs-exogenous critical-slowing-down; subcritical branching in first-order transitions — "no scalar pre-state measure grades severity" (added 2026-08-05) |
| Daojing Zhai | Author | On-chain/DEX microstructure; persistent wallet-informativeness as return-predictive signal, public-identity adverse selection (added 2026-08-12) |
| Alejandro Rodriguez Dominguez & Miquel Noguer i Alonso | Authors | Causal experimental design for trading-strategy capacity/crowding; causal portfolio choice / driver-manifold hedging (added 2026-08-12) |
| Danilo Mandic / Imperial GSP team | Author/lab | Graph-signal-processing portfolio construction — factor-graph diversification via exposure-locality (MINGLE) (added 2026-08-12) |
| Shinji Kakinaka & Ken Umeno | Authors | Multifractal cross-correlation risk measures; signed-MFCCA allocation beating mean-variance on tails (added 2026-08-12) |
| Jaehyung Choi | Author | Entropic-VaR / tempered-stable Lévy portfolio construction; closed-form portfolio EVaR from asset/component params, coherent heavy-left-tail control beating CVaR (added 2026-08-19) |
| Antonio Briola & Tomaso Aste (UCL) | Authors | Network-filtered interpretable neural architectures — MFCF→Homological-NN, dependence-graph-derived depth/width/sparsity for cross-sectional return prediction (added 2026-08-19) |
| Weicheng Ye & Haizhao Yang | Authors | Agentic alpha discovery with verified-artifact search + adversarial re-execution veto + budget allocation (AgonAlpha) (added 2026-08-19) |
| Carmine Ventre & Namid Stillman (King's College London) | Authors/lab | Flow-matching / diffusion LOB generation + synthetic-data evaluation — FlowLOB, LOB-ID, diffusion-in-finance survey (added 2026-08-19) |
| Junyi Ye | Author | Where-to-inject-regime-information neural volatility forecasting (RG-ResMoE, "route don't feed"); post-training quantization for financial time series (added 2026-08-19) |
| Alireza Kargarzadeh & Arman Khaledian | Authors | Large-scale LLM news-event taxonomy + abnormal-return drift/reversal mapping; LLM multimodal small-cap selection (added 2026-08-19) |
| Charlie Che & Pradeepta Das | Authors | Transport-geometry theory of implied-variance-surface dynamics — generalized SSR, higher-order stickiness coefficients (added 2026-08-19) |
| Travis L. Johnson | Author | Long-horizon complete-financial-statement forecasting — Forma / ProForma-20Q, masked-tuple Gaussian transformer for DCF-relevant valuation (added 2026-08-19) |
| Nadav A. Kitron & Jonathan M. Wengrowicz | Authors | Matched cross-market crypto microstructure — short-horizon *directional* reversal (sign-not-magnitude), 90%-of-183-Binance-pairs at 15-min vs 2.7% US equities (added 2026-08-26) |
| Lucas Carvalho | Author | Eigenspace-rotation asset pricing — the "reconfiguration premium": rate of correlation-map turning priced into the VRP, unspanned by level measures (added 2026-08-26) |
| Jiayu Li | Author | Exact-Kelly gradient-boosted portfolios (KellyBoost, closed-form gradient+Hessian); axiomatic/canonical-form theory of quant systems (added 2026-08-26) |
| Andrey Itkin (solo) | Author | Inelastic-market calibration — Lean Marketron, generalized Langevin equation w/ state-modulated memory kernel, identifiable "market price of flow risk" (added 2026-08-26) |
| Anran Hu / Silvana M. Pesenti / Xiaofei Shi | Authors | Continuous-time CVaR-constrained dynamic allocation — auxiliary-threshold rep, strong duality without market completeness, asymmetric state-dependent de-risking (added 2026-08-26) |
| Patrick Cheridito / Moritz Weiss (ETH Zürich) | Authors | Multi-level RL market making — logistic-normal order allocation, deep-set LOB encoder, potential-based reward shaping (added 2026-08-26) |
| Xin Guo / Ruixun Zhang | Authors | Tradable Itô signatures — signature components as self-financing-replicable hedging instruments, model-free interpretable dynamic hedging (added 2026-08-26) |
| Eray Gençay | Author | Leakage-safe, search-aware honest evaluation of LLM strategy discovery — structural (not statistical) look-ahead guardrails; leaky-oracle-survives-DSR demonstration (added 2026-09-02) |
| Ezra Goliath / Tim Gebbie | Authors | Metaorder reconstruction & Lillo-Mike-Farmer identification from *anonymous* public data; impact-stylised-facts ≠ mechanism validation (added 2026-09-02) |
| Sheryan Kumar | Author | Real-data deep-hedging vs classical no-trade-band on crypto options — honest negatives (deep nets fail to learn inactivity) (added 2026-09-02) |
| Christian Bongiorno / Lorenzo Villassero | Authors | Neural shrinkage of indefinite pairwise-complete correlation matrices for small-cap universes (extends Bongiorno/Mantegna covariance-cleaning lineage) (added 2026-09-02) |
| Marcus Gawronsky / Chun-Sung Huang | Authors | Portfolio risk geometry from LLM news-embedding Wasserstein distributional fields, no return covariance (early/in-sample) (added 2026-09-02) |
| Parsa Yousefnezhad | Author | Multi-scale-TCN (InceptionTCN) + profit-optimized-threshold forecasting of economically-significant BTC moves (added 2026-09-02) |
| Nils Bundi | Author | AMM LP economics — optimal block time under jump-diffusion prices (block cadence vs LVR/fees) (added 2026-09-02); DeFi operational-risk tail pricing via Basel LDA (added 2026-09-09) |
| Joseph Leclère & Mathieu Rosenbaum | Authors | Mean-field microstructure equilibria under market impact — predictable Volterra/long-memory signal cancels impact → observed price is a pure martingale (added 2026-09-09) |
| Madeleine Udell (w/ V. Y. Wang) | Author | Convex cross-impact + transient-impact transaction-cost modeling; manipulation-free calendar-spread/relative-value execution costs (added 2026-09-09) |
| Kay Giesecke (w/ Pan, Ding) | Author | Agentic empirical asset pricing — evaluating the factor-*discovery system* not just its outputs; rolling re-execution reliability (added 2026-09-09) |
| Peng Liu & Yang Liu | Authors | Majorization theory of diversification-vs-concentration under dependence uncertainty; robust optimum concentrates under unknown dependence (added 2026-09-09) |
| Kyungsub Lee | Author | Asymmetric long-memory volatility — ALM-GARCH sign-dependent kernel injection (level + memory channels), 2D Markov-chain vol dynamics (added 2026-09-16) |
| Emmanuel Bacry & Jean-François Muzy | Authors | Rough / multifractal volatility, stationary-fBM log-vol, Hawkes-process microstructure lineage (added 2026-09-16) |
| Stephen P. Boyd (Stanford) | Author | Convex-optimization portfolio construction (CVXPY); simple replicable dynamic vol-control / multi-asset allocation baselines (added 2026-09-16) |
| Ramzi Jebali | Author | Bayesian online change-point detection (BOCPD) on signed order flow; real-time regime breaks (added 2026-09-16) |
| Marc da Costa Nunes | Author | Geometry of large signal libraries — signal-vs-PnL spectra, crowding-vs-artifact separation (added 2026-09-16) |
| Pasquale Della Corte / Robert Kosowski (Imperial) | Authors | Short-selling bans, liquidity & price efficiency; factor/derivatives empirics (added 2026-09-16) |
| Simon Trimborn | Author | Market-informed networks for modeling & forecast evaluation of financial extremes (added 2026-09-16) |
| Chung-Han Hsieh | Author | Cost-aware online window aggregation (Hedge/Fixed-Share, turnover-inclusive) + robust bounded-drawdown control; the `online_window` backtest anchor and a natural next-overlay source (added 2026-09-30) |
| Bo Qu / Licheng Wang | Authors | Anytime-valid frozen-referee for agentic factor mining ("propose don't judge"); extends the Giesecke/Gençay honest-evaluation lineage (added 2026-09-30) |
| Kelvin J.L. Koa | Author | Self-evolving multi-agent symbolic discovery + retrieval-augmented diffusion SDF portfolios; prolific (added 2026-09-30) |
| Lisa R. Goldberg / Alec N. Kercheval | Authors | PC-error bounds in high-dimensional factor models; complements Cotton covariance-cleaning lineage (added 2026-09-30) |
| Mingyang Chen / Wei Jin | Authors | Financial-agent evaluation — Policy-Value Audit, composition-vs-selection decomposition of LLM-agent returns (attribution-layer extension of the honest-eval lineage) (added 2026-10-07) |
| Carlo Campajola | Author | Deep-RL execution games — learned-collusion detection, "correct reward is not enough" PPO diagnosis in analytically-solved games (added 2026-10-07) |
| Ali Habibnia / Alexander Ardaiz | Authors | Crypto RL order-execution honest-negatives; seed-robustness discipline, MoE-masks-training-failure (added 2026-10-07) |
| Daniel Kuhn (EPFL) | Author | Distributionally-robust optimization; two-budget adversarial deep hedging (WRAP), foundational DRO (added 2026-10-07) |
| Matteo Smerlak | Author | Optimal trading filters — Wiener-Hopf conversion of a forecast to a position under transient impact; the theory of the *value of a signal after costs* (Gârleanu-Pedersen aim-portfolio, fractional filters); anchor of the 2026-10-21 gp_aim backtest (added 2026-10-21) |
| Alex Vidovich & Zivana Zerjal | Authors | Practitioner honest-negatives — backtest-vs-live reconciliation, data/code/config defect taxonomies + 10-point checklist (added 2026-10-21) |
| Julius F. Bonart | Author | Diffusive market impact; the square-root-impact-law-from-diffusivity program Bouchaud/Mastromatteo/Tóth engage with (added 2026-10-21) |
| Minkey Chang | Author | Amortized neural filtering for calibrated posteriors in statistical arbitrage (added 2026-10-21) |
| Eric Benhamou / Jean-Jacques Ohana (Homa Capital) | Authors/firm | Honest-eval + crowding — PROMOTE anytime-valid promotion tests (sequential cousin of deflated-SR), collision-aware learned-portfolio layer (added 2026-11-04) |
| Amir Dehkordi + Amir/Arman Khaledian | Authors | OLIVIA blinded-IC LLM news-prediction protocol — "the market reads the news first"; upgrades the Kargarzadeh/Khaledian line (added 2026-11-04) |
| Gulsah Bicki & Taylan Akdogan | Authors | Lag-resolved preceding-trend volatility leverage effect; crypto-specific arrow-of-time vol response (BTC/ETH vs equities); the 2026-11-04 trend_leverage backtest anchor (added 2026-11-04) |
| Jingqiu Ding | Author | Hyperliquid L4 wallet-identity short-horizon return prediction (co-author with Daojing Zhai) (added 2026-11-04) |
| Supriadi | Author | Downside-semicovariance NCO + sticky-HMM regime-persistent sector rotation (Asym-Sticky-NCO) (added 2026-11-04) |
| Yadh Hafsi & Grégoire Szymanski | Authors | Queue-sensitive propagator passive-market-impact calibration (with Lillo) (added 2026-11-04) |
| Damir Filipovic & Andrea Ruglioni | Authors | PanelGP probabilistic (Gaussian-process) factor model for asset-return panels (added 2026-11-04) |
| Kiyoshi Kanazawa / Shunta Fujiwara / Yuki Sato (Kyoto) | Authors | Econophysics microstructure; propagator/impact *identifiability* no-go theorems — Wiener-Hopf deconvolution forces inferred kernel transient even under permanent impact, square-root law compatible with permanent impact (added 2026-11-14) |
| Henry Zhang | Author | Bounded agentic quant-research loops — conjunction-of-gates + single-use holdout + hash-chained ledger honest evaluation (Autonomous Quant Researcher); Sharpe-3-validation→0.26-holdout cautionary (added 2026-11-14) |
| Andrew Butler / Adam Butler / Maciej Zawadzki | Authors/firm | Practitioner global-futures factor research — idiosyncratic per-market nonlinear TSMOM + global seasonality factor; after-cost-honest walk-forward, slow-seasonal net-positive (added 2026-11-14) |
| John Hull / Zissis Poulos / Andreas Veneris (Toronto) | Authors | Risk-sensitive RL options market making / hedging on real SPX options; training-distribution (empirical vs simulated) is the dominant lever, regime-conditional (added 2026-11-14) |
| Hieu Tran / Hong Yu | Authors | Microstructure-invariance zero-shot transfer of RL execution policies across assets/venues/epochs; honest "pooled-comparator gap ≠ correct representation" (added 2026-11-14) |
| Anastasis Kratsios | Author | Certifiably-arbitrage-free neural operators for option-price surfaces (AFNO, with Buehler/Horvath); post-hoc no-arbitrage projection provably may not exist (added 2026-11-14) |
| Ed deHaan / Allen H. Huang | Authors | Tabular foundation models (TabFM) for financial/accounting prediction; synthetic-pretraining as a leakage-safe baseline beating trees + fine-tuned LLMs (added 2026-11-14) |
| Carlos Baquero / Raquel Menezes | Authors | Pre-registered identifiability testing of BTC power-law / long-run trend claims — "deceleration without identification", Gompertz-vs-power-law indistinguishable, reversion-to-trend undecidable; the 2026-11-14 powerlaw_trend backtest anchor (added 2026-11-14) |
| Brian Sing Fan Chan / Jennifer So Kuen Chan | Authors | Forecast-supervised learned realized measures (Neural RM) — intraday-aggregation weights learned from the forecast objective, classical RM as the uniform-weight special case (added 2026-11-14) |
| Henry Zhang | Author | Honest-evaluation thread's most prolific practitioner — bounded agentic research loops + pre-registered literature audits (91-LLM-trading-paper evidence audit, six-line reporting minimum) (added 2026-12-20) |
| Yuki Oda / Kiyoshi Izumi (Univ. of Tokyo) | Authors/lab | LLM-backtest leakage diagnostics — "datable masked news": apparent text-forecast skill is latent publication-date identification; report accuracy split by correct-dating (added 2026-12-20) |
| Yifei Chen / Bryan Kelly / Dacheng Xiu | Authors | LLM economic embeddings for expected returns (OSE flexible vs RIE interpretable); foundational empirical asset pricing (added 2026-12-20) |
| Sai Niranjan Ramachandran | Author | Endogenous rough volatility from algorithmic market making — desks as async SGD → Dean–Kawasaki SPDE, heterogeneous lookbacks → power-law order-flow memory (added 2026-12-20) |
| Ursina Sanderink | Author | Detectability bounds for reliability architecture — per-prediction uncertainty cannot detect regimes under concept shift; Y-conditioning RankIC CUSUM alternative (added 2026-12-20) |
| W.K. Khoong | Author | Physics-inspired OHLCV signal family (candle acceleration, critical slowing, spin consensus, volume propulsion); the 2026-12-20 `candle_accel` backtest anchor; honest drawdown-trade-off-not-outperformance framing (added 2026-12-20) |
| Álvaro Cartea / Leandro Sánchez-Betancourt (Oxford) | Authors | Informed-trading / signal-leakage market-making equilibria — a market maker may rationally decline her own signal (added 2026-12-20) |
| Ke Wang / Yangyang Liang (PEG-Bench); Jimmy Chan / Kevin Lee (QuantCortex) | Authors | Backtest-audit harnesses — predictive-ranking-vs-post-cost benchmark; evaluation-contract + executable-check accounting audit (added 2026-12-20) |
| Baojun Dou / Shakeel Gavioli-Akilagun / Sudhir Tiwari / Qiwei Yao (LSE) | Authors | Change-point pairs trading — online detection of the strong↔weak mean-reversion switch in a cointegrated spread, minimax detection delay; the 2026-12-25 `cp_pairs` backtest anchor (added 2026-12-25) |
| Nick Firoozye / Philip Treleaven (UCL) | Authors | Queue-position estimation from L2 order books via formally-verified L3 (DAgger) supervision; the Verified Market Simulator (Rocq/OCaml) (added 2026-12-25) |
| Pierpaolo Armilio / Luciano Campi | Authors | Kyle-Back mean-field microstructure with a large population of insiders — Kalman-Bucy → 2D ODE, linear-Volterra pricing rule, ε_N-Nash (with tracked Çetin) (added 2026-12-25) |
| Antoine Jacquier / Lukas Gonon (Imperial) | Authors | Neural de-Americanisation — generative-prior one-pass American→pseudo-European implied-vol extraction (Horvath/Buehler-adjacent deep-vol lineage) (added 2026-12-25) |
| Michele Azzone / Jean-Baptiste Moulierac / Gabriele Sbaiz | Authors | Additive-mixture (NIG/CGMY) fast joint SPX/VIX option calibration — closed-form, day-stable, 10× faster than quintic-OU (added 2026-12-25) |
| Abdullah Karasan / Gerhard-Wilhelm Weber | Authors | Distance-to-Drift first-passage boundary monitoring — volatility-scaled crossing probability with adaptive rolling-quantile boundaries (added 2026-12-25) |
| Tenghan Zhong | Author | Anchored option hedging with factor-neutral trust-gated updates (FNUG, ICAIF'26); shared-input heavy-tail model-selection theory (added 2026-12-25) |
| Sparsh Sumani / Shreya Jain / Divya Agrawal / Paridhi Ramtani | Authors | APS multi-resolution neural + linear cross-sectional price-path signals beyond momentum (US large-caps) (added 2026-12-25) |
| _add your own…_ | | |

---

## Seed examples — the quality bar
These are reference items the user flagged as the *kind* of research that is
beneficial. New findings should be at least this useful, novel, or actionable.

1. **101 Formulaic Alphas** — Zura Kakushadze (Quantigic Solutions), Dec 2015.
   Explicit alpha formulas that double as executable code. *Focus: ML/alpha.*
   arXiv: https://arxiv.org/abs/1601.00991
2. **Momentum factor investing: Evidence and evolution** — Baltussen, Dom, Van Vliet,
   Vidojevic, Oct 2025. Momentum's evolution from price-based to fundamental/
   network-based trends; risk-managed momentum. *Focus: risk/portfolio.*
3. **je-suis-tm/quant-trading** — GitHub, ~10k★. Python implementations of many
   strategies (Bollinger, MACD, pair trading, Monte Carlo, London Breakout, etc.).
   *Focus: resources/code/skills.* https://github.com/je-suis-tm/quant-trading
4. **Insider and stealth trading with dynamic legal risk** — Qiao & Xia, 2026
   (arXiv econ.GN). Continuous-time Kyle-type model with dynamic legal risk.
   *Focus: microstructure/execution.*

---

## Keywords to boost
`alpha mining`, `optimal execution`, `market making`, `factor timing`, `regime
detection`, `reinforcement learning trading`, `limit order book`, `transaction cost`,
`deflated Sharpe`, `combinatorial purged CV`, `Kyle model`, `cross-sectional momentum`.

## Exclusions / noise to drop
Marketing/listicle content, paywalled-with-no-abstract items, get-rich-quick blogs,
re-posts of already-captured papers (see `INDEX.md` ledger).
