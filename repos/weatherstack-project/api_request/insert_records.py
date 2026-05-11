import psycopg2
from api_request import fetch_data

def connect_db():
    print("Connecting to the PSQL database")
    try:
        conn = psycopg2.connect(
            host="db",
            database="db",
            port=5432,
            user="db_user",
            password="db_password"
        )
        return conn
    except psycopg2.Error as e:
        print(f"An error occurred while connecting to the database: {e}")
        raise

def create_table(conn):
    print("Creating table if it doesn't exist")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;    
            CREATE TABLE IF NOT EXISTS dev.weather_data (
                id SERIAL PRIMARY KEY,
                country VARCHAR(255),
                city VARCHAR(255),
                weather_description VARCHAR(255),
                temperature FLOAT,
                humidity FLOAT,
                wind_speed FLOAT,
                time TIMESTAMP,
                inserted_at TIMESTAMP DEFAULT NOW(),
                utc_offset VARCHAR(10)
            );
        """)
        conn.commit()
        print("Table created successfully")
    except psycopg2.Error as e:
        print(f"An error occurred while creating the table: {e}")
        raise

def insert_data(conn, data):
    print("Inserting data into the database")
    try:
        cursor = conn.cursor()
        weather = data['current']
        location = data['location']
        cursor.execute("""
            INSERT INTO dev.weather_data (
                country,
                city,
                weather_description,
                temperature,
                humidity,
                wind_speed,
                time,
                inserted_at,
                utc_offset
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, NOW(), %s)
        """, (location['country'],
              location['name'],
              weather['weather_descriptions'][0],
              weather['temperature'],
              weather['humidity'],
              weather['wind_speed'],
              location['localtime'],
              location['utc_offset'])
        )
        conn.commit()
        print("Data inserted successfully")
    except psycopg2.Error as e:
        print(f"An error occurred while inserting data: {e}")
        raise

def main():
    try:
        conn = connect_db()
        create_table(conn)
        insert_data(conn, fetch_data())
    except Exception as e:
        print(f"An error occurred: {e}")
        raise
    finally:
        if 'conn' in locals():
            conn.close()
            print("Database connection closed")

if __name__ == "__main__":
    main()