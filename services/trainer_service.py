
import asyncio
from uuid import uuid4
from services.executors.local_notebook_executor import LocalNotebookExecutor

class TrainerService:
    def __init__(self, executor=None):
        self.executor = executor or LocalNotebookExecutor()

    async def start_training(self, params: dict):
        job_id = str(uuid4())
        # run notebook in background with provided params
        asyncio.create_task(self._run_notebook_training(job_id, params))
        return job_id

    async def _run_notebook_training(self, job_id: str, params: dict):
        try:
            result = await self.executor.run_notebook(job_id=job_id, parameters=params)
            print(f"Notebook completed: {result}")
        except Exception as e:
            print(f"Error running notebook {job_id}: {e}")
