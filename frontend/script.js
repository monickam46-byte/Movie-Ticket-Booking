let movies = [];
let bookings = [];

let movieIdCounter = 1;
let bookingIdCounter = 1;

// Register User
function registerUser() {
    let name = document.getElementById("username").value;
    let email = document.getElementById("email").value;

    if (!name || !email) {
        alert("Enter name and email");
        return;
    }

    localStorage.setItem("user", JSON.stringify({name,email}));
    document.getElementById("userMsg").innerText = "Registration Successful!";
}

// Add Movie
function addMovie() {
    let title = document.getElementById("title").value;
    let genre = document.getElementById("genre").value;
    let showtime = document.getElementById("showtime").value;
    let seats = parseInt(document.getElementById("seats").value);

    let movie = { id: movieIdCounter++, title, genre, showtime, seats };
    movies.push(movie);

    localStorage.setItem("movies", JSON.stringify(movies));
    alert("Movie Added!");
}

// Show Movies
function showMovies() {
    let list = document.getElementById("movieList");
    list.innerHTML = "";

    movies = JSON.parse(localStorage.getItem("movies")) || [];

    movies.forEach(m => {
        let li = document.createElement("li");
        li.innerText = `ID:${m.id} | ${m.title} | ${m.genre} | ${m.showtime} | Seats:${m.seats}`;
        list.appendChild(li);
    });
}

// Book Ticket
function bookTicket() {
    let movieId = parseInt(document.getElementById("movieId").value);
    let seats = parseInt(document.getElementById("bookSeats").value);

    movies = JSON.parse(localStorage.getItem("movies")) || [];

    let movie = movies.find(m => m.id === movieId);

    if (!movie || movie.seats < seats) {
        alert("Booking Failed");
        return;
    }

    movie.seats -= seats;

    bookings.push({ booking_id: bookingIdCounter++, movieId, seats });

    localStorage.setItem("movies", JSON.stringify(movies));
    localStorage.setItem("bookings", JSON.stringify(bookings));

    document.getElementById("bookMsg").innerText = "Ticket Booked!";
}

// View Bookings
function viewBookings() {
    let list = document.getElementById("bookingList");
    list.innerHTML = "";

    bookings = JSON.parse(localStorage.getItem("bookings")) || [];

    bookings.forEach(b => {
        let li = document.createElement("li");
        li.innerText = `Booking ID:${b.booking_id} | Movie ID:${b.movieId} | Seats:${b.seats}`;
        list.appendChild(li);
    });
}
