from fastapi import FastAPI

app = FastAPI(title="Ads AI Dashboard API")


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    """Basic health check endpoint for monitoring."""
    return {"status": "ok"}
