import sqlite3
from pathlib import Path

# Database setup
DATABASE_PATH = Path(__file__).parent / "weather_data.db"

def create_database():
    # Connect to Database
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Create weather_data table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            temperature REAL,
            humidity INTEGER,
            wind_speed REAL,
            description TEXT,
            timestamp TEXT NOT NULL
        )
    ''')

    # Close connect
    conn.commit()
    conn.close()

    print(f"Database created at {DATABASE_PATH}")

if __name__ == "__main__":
    create_database()