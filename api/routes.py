
from fastapi import APIRouter, Body
from services.trainer_service import TrainerService

router = APIRouter()
trainer_service = TrainerService()

@router.post("/train")
async def start_training(payload: dict = Body(...)):
    # payload contains training parameters from frontend
    job_id = await trainer_service.start_training(payload)
    return {"job_id": job_id, "message": "Notebook training started"}
