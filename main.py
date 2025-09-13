from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import dashboard

app = FastAPI()

# CORS (allow frontend to call API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI with Firebase is working!"}
# Register routes
app.include_router(dashboard.router)

import uvicorn
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)

