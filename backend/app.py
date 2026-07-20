from fastapi import FastAPI

app = FastAPI(
    title="Fresh AI",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Fresh AI",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "server": "Online",
        "database": "Coming Soon",
        "mt5": "Coming Soon",
        "ai_engine": "Coming Soon"
    }