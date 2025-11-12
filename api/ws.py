
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from infra.ws_manager import WebSocketManager
from fastapi import Request

router = APIRouter()

@router.websocket("/ws/metrics")
async def metrics_ws(websocket: WebSocket):
    ws_manager: WebSocketManager = websocket.app.state.ws_manager
    await ws_manager.connect(websocket)
    try:
        while True:
            # keep connection alive; ignore incoming messages
            await websocket.receive_text()
    except WebSocketDisconnect:
        await ws_manager.disconnect(websocket)
    except Exception:
        await ws_manager.disconnect(websocket)
