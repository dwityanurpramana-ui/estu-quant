from bus.inmemory import BUS
from bus.contracts import Toplist, OrderBook
from analyzers.ta.gates import ta_features
from signal.composer import compose_signal
from strategy.fast_trade_v1_3 import build_tradeplan
from mm.sizing import size_by_score
from notifiers.telegram_stub import notify
from datetime import datetime

def main():
    # Mock publish
    BUS.publish("x:toplist", Toplist(t=datetime.now(), symbol="PSAB", rank=1, value=1e9, volume=5_000_000, freq=2500, session="s1"))
    BUS.publish("x:orderbook", OrderBook(t=datetime.now(), symbol="PSAB", bb=444, bo=446, stack_ratio=1.35, iep=442, last=444, session="s1"))
    # Consume
    toplists = BUS.consume("x:toplist")
    orderbooks = BUS.consume("x:orderbook")
    if not toplists or not orderbooks:
        print("No data; mock failed"); return
    tl, ob = toplists[0], orderbooks[0]
    taf = ta_features([436,438,440,442,444,446,444], [1,1,1,1,2,2,1], atr14=20, freq=tl.freq, last=ob.last, iep=ob.iep, stack_ratio=ob.stack_ratio)
    sig = compose_signal(ta=taf.ta_score, fa=6.0, news=6.0, liq_gate=True)
    plan = build_tradeplan(symbol=tl.symbol, entry=ob.last, atr=20)
    size = size_by_score(sig.score)
    notify("telegram", f"{tl.symbol} score={sig.score:.1f} size={size*100:.0f}% entry={plan.entry_range} tp1={plan.tp1} sl={plan.sl}")
    print("DONE")

if __name__ == "__main__":
    main()
