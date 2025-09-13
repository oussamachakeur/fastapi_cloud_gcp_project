# routers/dashboard.py
from fastapi import APIRouter , HTTPException
from firebase_admin import firestore
from .firebase_init import init_firebase_app ,db

router = APIRouter()
# ensure firebase initialized (no-op if already initialized)
init_firebase_app()



@router.post("/add")
async def add_data():
    doc_ref = db.collection("products_data").document()
    doc_ref.set({
        "product_id": "P1001",
        "longitude": 101.6869,
        "latitude": 3.1390,
        "temperature": 28.5,
        "humidity": 70
    })
    return {"message": "Data inserted successfully"}

@router.get("/dashboard")
async def get_dashboard():
    docs = db.collection("products_data").stream()
    data = []
    for doc in docs:
        record = doc.to_dict()
        record["id"] = doc.id
        data.append(record)
    return {"products": data}




@router.get("/dashboard/{product_id}")
async def get_product(product_id: str):
    docs = db.collection("products_data").where("product_id", "==", product_id).stream()
    data = [doc.to_dict() for doc in docs]
    return {"product_data": data}




@router.get("/stats")
async def get_stats():
    try:
        products_ref = db.collection("products").stream()
        products = []
        
        temps = []
        humidity_values = []
        anomalies = []

        for doc in products_ref:
            data = doc.to_dict()
            product_id = data.get("product_id")
            name = data.get("name")
            temp = data.get("temperature")
            humidity = data.get("humidity")

            # Collect values
            if temp is not None:
                temps.append(temp)
                if temp < 200:  # anomaly condition
                    anomalies.append({"product_id": product_id, "name": name, "temperature": temp})
            
            if humidity is not None:
                humidity_values.append(humidity)

            products.append({"product_id": product_id, "name": name})

        # Compute averages
        avg_temp = sum(temps) / len(temps) if temps else None
        avg_humidity = sum(humidity_values) / len(humidity_values) if humidity_values else None

        return {
            "average_temperature": avg_temp,
            "average_humidity": avg_humidity,
            "products": products,
            "anomalies": anomalies
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    
@router.get("/firebase/test")
async def firebase_test():
    db = firestore.client()
    # list top-level collections (may be empty)
    cols = [c.id for c in db.collections()]
    # example: create a test doc (optional)
    db.collection("test_collection").document("ping").set({"ping": "ok"})
    return {"collections": cols, "test_write": "ok"}
