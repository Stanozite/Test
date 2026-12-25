"""Strategy registry. The /backtest skill adds new strategies here."""
from .base import Strategy, run_vectorized
from .ma_crossover import MACrossover
from .cost_aware_momentum import CostAwareMomentum
from .lag1_reversal import Lag1Reversal
from .tsmom import TSMom
from .donchian_breakout import DonchianBreakout
from .trend_filter import TrendFilter
from .dow_seasonality import DowSeasonality
from .vol_regime import VolRegime
from .halving_clock import HalvingClock
from .cascade_warning import CascadeWarning
from .evar_regime import EVaRRegime
from .multiscale_move import MultiscaleMove
from .volterra_signal import VolterraSignal
from .asym_longmem_vol import AsymLongMemVol
from .pairs_meanrev import PairsMeanRev
from .online_window import OnlineWindow
from .weak_meanrev import WeakMeanRev
from .gp_aim import GPAim
from .trend_leverage import TrendLeverage
from .powerlaw_trend import PowerLawTrend
from .candle_accel import CandleAccel
from .cp_pairs import CPPairs

REGISTRY = {cls.name: cls for cls in (MACrossover, CostAwareMomentum, Lag1Reversal, TSMom, DonchianBreakout, TrendFilter, DowSeasonality, VolRegime, HalvingClock, CascadeWarning, EVaRRegime, MultiscaleMove, VolterraSignal, AsymLongMemVol, PairsMeanRev, OnlineWindow, WeakMeanRev, GPAim, TrendLeverage, PowerLawTrend, CandleAccel, CPPairs)}


def get(name: str) -> type[Strategy]:
    if name not in REGISTRY:
        raise KeyError(f"unknown strategy '{name}'; have {sorted(REGISTRY)}")
    return REGISTRY[name]
