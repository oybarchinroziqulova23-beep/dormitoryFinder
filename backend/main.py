from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from database import create_tables
from routers import dormitories, users

app = FastAPI(title="Dormitory Finder API")

# CORS — React bilan ishlash uchun
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routerlar
app.include_router(dormitories.router)
app.include_router(users.router)

# Uploads papka
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.on_event("startup")
async def startup():
    await create_tables()

@app.get("/")
async def root():
    return {"message": "Dormitory Finder API ishlayapti!"}