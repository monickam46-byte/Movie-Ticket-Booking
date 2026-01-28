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


sql = "INSERT INTO bookings (user_id, movie_id, seats) VALUES (%s,%s,%s)"
cursor.execute(sql, (1, 1, 2))
conn.commit()
sql = "UPDATE movies SET available_seats = available_seats - 2 WHERE movie_id = 1"
cursor.execute(sql)
conn.commit()
sql = """
SELECT b.booking_id, m.title, b.seats
FROM bookings b
JOIN movies m ON b.movie_id = m.movie_id
WHERE b.user_id = 1
"""
cursor.execute(sql)

for row in cursor.fetchall():
    print(row)





