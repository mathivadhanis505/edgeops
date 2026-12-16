
from fastapi import FastAPI

app = FastAPI(
    title="EdgeOps API",
    description="Self-hosted CI/CD and deployment platform",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "application": "EdgeOps",
        "message": "EdgeOps API is running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


@app.get("/version")
def get_version():
    return {
        "version": app.version,
    }
