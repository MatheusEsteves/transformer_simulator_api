from typing import Set
from fastapi import WebSocket
import asyncio
import json

class WebSocketManager:
    def __init__(self):
        self.active: Set[WebSocket] = set()
        self.lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        async with self.lock:
            self.active.add(websocket)

    async def disconnect(self, websocket: WebSocket):
        async with self.lock:
            if websocket in self.active:
                self.active.remove(websocket)

    async def broadcast(self, message: dict):
        data = json.dumps(message)
        async with self.lock:
            websockets = list(self.active)
        coros = []
        for ws in websockets:
            coros.append(self._safe_send(ws, data))
        if coros:
            await asyncio.gather(*coros, return_exceptions=True)

    async def _safe_send(self, websocket: WebSocket, data: str):
        try:
            await websocket.send_text(data)
        except Exception:
            await self.disconnect(websocket)
