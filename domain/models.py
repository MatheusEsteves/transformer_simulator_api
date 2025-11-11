from pydantic import BaseModel

class TrainingRequest(BaseModel):
    model_name: str = "simple-transformer"
    hidden_size: int = 128
    num_layers: int = 2
    learning_rate: float = 0.001
    epochs: int = 5

class Metric(BaseModel):
    step: int
    loss: float
    attention_weights: list
