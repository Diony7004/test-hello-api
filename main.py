"""
test-hello-api - Microservicio de prueba para validar el deploy en Easypanel.
FastAPI + Uvicorn, autenticacion con X-API-Key header.
"""

from fastapi import FastAPI, Depends, HTTPException, Header
from datetime import datetime
import os

app = FastAPI(
    title="Hello API",
    description="Microservicio de prueba para Easypanel deploy skill",
    version="1.0.0"
)

API_KEY = os.environ.get("API_KEY", "test-key-123")
PORT = int(os.environ.get("PORT", "8000"))


def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API key")


@app.get("/health")
def health():
    """Health check - sin autenticacion."""
    return {"status": "ok", "service": "test-hello-api", "timestamp": datetime.utcnow().isoformat()}


@app.get("/hello", dependencies=[Depends(verify_api_key)])
def hello(name: str = "World"):
    """Endpoint de prueba con autenticacion."""
    return {
        "message": f"Hello, {name}!",
        "from": "test-hello-api on Easypanel",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/info", dependencies=[Depends(verify_api_key)])
def info():
    """Retorna info del servicio y variables de entorno (no sensibles)."""
    return {
        "service": "test-hello-api",
        "port": PORT,
        "python_version": os.popen("python --version").read().strip(),
        "env_vars_set": {
            "API_KEY": "***" if API_KEY != "test-key-123" else "(default)",
            "PORT": str(PORT),
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=PORT)
