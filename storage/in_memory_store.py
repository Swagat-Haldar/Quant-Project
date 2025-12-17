# # storage/in_memory_store.py

# import threading
# import pandas as pd
# from collections import defaultdict, deque


# class InMemoryStore:
#     """
#     Thread-safe in-memory store for tick data.
#     """

#     def __init__(self, max_ticks: int = 100_000):
#         self.max_ticks = max_ticks
#         self._lock = threading.Lock()

#         # symbol -> deque of ticks
#         self._ticks = defaultdict(
#             lambda: deque(maxlen=self.max_ticks)
#         )

#     def add_tick(self, tick: dict):
        
#         """
#         Add a single tick to the store.

#         Expected tick format:
#         {
#             "timestamp": datetime,
#             "symbol": str,
#             "price": float,
#             "qty": float
#         }
#         """
#         with self._lock:
#             self._ticks[tick["symbol"]].append(tick)
#         print(f"Tick received: {tick['symbol']} {tick['price']}")

#     def get_ticks(self, symbol: str) -> pd.DataFrame:
#         """
#         Returns ticks for a symbol as a pandas DataFrame.
#         """
#         with self._lock:
#             data = list(self._ticks.get(symbol, []))

#         if not data:
#             return pd.DataFrame()

#         df = pd.DataFrame(data)
#         df.set_index("timestamp", inplace=True)
#         df.sort_index(inplace=True)
#         return df

#     def get_available_symbols(self):
#         """
#         Returns list of symbols currently in memory.
#         """
#         with self._lock:
#             return list(self._ticks.keys())

#     def get_tick_count(self, symbol: str) -> int:
#         """
#         Returns number of ticks stored for a symbol.
#         """
#         with self._lock:
#             return len(self._ticks.get(symbol, []))








# storage/in_memory_store.py

import threading
import pandas as pd
from collections import defaultdict, deque


class InMemoryStore:
    """
    Thread-safe in-memory store for tick data.
    """

    def __init__(self, max_ticks: int = 100_000):
        self.max_ticks = max_ticks
        self._lock = threading.Lock()

        # symbol (lowercase) -> deque of ticks
        self._ticks = defaultdict(
            lambda: deque(maxlen=self.max_ticks)
        )

    def add_tick(self, tick: dict):
        """
        Add a single tick to the store.
        """
        symbol = tick["symbol"].lower()  # 🔴 enforce normalization

        with self._lock:
            self._ticks[symbol].append(tick)

        # TEMP DEBUG (can remove later)
        print(f"Tick stored: {symbol} {tick['price']}")

    def get_ticks(self, symbol: str) -> pd.DataFrame:
        """
        Returns ticks for a symbol as a pandas DataFrame.
        """
        symbol = symbol.lower()  # 🔴 enforce normalization

        with self._lock:
            data = list(self._ticks.get(symbol, []))

        if not data:
            return pd.DataFrame()

        df = pd.DataFrame(data)
        df.set_index("timestamp", inplace=True)
        df.sort_index(inplace=True)
        return df

    def get_available_symbols(self):
        """
        Returns list of symbols currently in memory.
        """
        with self._lock:
            return list(self._ticks.keys())

    def get_tick_count(self, symbol: str) -> int:
        """
        Returns number of ticks stored for a symbol.
        """
        symbol = symbol.lower()  # 🔴 enforce normalization

        with self._lock:
            return len(self._ticks.get(symbol, []))
