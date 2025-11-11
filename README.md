Backend FastAPI for Transformer Trainer (local notebook execution + Kafka consumer -> WebSocket)

- Start FastAPI: `uvicorn app.main:app --reload --port 8000`
- Requires local Kafka on localhost:9092 and the topic SIMPLE_TRANSFORMER_TOPIC
- The notebook to execute should be placed in a `notebooks/` directory at project root and named `Simple_Transformer.ipynb`
