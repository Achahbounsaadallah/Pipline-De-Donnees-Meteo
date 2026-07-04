import psycopg2
from api_request import fetch_data

def connect_to_db():
    print("Connection to postgres db ")
    try:
        con = psycopg2.connect(
            host="db",
            port=5432,
            dbname="db_weather_data",
            user="postgres",
            password="saad123"
        )
        return con
    except psycopg2.Error as e:
        print(f"Database connection failed : {e}")
        raise

def create_table(con):
    print("Creating table if not exist")
    try:
        cursor = con.cursor()
        cursor.execute("""
        CREATE SCHEMA IF NOT EXISTS dev;
        CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
            id SERIAL PRIMARY KEY,
            city TEXT,
            temperature FLOAT,
            weather_description TEXT,
            wind_speed FLOAT,
            time TIMESTAMP,
            inserted_at TIMESTAMP DEFAULT NOW(),
            utc_offset TEXT
        );
        """)
        con.commit()
        print("Table create successfully")
    except psycopg2.Error as e:
        print(f"Table creation failed: {e}")
        raise



def insert_data(con, data):
    print("Inserting weather data into the database")
    try:
        weather = data["current"]
        location = data["location"]
        cursor = con.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data(
                city,
                temperature,
                weather_description,
                wind_speed,
                time,
                inserted_at,
                utc_offset
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
        """,(
            location['name'],
            weather['temperature'],
            weather['weather_descriptions'][0],
            weather['wind_speed'],
            location['localtime'],
            location['utc_offset']
        ))
        con.commit()
        print("Data inserted successfully")
    except psycopg2.Error as e:
        print(f"Data insertion failed: {e}")
        raise

def main():
    try:
        conn = connect_to_db()
        create_table(conn)
        insert_data(conn, fetch_data())
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")

