import pytest
from services.trainer_service import TrainerService
from unittest.mock import AsyncMock

@pytest.mark.asyncio
async def test_start_training_creates_job(monkeypatch):
    mock_executor = AsyncMock()
    svc = TrainerService(executor=mock_executor)
    job_id = await svc.start_training()
    assert job_id is not None
    # allow background task to run briefly (it will call executor.run_notebook)
    await AsyncMock().sleep(0.01)
