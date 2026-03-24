# Weather Data System

This is my independent study project. It collects weather data from OpenWeatherMap and displays it on a dashboard.

## How it works

- A Raspberry Pi fetches weather data every hour and stores it in a SQLite database
- A FastAPI backend serves that data through an API
- A frontend dashboard shows the data with charts

## How to run

1. Set up the virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Create the database:
   ```bash
   python database/create_schema.py
   ```

3. Start the backend:
   ```bash
   cd backend
   python run_server.py
   ```

## API Endpoints

- `GET /weather/latest` - latest weather for all cities
- `GET /weather/history` - all historical data (optional `?city=` filter)
- `GET /weather/city/{city}` - data for a specific city

## What's done

- Database schema
- FastAPI backend
- Data collection script

## What's left

- Frontend dashboard
- Deployment to NAS + Raspberry Pi
