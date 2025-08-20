from collections import defaultdict, deque
from typing import Deque, Dict, Any, List

class InMemoryBus:
    def __init__(self, maxlen:int=10000):
        self.queues: Dict[str, Deque[Any]] = defaultdict(lambda: deque(maxlen=maxlen))

    def publish(self, topic: str, item: Any):
        self.queues[topic].append(item)

    def consume(self, topic: str, max_items:int=100) -> List[Any]:
        q = self.queues[topic]
        items = []
        for _ in range(min(max_items, len(q))):
            items.append(q.popleft())
        return items

BUS = InMemoryBus()
