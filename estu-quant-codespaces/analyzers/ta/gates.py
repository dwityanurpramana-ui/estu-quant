from .core import compute_hh_hl, compute_vwap
from typing import List
from bus.contracts import TAFeatures

def ta_features(last_series: List[int], vol_series: List[int], atr14: float,
                freq:int, last:int, iep:int, stack_ratio:float) -> TAFeatures:
    hh, hl = compute_hh_hl(last_series, window=7)
    vwap = compute_vwap(last_series, vol_series)
    freq_gate = freq >= 1000
    last_vs_iep = (last >= iep) if iep is not None else True
    stack_gate = stack_ratio >= 1.2
    base = 0
    if last >= vwap: base += 3
    if last >= hh: base += 3
    if stack_gate: base += 2
    if freq_gate:  base += 2
    return TAFeatures(hh1m=hh, hl1m=hl, vwap=vwap, atr14=atr14,
                      freq_gate=freq_gate, last_vs_iep=last_vs_iep,
                      stack_gate=stack_gate, ta_score=float(base))
