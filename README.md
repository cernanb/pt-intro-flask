# Intro to Flask: Routing and the Request-Response Cycle

A 60-minute live session covering:

- **Module 9:** Introduction to Flask (how the web works, what Flask is, your first app).
- **Module 10:** Flask Routing and the Request-Response Cycle.

Facilitators: the full timed script is in [`FACILITATOR_SCRIPT.md`](FACILITATOR_SCRIPT.md).

## Setup

You need Python 3.9 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Prefer pipenv? `pipenv install -r requirements.txt && pipenv shell` works too.

Check it worked:

```bash
python -c "import flask; print(flask.__version__)"
```

## What's in here

```
demos/
  01_how_the_web_works/raw_server.py   HTTP with no framework (stdlib only)
  02_hello_flask/app.py                the smallest Flask app
  03_routing/app.py                    static and dynamic routes, converters, url_for
  04_request_response/app.py           request, hooks, g, make_response, redirect, abort
exercise/
  README.md                            Movie Night practice exercise
  app.py                               starter code (you edit this)
  solution/app.py                      reference solution
  test_exercise.py                     tests for the exercise
tests/
  test_demos.py                        tests that keep the demos working
```

## Running a demo

Every demo runs on port 5555 (macOS often reserves port 5000 for AirPlay).

```bash
cd demos/03_routing
python app.py
# or
flask run --port 5555 --debug
```

Then open http://localhost:5555 in your browser.

## Running the tests

```bash
pytest                                  # demo tests
pytest exercise                         # your exercise work (starts red)
EXERCISE_SOLUTION=1 pytest exercise     # check the reference solution
```

## Key ideas at a glance

| Concept | Flask code |
| --- | --- |
| Create the app | `app = Flask(__name__)` |
| Map a URL to a view | `@app.route("/about")` |
| Capture part of the URL | `@app.route("/pets/<int:pet_id>")` |
| Read a query string | `request.args.get("species")` |
| Read a header | `request.headers.get("User-Agent")` |
| Choose a status code | `make_response(body, 404)` or `return body, 404` |
| Redirect | `redirect(url_for("list_pets"))` |
| Stop with an error | `abort(403)` |
| Run code around every request | `@app.before_request`, `@app.after_request` |
| Per-request storage | `g.some_value = ...` |
