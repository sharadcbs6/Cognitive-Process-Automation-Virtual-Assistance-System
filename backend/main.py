from fastapi import FastAPI

app = FastAPI(
    title="Cognitive Process Automation API",
    description="Employee Support Automation Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Cognitive Process Automation Platform"
    }
@app.get("/health")
def health_check():
    return {
        "status":"healthy",
        "application":"Cognitive Process Automation"
    }