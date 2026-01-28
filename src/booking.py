from admin import Movie

class Booking:
    bookings = []
    booking_id_counter = 1

    def book_ticket(self, user_id, movie_id, seats):
        for movie in Movie.movies:
            if movie["movie_id"] == movie_id:

                if movie["available_seats"] < seats:
                    print(" Not enough seats available")
                    return

                booking = {
                    "booking_id": Booking.booking_id_counter,
                    "user_id": user_id,
                    "movie_id": movie_id,
                    "seats": seats
                }

                Booking.bookings.append(booking)
                Booking.booking_id_counter += 1
                movie["available_seats"] -= seats

                print("✅ Ticket booked successfully")
                return

        print(" Movie not found")

    def cancel_booking(self, booking_id):
        for booking in Booking.bookings:
            if booking["booking_id"] == booking_id:
                movie_id = booking["movie_id"]
                seats = booking["seats"]

                for movie in Movie.movies:
                    if movie["movie_id"] == movie_id:
                        movie["available_seats"] += seats

                Booking.bookings.remove(booking)
                print("✅ Booking cancelled successfully")
                return

        print(" Booking not found")

    def view_user_bookings(self, user_id):
        user_bookings = []
        for booking in Booking.bookings:
            if booking["user_id"] == user_id:
                user_bookings.append(booking)
        return user_bookings
