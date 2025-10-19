from fastapi import FastAPI

app = FastAPI(title="Ads AI Dashboard API")


@app.get("/", tags=["health"])
async def root() -> dict[str, str]:
    """Simple health check endpoint."""
    return {"message": "Hello World"}
