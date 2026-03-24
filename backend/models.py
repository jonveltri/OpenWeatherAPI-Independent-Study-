# Defines the data structure for API responses

from pydantic import BaseModel
from typing import Optional
import datetime

class WeatherData(BaseModel):
    id: Optional[int] = None
    city: str   # Required
    temperature: Optional[float] = None
    humidity: Optional[int] = None
    wind_speed: Optional[float] = None
    description: Optional[str] = None
    timestamp: str  # required

class WeatherResponse(BaseModel):    # What the API sends back
    data: list[WeatherData]          # List of WeatherData objects
    count: int                       # Number Of records