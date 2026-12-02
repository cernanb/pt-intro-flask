"""Exercise: Movie Night

Build the routes described in exercise/README.md.
Check your work with:  pytest exercise
"""

from flask import Flask, make_response, request
from markupsafe import escape

app = Flask(__name__)

MOVIES = {
    1: {"title": "Spirited Away", "year": 2001, "genre": "animation"},
    2: {"title": "Paddington 2", "year": 2017, "genre": "comedy"},
    3: {"title": "Arrival", "year": 2016, "genre": "scifi"},
    4: {"title": "The Grand Budapest Hotel", "year": 2014, "genre": "comedy"},
}


# TODO 1: GET /  ->  200, body contains "Movie Night"


# TODO 2: GET /movies  ->  200, lists every movie title
#         GET /movies?genre=comedy  ->  only comedies (case-insensitive)
#         No matches  ->  200, body contains "No movies found"


# TODO 3: GET /movies/<int:movie_id>  ->  200 with the title and year
#         Unknown id  ->  404, body contains "Movie <id> not found"


# STRETCH: every response carries the header  X-Movie-Night: true
#          (hint: @app.after_request)


if __name__ == "__main__":
    app.run(port=5555, debug=True)
