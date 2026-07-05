import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings, setup_logging
from app.api.endpoints import router as api_router

# Configure logging
setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    description="Adaptive Interview & Learning Coach backend powered by Google ADK.",
    version="1.0.0",
    docs_url="/docs" if settings.ENV != "production" else None,
    redoc_url="/redoc" if settings.ENV != "production" else None,
)

# Enable CORS for local development and production web integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this to allowed domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Router
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": f"Welcome to the {settings.APP_NAME}!",
        "docs_url": "/docs" if settings.ENV != "production" else "disabled"
    }

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
