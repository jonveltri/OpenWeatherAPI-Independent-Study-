# Backend

This is the FastAPI backend that serves weather data from the SQLite database.

## How to run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Make sure the database exists (run `database/create_schema.py` first)

3. Start the server:
   ```bash
   python run_server.py
   ```

Server runs at `http://localhost:8000`.

## Endpoints

- `GET /weather/latest` - most recent weather for each city
- `GET /weather/history` - all records, can filter with `?city=Toms River`
- `GET /weather/city/{city}` - all records for one city
