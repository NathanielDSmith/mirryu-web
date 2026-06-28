from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app.db import get_engine, Base
from app.auth.router import router as auth_router
from app.skills.router import router as skills_router
from app.certifications.router import router as certs_router
from app.profile.router import router as profile_router

load_dotenv()

Base.metadata.create_all(bind=get_engine())

app = FastAPI(title="Mirryu API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(skills_router)
app.include_router(certs_router)
app.include_router(profile_router)


@app.get("/health")
def health():
    return {"status": "ok"}
