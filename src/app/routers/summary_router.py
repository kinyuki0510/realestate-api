from fastapi import APIRouter, Depends

from ..dependencies.auth import get_current_user
from ..schemas.summary import SummaryRequest, SummaryResponse
from ..schemas.user import UserResponse
from ..usecases.summary_usecase import SummaryUsecase, get_summary_usecase

router = APIRouter()


@router.post("/summary")
async def summary(
    request: SummaryRequest,
    current_user: UserResponse = Depends(get_current_user),
    summary_usecase: SummaryUsecase = Depends(get_summary_usecase),
) -> SummaryResponse:
    return summary_usecase.summarize(request)
