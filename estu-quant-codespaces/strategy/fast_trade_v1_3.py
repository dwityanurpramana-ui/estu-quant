from bus.contracts import TradePlan
def build_tradeplan(symbol:str, entry:int, atr:int) -> TradePlan:
    tp1 = entry + int(round(atr*0.75))
    tp2 = entry + int(round(atr*1.5))
    tp3 = entry + int(round(atr*2.5))
    sl  = entry - int(round(atr*1.0))
    return TradePlan(t=None, symbol=symbol, entry_range=(entry, entry+2),
                     tp1=tp1, tp2=tp2, tp3=tp3, sl=sl,
                     notes="Estu 1.3 mock plan")
