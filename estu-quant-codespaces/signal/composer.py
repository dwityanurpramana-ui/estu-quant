from bus.contracts import CompositeSignal
def compose_signal(ta: float, fa: float, news: float, liq_gate: bool=True) -> CompositeSignal:
    score = 0.6*ta + 0.2*fa + 0.2*news
    return CompositeSignal(t=None, symbol="", ta=ta, fa=fa, news=news, liq_gate=liq_gate, score=score)
