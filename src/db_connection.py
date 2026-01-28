import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="rootroot",
        database="movie_booking_db"
    )
from db_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

sql = "INSERT INTO movies (title, genre, show_time, available_seats) VALUES (%s,%s,%s,%s)"
values = ("Avatar", "Sci-Fi", "6 PM", 100)

print("Movie Added Successfully")
cursor.execute("SELECT * FROM movies")
movies = cursor.fetchall()

for m in movies:
    print(m)




