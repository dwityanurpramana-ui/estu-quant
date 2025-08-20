from pydantic import BaseModel, Field
from typing import List, Tuple, Optional
from datetime import datetime

Session = str  # "pre" | "s1" | "s2" | "post"

class Toplist(BaseModel):
    t: datetime
    symbol: str
    rank: int
    value: float
    volume: int
    freq: int
    session: Session

class OrderBook(BaseModel):
    t: datetime
    symbol: str
    bb: int  # best bid
    bo: int  # best offer
    stack_ratio: float  # bid_stack / offer_stack
    iep: Optional[int] = None
    last: Optional[int] = None
    session: Session

class Tick(BaseModel):
    t: datetime
    symbol: str
    last: int
    high: int
    low: int
    vol: int
    turnover: float
    session: Session

class NewsItem(BaseModel):
    t: datetime
    symbols: List[str] = Field(default_factory=list)
    headline: str
    source: str
    sentiment: float = 0.0  # -1..+1
    risk_flag: bool = False

class FA(BaseModel):
    t: datetime
    symbol: str
    rev: float = 0.0
    yoy: float = 0.0
    opm: float = 0.0
    netm: float = 0.0
    roe: float = 0.0
    der: float = 0.0
    capex: float = 0.0

class TAFeatures(BaseModel):
    hh1m: int
    hl1m: int
    vwap: float
    atr14: float
    freq_gate: bool
    last_vs_iep: bool
    stack_gate: bool
    ta_score: float = 0.0

class CompositeSignal(BaseModel):
    t: datetime
    symbol: str
    ta: float = 0.0
    fa: float = 0.0
    news: float = 0.0
    liq_gate: bool = True
    score: float = 0.0

class TradePlan(BaseModel):
    t: datetime
    symbol: str
    entry_range: Tuple[int, int]
    tp1: int
    tp2: int
    tp3: int
    sl: int
    notes: str = ""
