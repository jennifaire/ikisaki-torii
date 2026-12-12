import psycopg
import os
from dotenv import load_dotenv
from pathlib import Path

#load env variables
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

#connect to postgreSQL
connection = psycopg.connect(
    host=os.getenv("PGHOST"),
    port=os.getenv("PGPORT"),
    dbname=os.getenv("PGDATABASE"),
    user=os.getenv("PGUSER"),
    password=os.getenv("PGPASSWORD")
)
print("successfully connected!!")

#create cursor
cursor = connection.cursor()

#retrieve cities
cursor.execute("SELECT * FROM categories;")
cities = cursor.fetchall()
print(cities)

#close connections
cursor.close()
connection.close()