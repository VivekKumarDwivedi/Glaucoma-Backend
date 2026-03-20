from fastapi import FastAPI
from app.routes.predict import router as PredictRouter

app = FastAPI(title = "Glaucoma Detection API", description = "API for detecting glaucoma from eye images")

app.include_router(PredictRouter)
