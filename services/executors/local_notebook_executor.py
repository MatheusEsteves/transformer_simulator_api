
import papermill as pm
from pathlib import Path
import asyncio
from .base_executor import NotebookExecutor

class LocalNotebookExecutor(NotebookExecutor):
    def __init__(self, notebooks_dir=None):
        project_root = Path(__file__).resolve().parents[2]
        if notebooks_dir:
            self.notebooks_dir = Path(notebooks_dir)
        else:
            self.notebooks_dir = project_root

    async def run_notebook(self, job_id: str, parameters: dict = None):
        notebook = self.notebooks_dir / "Simple_Transformer.ipynb"
        output_notebook = self.notebooks_dir / f"notebook_outputs/{job_id}_output.ipynb"
        params = parameters or {}
        # keep defaults in the notebook as fallback via papermill parameters
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(
            None,
            lambda: pm.execute_notebook(
                str(notebook),
                str(output_notebook),
                parameters=params
            )
        )
        return {
            "status": "completed",
            "job_id": job_id,
            "output": str(output_notebook)
        }
