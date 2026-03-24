import requests
import sqlite3
import os
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime

# Safely load API key
load_dotenv(Path(__file__).parent / ".env")
API_key = os.environ.get('API_key')

if not API_key:
    raise ValueError("API_KEY not found in .env file")

# Path to the SQLite database (relative to this script's location)
DATABASE_PATH = Path(__file__).parent.parent / "database" / "weather_data.db"

# Set array of towns to search through
towns = ["Toms River", "West Long Branch"]

conn = sqlite3.connect(DATABASE_PATH)
cursor = conn.cursor()
inserted = 0

# Iterate through all the towns and make sure they are valid, then query
for town in towns:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={town}&APPID={API_key}&units=imperial"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for {town}: {e}")
        continue

    # DB Query
    cursor.execute('''
        INSERT INTO weather_data (city, temperature, humidity, wind_speed, description, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        data['name'],
        data['main']['temp'],
        data['main']['humidity'],
        data['wind']['speed'],
        data['weather'][0]['description'],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    inserted += 1
    print(f"Inserted weather data for {data['name']}")

# Close Connection 
conn.commit()
conn.close()

print(f"Done! Inserted {inserted} record(s).")
