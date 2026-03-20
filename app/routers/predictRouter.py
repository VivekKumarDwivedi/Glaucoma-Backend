from fastapi import APIRouter, UploadFile, File 
from app.services.modelService import predict_image
router = APIRouter()

@router.post("/predict")

async def predict(
    fundus: UploadFile = File(...),
    ocT: UploadFile = File(...)
):
    fundus_bytes = await fundus.read()
    ocT_bytes = await ocT.read()
    result = await predict_image(fundus_bytes, ocT_bytes)
    return result