from typing import List

def compute_hh_hl(prices: List[int], window:int=7):
    if not prices:
        return 0, 0
    w = prices[-window:]
    return max(w), min(w)

def compute_vwap(prices: List[int], vols: List[int]):
    if not prices or not vols or len(prices) != len(vols):
        return 0.0
    num = sum(p*v for p, v in zip(prices, vols))
    den = sum(vols)
    return num/den if den else 0.0
