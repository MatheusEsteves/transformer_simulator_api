from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import routes, ws
from infra.ws_manager import WebSocketManager
from services.kafka_service import KafkaForwarder
import asyncio

app = FastAPI(title="Simple Transformer Trainer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router, prefix="/api")
app.include_router(ws.router)

@app.on_event("startup")
async def startup_event():
    ws_manager = WebSocketManager()
    app.state.ws_manager = ws_manager

    kafka_forwarder = KafkaForwarder(topic="SIMPLE_TRANSFORMER_TOPIC", bootstrap="localhost:9092")
    app.state.kafka_forwarder = kafka_forwarder

    loop = asyncio.get_event_loop()

    async def forward_loop():
        try:
            await kafka_forwarder.start(ws_manager.broadcast)
        except asyncio.CancelledError:
            pass
        except Exception as e:
            print('Kafka forwarder stopped with error:', e)

    app.state.kafka_task = loop.create_task(forward_loop())

@app.on_event("shutdown")
async def shutdown_event():
    kafka_forwarder = getattr(app.state, 'kafka_forwarder', None)
    if kafka_forwarder:
        await kafka_forwarder.stop()
    task = getattr(app.state, 'kafka_task', None)
    if task:
        task.cancel()
