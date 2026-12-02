"""Routing and views: static routes, dynamic routes, converters, url_for.

Run it:  python app.py
Tip:     `flask routes` (from this folder) lists every URL the app knows.
"""

from flask import Flask, url_for
from markupsafe import escape

app = Flask(__name__)


# --- Static routes -----------------------------------------------------------

# One view can answer to more than one URL.
@app.route("/")
@app.route("/home")
def index():
    return "<h1>Paws &amp; Claws Shelter</h1><p>Try /about, /greet/yourname, /pets/2</p>"


@app.route("/about")
def about():
    return "<p>We find forever homes for pets.</p>"


# --- Dynamic routes ----------------------------------------------------------

# <name> captures part of the URL and passes it to the view as an argument.
# The default converter is `string` (anything without a slash).
@app.route("/greet/<name>")
def greet(name):
    # escape() prevents a visitor from injecting HTML/JS through the URL.
    return f"<h1>Hello, {escape(name)}!</h1>"


# Converters validate AND convert. /pets/abc will 404 instead of crashing.
@app.route("/pets/<int:pet_id>")
def show_pet(pet_id):
    return f"<p>Pet #{pet_id} (Python type: {type(pet_id).__name__})</p>"


@app.route("/dog-years/<int:human_years>")
def dog_years(human_years):
    return f"<p>{human_years} human years is about {human_years * 7} dog years.</p>"


@app.route("/weight/<float:kg>")
def weight(kg):
    return f"<p>{kg} kg is {kg * 2.20462:.1f} lb.</p>"


# `path` is like `string` but also accepts slashes.
@app.route("/files/<path:subpath>")
def files(subpath):
    return f"<p>You asked for the file at: {escape(subpath)}</p>"


# --- Building URLs -----------------------------------------------------------

# url_for builds a URL from the *function name*, not a hard-coded string.
# If a route's path changes later, links built with url_for keep working.
@app.route("/links")
def links():
    urls = [
        url_for("index"),
        url_for("about"),
        url_for("greet", name="Ada"),
        url_for("show_pet", pet_id=3),
    ]
    items = "".join(f'<li><a href="{u}">{u}</a></li>' for u in urls)
    return f"<ul>{items}</ul>"


if __name__ == "__main__":
    app.run(port=5555, debug=True)
