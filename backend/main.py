from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import sensors, irrigation, settings

app = FastAPI(title="Smart Irrigation System API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(sensors.router)
app.include_router(irrigation.router)
app.include_router(settings.router)

@app.get("/")
def home():
    return {"message": "Smart Irrigation Backend Running"}