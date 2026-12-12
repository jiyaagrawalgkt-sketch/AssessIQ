from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="AssessIQ API",
    description="A Secure Online Assessment Platform for Campus Placements",
    version="1.0.0"
)


# Welcome route
@app.get("/")
def home():
    return {
        "message": "Welcome to AssessIQ!",
        "status": "Backend is running successfully"
    }


# Health check route
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AssessIQ"
    }
