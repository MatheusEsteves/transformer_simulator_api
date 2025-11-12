
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from api import routes, ws
from infra.ws_manager import WebSocketManager
from services.kafka_service import KafkaForwarder
import asyncio
import uvicorn

KAFKA_TOPIC = "SIMPLE_TRANSFORMER_TOPIC"
KAFKA_BOOTSTRAP = "localhost:9092"

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    ws_manager = WebSocketManager()
    app.state.ws_manager = ws_manager

    kafka = KafkaForwarder(topic=KAFKA_TOPIC, bootstrap=KAFKA_BOOTSTRAP)
    app.state.kafka = kafka

    async def forward_to_ws(message):
        # message is a dict -> forward as JSON string to all websockets
        await app.state.ws_manager.broadcast(message)

    # start kafka consumer in background
    app.state.kafka_task = asyncio.create_task(kafka.start(forward_to_ws))

    yield

    # shutdown
    try:
        await app.state.kafka.stop()
    except Exception:
        pass
    try:
        app.state.kafka_task.cancel()
    except Exception:
        pass

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router, prefix="/api")
app.include_router(ws.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
