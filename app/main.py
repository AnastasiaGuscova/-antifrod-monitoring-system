from fastapi import FastAPI

app = FastAPI(
    title="Anti-Fraud Monitoring System",
    description="Backend API for bank transaction fraud monitoring",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Anti-Fraud Monitoring System API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }
