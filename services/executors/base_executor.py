from abc import ABC, abstractmethod

class NotebookExecutor(ABC):
    @abstractmethod
    async def run_notebook(self, job_id: str):
        pass
