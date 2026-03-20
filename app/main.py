from fastapi import FastAPI
from app.routers.predictRouter import router as PredictRouter

app = FastAPI(title = "Glaucoma Detection API", description = "API for detecting glaucoma from eye images")

app.include_router(PredictRouter)
