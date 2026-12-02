"""The smallest useful Flask app.

Run it (either way works):
    python app.py
    flask run --port 5555 --debug
"""

from flask import Flask

# __name__ tells Flask where this app lives so it can find files relative to it.
app = Flask(__name__)


# A route maps a URL path to a Python function (a "view").
@app.route("/")
def index():
    # Whatever the view returns becomes the response body.
    return "<h1>Welcome to the Paws &amp; Claws Shelter!</h1>"


if __name__ == "__main__":
    # debug=True gives auto-reload on save and an in-browser debugger.
    # Never use debug mode in production.
    app.run(port=5555, debug=True)
