# ingestion/websocket_client.py

import asyncio
import json
import logging
import websockets

from config.settings import AppConfig
from ingestion.tick_normalizer import normalize_trade_message


logger = logging.getLogger(__name__)


class BinanceWebSocketClient:
    """
    Async Binance Futures WebSocket client for trade data ingestion.
    """

    def __init__(self, symbols, store):
        """
        :param symbols: list[str] - trading symbols (lowercase)
        :param store: InMemoryStore instance
        """
        self.symbols = symbols
        self.store = store
        self._tasks = []
        self._running = False

    async def _connect_symbol(self, symbol: str):
        """
        Connects to a single symbol trade stream and ingests ticks.
        Auto-reconnects on failure.
        """
        url = f"{AppConfig.BINANCE_WS_BASE_URL}/{symbol}@trade"

        while self._running:
            try:
                async with websockets.connect(url, ping_interval=20) as ws:
                    logger.info(f"Connected to Binance WS: {symbol}")

                    async for message in ws:
                        data = json.loads(message)

                        # # Binance trade event
                        # if data.get("e") != "trade":
                        #     continue

                        tick = normalize_trade_message(data)
                        if tick:
                            self.store.add_tick(tick)

            except asyncio.CancelledError:
                logger.info(f"WebSocket task cancelled: {symbol}")
                break

            except Exception as e:
                logger.warning(
                    f"WebSocket error for {symbol}: {e}. Reconnecting..."
                )
                await asyncio.sleep(2)

    async def start(self):
        """
        Starts WebSocket connections for all symbols.
        """
        logger.info("Starting Binance WebSocket client...")
        self._running = True

        self._tasks = [
            asyncio.create_task(self._connect_symbol(symbol))
            for symbol in self.symbols
        ]

        await asyncio.gather(*self._tasks)

    async def stop(self):
        """
        Gracefully stops all WebSocket connections.
        """
        logger.info("Stopping Binance WebSocket client...")
        self._running = False

        for task in self._tasks:
            task.cancel()

        await asyncio.gather(*self._tasks, return_exceptions=True)
