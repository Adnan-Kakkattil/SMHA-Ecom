from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.database import engine, Base
from app.routes.auth import router as auth_router

# ── Create tables on startup ────────────────────────────────────────────────
Base.metadata.create_all(bind=engine)

# ── FastAPI Application ─────────────────────────────────────────────────────

app = FastAPI(
    title="SMHA E-Commerce API",
    description="Backend API for the SMHA E-Commerce Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── CORS Middleware ──────────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register Routers ────────────────────────────────────────────────────────

app.include_router(auth_router, prefix="/api/v1")

# ── Static Files & Frontend ─────────────────────────────────────────────────

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"


@app.get("/", include_in_schema=False)
def serve_frontend():
    """Serve the frontend SPA."""
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# ── Health Check ─────────────────────────────────────────────────────────────

@app.get("/health", tags=["Health"])
def health_check():
    """Simple health check endpoint."""
    return {"status": "healthy", "service": "SMHA E-Commerce API"}

