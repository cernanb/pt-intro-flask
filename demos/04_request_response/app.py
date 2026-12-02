"""The request-response cycle in Flask.

Covers: the request object, query strings, headers, current_app, g,
before_request / after_request hooks, make_response, status codes,
redirect, abort, and custom error handlers.

Run it:  python app.py
Then watch the terminal while you visit pages; the hooks print each cycle.
"""

import time

from flask import (
    Flask,
    abort,
    current_app,
    g,
    make_response,
    redirect,
    request,
    url_for,
)
from markupsafe import escape

app = Flask(__name__)

PETS = {
    1: {"name": "Biscuit", "species": "dog", "age": 3},
    2: {"name": "Mochi", "species": "cat", "age": 2},
    3: {"name": "Pepper", "species": "dog", "age": 7},
    4: {"name": "Sunny", "species": "bird", "age": 1},
}


# --- Hooks: run on EVERY request ---------------------------------------------

@app.before_request
def start_timer():
    # `g` is scratch space that lives for exactly one request.
    g.start = time.perf_counter()
    print(f"--> {request.method} {request.path} args={dict(request.args)}")


@app.after_request
def add_timing_header(response):
    elapsed_ms = (time.perf_counter() - g.start) * 1000
    response.headers["X-Response-Time-ms"] = f"{elapsed_ms:.2f}"
    print(f"<-- {response.status}")
    return response


# --- Reading the request -----------------------------------------------------

@app.route("/")
def index():
    user_agent = request.headers.get("User-Agent", "unknown")
    return (
        # current_app is the app handling this request (handy in larger projects).
        f"<h1>App: {escape(current_app.name)}</h1>"
        f"<p>You sent a {request.method} request to {escape(request.path)}</p>"
        f"<p>Your browser says it is: {escape(user_agent)}</p>"
        '<p>Try <a href="/pets">/pets</a>, <a href="/pets?species=dog">/pets?species=dog</a>, '
        '<a href="/pets/1">/pets/1</a>, <a href="/pets/99">/pets/99</a></p>'
    )


# Query strings (?key=value) arrive in request.args, NOT as view arguments.
@app.route("/pets")
def list_pets():
    species = request.args.get("species")
    pets = [
        pet
        for pet in PETS.values()
        if species is None or pet["species"] == species.lower()
    ]
    if not pets:
        return f"<p>No pets match species '{escape(species)}'.</p>"
    items = "".join(f"<li>{p['name']} the {p['species']}</li>" for p in pets)
    return f"<h1>Adoptable pets</h1><ul>{items}</ul>"


# --- Shaping the response ----------------------------------------------------

@app.route("/pets/<int:pet_id>")
def show_pet(pet_id):
    pet = PETS.get(pet_id)
    if pet is None:
        # make_response(body, status) lets us choose the status code.
        return make_response(f"<h1>Pet {pet_id} not found</h1>", 404)

    response = make_response(
        f"<h1>{pet['name']}</h1><p>{pet['age']}-year-old {pet['species']}</p>",
        200,
    )
    response.headers["X-Pet-Species"] = pet["species"]
    return response


# Shorthand: a view may return a (body, status) or (body, status, headers) tuple.
@app.route("/pets/count")
def pet_count():
    return f"<p>{len(PETS)} pets</p>", 200, {"X-Total-Count": str(len(PETS))}


# A redirect is a response with a 3xx status and a Location header.
@app.route("/adoptable")
def adoptable():
    return redirect(url_for("list_pets"))


# abort() stops the view immediately and sends an error response.
@app.route("/staff")
def staff_only():
    abort(403)


# Custom error pages replace Flask's default ones.
@app.errorhandler(404)
def not_found(error):
    return f"<h1>Lost?</h1><p>Nothing at {escape(request.path)}.</p>", 404


if __name__ == "__main__":
    app.run(port=5555, debug=True)
