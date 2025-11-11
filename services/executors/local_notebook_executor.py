import papermill as pm
from pathlib import Path
import asyncio
from .base_executor import NotebookExecutor


class LocalNotebookExecutor(NotebookExecutor):
    def __init__(self, notebooks_dir=None):
        # Caminho da raiz do projeto (um nível acima de 'app')
        project_root = Path(__file__).resolve().parents[2]

        # Diretório de notebooks: raiz do projeto por padrão
        if notebooks_dir:
            self.notebooks_dir = Path(notebooks_dir)
        else:
            self.notebooks_dir = project_root

        # Diretório de saída para notebooks executados
        self.output_dir = project_root / "notebook_outputs"
        self.output_dir.mkdir(parents=True, exist_ok=True)

    async def run_notebook(self, job_id: str):
        # Caminho do notebook na raiz do projeto
        notebook = self.notebooks_dir / "Simple_Transformer.ipynb"

        # Caminho de saída do notebook processado
        output_notebook = self.output_dir / f"{job_id}_output.ipynb"

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(
            None,
            lambda: pm.execute_notebook(
                str(notebook),
                str(output_notebook),
                parameters={}  # nenhum parâmetro por enquanto
            )
        )

        return {
            "status": "completed",
            "job_id": job_id,
            "output": str(output_notebook)
        }