from fastapi import FastAPI

from metro_ai_assistant.api.router import api_router

app = FastAPI(
    title="智慧车站智能运维 AI 助手",
    description="用于学习企业级 AI 应用开发的工程 PoC。",
    version="0.1.0",
)

app.include_router(
    api_router,
    prefix="/api/v1",
)