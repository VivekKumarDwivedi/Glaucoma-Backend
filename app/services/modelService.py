from app.utils.preprocessing import preprocess_image
from model.fundus_model import predict_fundus
from model.ocT_model import predict_oct

async def predict_image(fundus_bytes, ocT_bytes):
    fundus_img = preprocess_image(fundus_bytes)
    ocT_img = preprocess_image(ocT_bytes)
    
    #individual predictions
    f_label, f_conf = predict_fundus(fundus_img) 
    o_label, o_conf = predict_oct(ocT_img)
    
   # fusion logic
       
    final_label, final_conf = fuse_predictions(f_label, o_label,f_conf,o_conf)
     
    return{
        "final_prediction": final_label,
        "confidence": final_conf,
        "fundus_result": {
            "label": f_label,
            "confidence": f_conf
        },
        "oct_result": {
            "label": o_label,
            "confidence": o_conf
        }
    }