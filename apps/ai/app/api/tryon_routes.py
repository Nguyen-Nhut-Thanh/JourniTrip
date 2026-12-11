from fastapi import APIRouter, Depends

from app.core.internal import require_service_token
from app.modules.virtual_tryon.jobs import tryon_jobs
from app.modules.virtual_tryon.schemas import TryOnGenerateRequest, TryOnJobResponse

router = APIRouter(prefix="/try-on", tags=["Virtual Try-On AI"], dependencies=[Depends(require_service_token)])


@router.post('/jobs', status_code=202, response_model=TryOnJobResponse)
async def create_tryon_job(request: TryOnGenerateRequest) -> TryOnJobResponse:
    return tryon_jobs.create(request)


@router.get('/jobs/{job_id}', response_model=TryOnJobResponse)
async def get_tryon_job(job_id: str) -> TryOnJobResponse:
    return tryon_jobs.get(job_id)
