import logging
from fastapi import FastAPI
from app.configuration import settings
from app.logging_configuration import logging_setup
from app.Apiroute.routes import router
from fastapi.middleware.cors import CORSMiddleware

logging_setup()

logger=logging.getLogger(__name__)

app=FastAPI(
    title=settings.app_name,
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router
)

@app.get("/health")
async def health():
    logger.info("Health check requested")
    return {
        "status":"healty",
        "service":settings.app_name

    }

@app.on_event("startup")
async def startup():
    logger.info("================")
    logger.info("AI Research Assistant starting")
    logger.info(
        "======================"
    )
@app.on_event("shutdown")
async def shutdown():

    logger.info(
        "AI Research Assistant shutting down"
    )