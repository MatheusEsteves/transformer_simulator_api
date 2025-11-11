from fastapi import APIRouter
from services.trainer_service import TrainerService

router = APIRouter()
trainer_service = TrainerService()

@router.post("/train")
async def start_training():
    job_id = await trainer_service.start_training()
    return {"job_id": job_id, "message": "Notebook training started"}
