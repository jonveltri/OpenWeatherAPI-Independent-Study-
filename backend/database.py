import sqlite3
from pathlib import Path
from typing import List, Optional
from datetime import datetime
import sys
import os

# Add the current directory to Python path for other imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models import WeatherData

DATABASE_PATH = Path("/mnt/synology/weather_data.db")

def init_db():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS weather_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            temperature REAL,
            humidity REAL,
            wind_speed REAL,
            description TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Get a database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Enable column access by name
    return conn

# Return Latest Weather Data
def get_latest_weather() -> List[WeatherData]:
    conn = get_db_connection()
    cursor = conn.cursor()

    # Get the most recent entry for each city
    cursor.execute('''
        SELECT wd.*
        FROM weather_data wd
        INNER JOIN (
            SELECT city, MAX(timestamp) as max_timestamp
            FROM weather_data
            GROUP BY city
        ) latest ON wd.city = latest.city AND wd.timestamp = latest.max_timestamp
        ORDER BY wd.city
    ''')

    rows = cursor.fetchall()
    conn.close()

    return [WeatherData(**dict(row)) for row in rows]

# Query for historical data (by city optionally)
def get_weather_history(city: Optional[str] = None) -> List[WeatherData]:
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM weather_data"
    params = []

    # If city is given
    if city:
        query += " WHERE city = ?"
        params.append(city)

    query += " ORDER BY timestamp DESC"

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    return [WeatherData(**dict(row)) for row in rows]

# Get weather data for a specific city
def get_weather_by_city(city: str) -> List[WeatherData]:
    return get_weather_history(city=city)

# Insert new weather data (for the data collection file)
def insert_weather_data(data: WeatherData) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO weather_data (city, temperature, humidity, wind_speed, description, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)''', (data.city, data.temperature, data.humidity, data.wind_speed, data.description, data.timestamp))

    weather_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return weather_id