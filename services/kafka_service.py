from aiokafka import AIOKafkaConsumer
import json
import asyncio

class KafkaForwarder:
    def __init__(self, topic: str, bootstrap: str = "localhost:9092", group_id: str = "tf_ws_forwarder"):
        self.topic = topic
        self.bootstrap = bootstrap
        self.group_id = group_id
        self._consumer = None
        self._running = False

    async def start(self, on_message):
        self._consumer = AIOKafkaConsumer(
            self.topic,
            bootstrap_servers=self.bootstrap,
            group_id=self.group_id,
            auto_offset_reset="earliest",
            enable_auto_commit=True,
            value_deserializer=lambda x: json.loads(x.decode("utf-8")),
        )
        await self._consumer.start()
        self._running = True
        try:
            async for msg in self._consumer:
                value = msg.value
                print (f"Message : {value}")
                if not isinstance(value, dict):
                    continue
                if ("step" not in value) or ("loss" not in value) or ("attention_weights" not in value):
                    continue
                try:
                    await on_message(value)
                except Exception:
                    continue
        finally:
            await self._consumer.stop()

    async def stop(self):
        self._running = False
        if self._consumer:
            await self._consumer.stop()
