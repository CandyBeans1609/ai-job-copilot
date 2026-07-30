from fastapi import FastAPI

app = FastAPI(
    title="AI Job Copilot",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {"message": "AI Job Copilot API"}


@app.get("/health")
async def health():
    return {"status": "healthy"}