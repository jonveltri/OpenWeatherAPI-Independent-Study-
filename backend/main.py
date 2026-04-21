from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import sys
import os

# Add the current directory to Python path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Imports functions from database.py to query the DB
from database import get_latest_weather, get_weather_history, get_weather_by_city, init_db
from models import WeatherResponse

init_db()

# Creates FastAPI app with some info
app = FastAPI(
    title = "Weather Data API",
    description = "API for weather data collection and visualization system",
    version = "1.0.0"
)

# Allows the frontend to make requests to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoints

# Get the latest data from all cities
@app.get("/weather/latest", response_model=WeatherResponse)
async def get_latest():
    try:
        data = get_latest_weather()
        return WeatherResponse(data=data, count=len(data))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

# Get historical weather data
@app.get("/weather/history", response_model=WeatherResponse)
async def get_history(
    city: Optional[str] = Query(None, description="Filter by city name")
):
    try:
        data = get_weather_history(city=city)
        return WeatherResponse(data=data, count=len(data))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/weather/city/{city}", response_model=WeatherResponse)
async def get_city_weather(city: str):
    try:
        data = get_weather_by_city(city)
        if not data:
            raise HTTPException(status_code=404, detail=f"No weather data found for city: {city}")
        return WeatherResponse(data=data, count=len(data))
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "weather-api"}