"""Exercise: Movie Night (solution)"""

from flask import Flask, make_response, request
from markupsafe import escape

app = Flask(__name__)

MOVIES = {
    1: {"title": "Spirited Away", "year": 2001, "genre": "animation"},
    2: {"title": "Paddington 2", "year": 2017, "genre": "comedy"},
    3: {"title": "Arrival", "year": 2016, "genre": "scifi"},
    4: {"title": "The Grand Budapest Hotel", "year": 2014, "genre": "comedy"},
}


@app.route("/")
def index():
    return "<h1>Movie Night</h1>"


@app.route("/movies")
def list_movies():
    genre = request.args.get("genre")
    movies = [
        movie
        for movie in MOVIES.values()
        if genre is None or movie["genre"] == genre.lower()
    ]
    if not movies:
        return f"<p>No movies found for genre '{escape(genre)}'.</p>"
    items = "".join(f"<li>{m['title']}</li>" for m in movies)
    return f"<ul>{items}</ul>"


@app.route("/movies/<int:movie_id>")
def show_movie(movie_id):
    movie = MOVIES.get(movie_id)
    if movie is None:
        return make_response(f"<h1>Movie {movie_id} not found</h1>", 404)
    return make_response(f"<h1>{movie['title']} ({movie['year']})</h1>", 200)


@app.after_request
def tag_response(response):
    response.headers["X-Movie-Night"] = "true"
    return response


if __name__ == "__main__":
    app.run(port=5555, debug=True)
