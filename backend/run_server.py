import uvicorn
from main import app

# Script to run the FastAPI weather data API server.
# Run this on the Synology NAS to start the backend service.


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",  # Listen on all interfaces
        port=8000,       # Standard FastAPI port
        reload=True      # Enable auto-reload until deployment
    )