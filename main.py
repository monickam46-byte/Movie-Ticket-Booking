from src.admin import Movie
from src.user import User
from src.booking import Booking

movie_obj = Movie()
user_obj = User()
booking_obj = Booking()

current_user = None

while True:
    print("\n Movie Ticket Booking System")
    print("1. Register User")
    print("2. View Movies")
    print("3. Book Ticket")
    print("4. Cancel Booking")
    print("5. View My Bookings")
    print("6. Admin: Add Movie")
    print("7. Admin: Update Movie")
    print("8. Admin: Delete Movie")
    print("9. Exit")

    choice = input("Enter your choice: ")

    # Register User
    if choice == "1":
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        user_obj.register_user(name, email)
        current_user = user_obj.get_user_by_email(email)

    # View Movies
    elif choice == "2":
        movies = movie_obj.get_all_movies()
        if not movies:
            print(" No movies available")
        else:
            print("\nAvailable Movies:")
            for m in movies:
                print(f"ID: {m['movie_id']} | {m['title']} | {m['genre']} | {m['show_time']} | Seats: {m['available_seats']}")

    # Book Ticket
    elif choice == "3":
        if not current_user:
            print(" Please register/login first")
            continue

        try:
            movie_id = int(input("Enter movie ID: "))
            seats = int(input("Enter number of seats: "))
            booking_obj.book_ticket(current_user["user_id"], movie_id, seats)
        except ValueError:
            print(" Please enter valid numbers")

    # Cancel Booking
    elif choice == "4":
        try:
            booking_id = int(input("Enter booking ID: "))
            booking_obj.cancel_booking(booking_id)
        except ValueError:
            print(" Please enter a valid booking ID")

    # View My Bookings
    elif choice == "5":
        if not current_user:
            print(" Please login first")
            continue

        bookings = booking_obj.view_user_bookings(current_user["user_id"])

        if not bookings:
            print(" No bookings found")
        else:
            print("\nYour Bookings:")
            for b in bookings:
                print(f"Booking ID: {b['booking_id']} | Movie ID: {b['movie_id']} | Seats: {b['seats']}")

    # Admin: Add Movie
    elif choice == "6":
        title = input("Enter movie title: ")
        genre = input("Enter genre: ")
        show_time = input("Enter show time: ")
        try:
            seats = int(input("Enter total seats: "))
            movie_obj.add_movie(title, genre, show_time, seats)
        except ValueError:
            print(" Seats must be a number")

    # Admin: Update Movie
    elif choice == "7":
        try:
            movie_id = int(input("Enter movie ID: "))
            show_time = input("Enter new show time: ")
            seats = int(input("Enter new seat count: "))
            movie_obj.update_movie(movie_id, show_time, seats)
        except ValueError:
            print(" Please enter valid numbers")

    # Admin: Delete Movie
    elif choice == "8":
        try:
            movie_id = int(input("Enter movie ID: "))
            movie_obj.delete_movie(movie_id)
        except ValueError:
            print(" Please enter valid movie ID")

    # Exit
    elif choice == "9":
        print(" Thank you for using Movie Ticket Booking System")
        break

    else:
        print(" Invalid choice. Try again.")
