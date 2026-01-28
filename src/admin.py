class Movie:
    movies = []
    movie_id_counter = 1

    def add_movie(self, title, genre, show_time, seats):
        movie = {
            "movie_id": Movie.movie_id_counter,
            "title": title,
            "genre": genre,
            "show_time": show_time,
            "available_seats": seats
        }
        Movie.movies.append(movie)
        Movie.movie_id_counter += 1
        print("✅ Movie added successfully")

    def update_movie(self, movie_id, show_time, seats):
        for movie in Movie.movies:
            if movie["movie_id"] == movie_id:
                movie["show_time"] = show_time
                movie["available_seats"] = seats
                print("✅ Movie updated successfully")
                return
        print(" Movie not found")

    def delete_movie(self, movie_id):
        for movie in Movie.movies:
            if movie["movie_id"] == movie_id:
                Movie.movies.remove(movie)
                print("✅ Movie deleted successfully")
                return
        print("❌ Movie not found")

    def get_all_movies(self):
        return Movie.movies
