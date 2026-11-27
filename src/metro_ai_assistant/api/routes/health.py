from fastapi import APIRouter

router = APIRouter(tags=["Health"])

@router.get(
    "/health",
    summary="健康检查",
    description="检查后端 API 服务是否正常运行。",
)
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "metro-ai-assistant",
        "version": "0.1.0",
    }