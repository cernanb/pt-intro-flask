# Facilitator Script: Intro to Flask, Routing, and the Request-Response Cycle

**Covers:** Module 9 (Introduction to Flask) and Module 10 (Flask Routing and Request-Response Cycle).
**Length:** 60 minutes.
**Format:** Short concept framing, then live coding in `demos/`, then a paired exercise in `exercise/`.

Cue legend:

- **SAY** - talking points (paraphrase freely).
- **DO** - what you type or click.
- **ASK** - questions for the room; pause for answers.
- **WATCH FOR** - common student stumbles.

---

## Run of show

| Time | Segment | Files |
| --- | --- | --- |
| 0:00 - 0:05 | Welcome, goals, setup check | `README.md` |
| 0:05 - 0:15 | How the web works | `demos/01_how_the_web_works/raw_server.py` |
| 0:15 - 0:23 | What is Flask + Hello Flask | `demos/02_hello_flask/app.py` |
| 0:23 - 0:35 | Routing and views | `demos/03_routing/app.py` |
| 0:35 - 0:47 | The request-response cycle | `demos/04_request_response/app.py` |
| 0:47 - 0:57 | Paired exercise: Movie Night | `exercise/` |
| 0:57 - 1:00 | Recap, lab and quiz preview | this file |

If you run long, shorten the exercise to TODOs 1 and 3 and assign the rest as homework.
Do not cut the request-response segment; it is the core of Module 10.

---

## Before the session (10 minutes, on your own)

1. Clone the repo and run setup from `README.md`.
2. Run `pytest` and `EXERCISE_SOLUTION=1 pytest exercise`; both should be green.
3. Open four terminal tabs, one per demo folder, so you are not `cd`-ing live.
4. Bump your editor and terminal font size.
5. Have a browser open with DevTools docked on the **Network** tab.
6. On macOS, port 5000 is often taken by AirPlay Receiver.
   Every demo uses port **5555** for this reason.

---

## 0:00 - 0:05 | Welcome and goals

**SAY**

- "Today we go from 'Python scripts that run in a terminal' to 'Python that answers requests from a browser.'"
- "By the end you should be able to explain what happens when you type a URL and press Enter, build a Flask app with several routes, and control the status code and headers of a response."
- "These are exactly the skills the Car Routes and Managing Contracts labs test."

**DO**

- Show the run-of-show table above.
- Ask everyone to confirm `python -c "import flask; print(flask.__version__)"` works.

**WATCH FOR**

- Students who did not activate their virtual environment.
  Pair them with a neighbor for the demos and fix setup during the exercise.

---

## 0:05 - 0:15 | How the web works

### Concept framing (4 min)

**SAY**

- "The web is a conversation between two programs: a **client** (usually a browser) and a **server**."
- "The client sends a **request**; the server sends back a **response**. That is one **request-response cycle**."
- "They talk using **HTTP**, a plain-text protocol. Nothing magic."

**DO** - Write this URL on the board and break it apart:

```
http://localhost:5555/pets/2?species=dog
 |        |       |     |        |
scheme   host    port  path   query string
```

**SAY** - The parts of an HTTP request:

- **Method** (verb): `GET` reads, `POST` creates, `PATCH`/`PUT` update, `DELETE` removes.
  Today we only use `GET`.
- **Path**: which resource you want.
- **Headers**: metadata, like `User-Agent` or `Accept`.
- **Body**: data sent with the request (empty for `GET`).

**SAY** - The parts of an HTTP response:

- **Status code**: did it work?
- **Headers**: metadata, like `Content-Type`.
- **Body**: the HTML, JSON, or other content.

**DO** - Write the status code families:

| Range | Meaning | Examples |
| --- | --- | --- |
| 1xx | Informational | rarely seen |
| 2xx | Success | 200 OK, 201 Created, 204 No Content |
| 3xx | Redirect | 301 Moved Permanently, 302 Found |
| 4xx | Client error | 400 Bad Request, 403 Forbidden, 404 Not Found |
| 5xx | Server error | 500 Internal Server Error |

**ASK** - "If you mistype a URL, is that a 4xx or a 5xx? Whose fault is it?"
(4xx: the client asked for something that does not exist.)

### Live demo: a server with no framework (6 min)

**DO**

```bash
cd demos/01_how_the_web_works
python raw_server.py
```

- Visit `http://localhost:5555/` in the browser.
- Point to the terminal: the request line (`GET / HTTP/1.1`) and the headers are printed.
- Visit `http://localhost:5555/nope` and show the 404.
- In DevTools > Network, click the request and show the status, request headers, and response headers.
- In a second terminal, show the raw text with curl:

```bash
curl -i http://localhost:5555/
```

**SAY**

- "Look at how much we did by hand: matching the path with an `if`, writing the status line, setting `Content-Type`, measuring `Content-Length`."
- "Now imagine 50 routes, dynamic URLs, query strings, error pages. That is the problem a web framework solves."

**ASK** - "What would this `if` statement look like with 50 pages?"

**DO** - Stop the server with `Ctrl+C`.

---

## 0:15 - 0:23 | What is Flask + Hello Flask

### Concept framing (3 min)

**SAY**

- "Flask is a **micro web framework** for Python."
- "Micro means the core is small: routing, request and response handling, and a dev server. You add pieces like databases only when you need them."
- "Compare to Django, which is 'batteries included' and more opinionated."
- "Flask sits on top of two libraries: **Werkzeug** (HTTP and routing, the WSGI toolkit) and **Jinja** (templates)."
- "WSGI is the standard interface between Python web apps and web servers. You do not need to know the details; just know Flask apps are WSGI apps."

### Live demo (5 min)

**DO** - Open `demos/02_hello_flask/app.py` and walk through it line by line:

1. `from flask import Flask`
2. `app = Flask(__name__)` - "This object *is* our application."
3. `@app.route("/")` - "A decorator that registers the function below as the handler for `/`."
4. `def index(): return "..."` - "This function is a **view**. Its return value becomes the response body."
5. `app.run(port=5555, debug=True)` - "Starts the development server."

**DO** - Run it two ways:

```bash
cd demos/02_hello_flask
python app.py
```

```bash
flask run --port 5555 --debug
```

**SAY** - "`flask run` looks for a file named `app.py` (or `wsgi.py`) automatically. Otherwise, set `FLASK_APP` or pass `--app`."

**DO** - With the server running in debug mode:

- Change the heading text, save, and refresh. "Debug mode reloads on save."
- Visit `/nope` and show Flask's built-in 404, no `if` statement needed.
- Add `1/0` inside `index`, refresh, and show the interactive debugger. Remove it.

**SAY** - "Never ship with `debug=True`. The debugger lets anyone run Python on your server."

**WATCH FOR**

- `Address already in use`: another server is still running. `Ctrl+C` it or change the port.
- `Could not locate a Flask application`: they are in the wrong folder.

---

## 0:23 - 0:35 | Routing and views

**DO** - Open `demos/03_routing/app.py` and run it with `python app.py`.

### Static routes (2 min)

**SAY**

- "A **route** is a URL pattern. A **view** is the function that handles it."
- "Stacking decorators lets one view answer several URLs."

**DO** - Visit `/` and `/home`; same page.

### Dynamic routes (5 min)

**SAY** - "Angle brackets capture part of the URL and pass it to the view as an argument."

**DO** - Visit `/greet/Ada`, then `/greet/<your name>`.

**SAY** - "Notice `escape(name)`. Anything from the URL is user input. If we put it straight into HTML, someone could inject a `<script>` tag."

**DO** - Visit `/greet/<i>hi` and show that the page displays the literal text `<i>hi` instead of italics.
(Avoid `/greet/<b>hi</b>`: the `/` in `</b>` makes it a 404, because `string` does not match slashes.)

**SAY** - Converters:

| Converter | Accepts | Example |
| --- | --- | --- |
| `string` (default) | text without slashes | `/greet/<name>` |
| `int` | positive integers | `/pets/<int:pet_id>` |
| `float` | positive decimals | `/weight/<float:kg>` |
| `path` | text including slashes | `/files/<path:subpath>` |
| `uuid` | UUID strings | `/orders/<uuid:order_id>` |

**DO**

- Visit `/pets/2` and point out "Python type: int".
- Visit `/pets/abc` and show the 404.
- **ASK** - "Why is a 404 better here than letting the view run and crash?"
  (Bad input is rejected before our code runs, and the client gets an honest status.)
- Visit `/dog-years/3`, `/weight/10.5`, `/files/docs/2026/report.pdf`.

**WATCH FOR**

- The variable name in the decorator must match the function parameter name exactly.
  Demonstrate: rename the parameter in `greet` to `person` and show the `TypeError`. Revert it.
- `<float:kg>` does not match `/weight/10`; it needs `10.0`.

### Building URLs with url_for (3 min)

**DO** - Visit `/links`.

**SAY**

- "`url_for` builds URLs from the **function name**, not the path."
- "If we rename `/about` to `/about-us` later, every `url_for('about')` keeps working."

**DO** - In the terminal (from `demos/03_routing`):

```bash
flask routes
```

**SAY** - "This lists every endpoint, its methods, and its rule. Great for debugging 404s."

### Trailing slashes (1 min, optional)

**SAY** - "`@app.route('/about')` 404s on `/about/`. `@app.route('/about/')` redirects `/about` to `/about/`. Pick one style and be consistent."

**Lab tie-in:** "The Car Routes lab is exactly this: a dynamic route that takes a model name and returns a different message depending on whether it is in a list."

---

## 0:35 - 0:47 | The request-response cycle

**DO** - Open `demos/04_request_response/app.py`, run `python app.py`, and keep the terminal visible next to the browser.

### The big picture (2 min)

**DO** - Draw this on the board:

```
Browser                         Flask app
   |  ---- HTTP request ---->     |
   |                              |  1. push app context + request context
   |                              |  2. @before_request hooks
   |                              |  3. match URL -> view function
   |                              |  4. view returns a response
   |                              |  5. @after_request hooks
   |                              |  6. pop contexts
   |  <--- HTTP response ----     |
```

**SAY**

- "For every request, Flask sets up two **contexts** and tears them down afterward."
- "The **application context** gives us `current_app` and `g`."
- "The **request context** gives us `request` (and `session`, which comes later in the course)."
- "That is why `request` can look like a global but still hold *this* request's data, even when many users hit the server at once."

| Name | Context | What it holds |
| --- | --- | --- |
| `current_app` | application | the app handling the current request |
| `g` | application | scratch storage for one request |
| `request` | request | method, path, args, headers, body |
| `session` | request | per-user data stored across requests (later module) |

### Reading the request (3 min)

**DO** - Visit `/`.

- Point to `request.method`, `request.path`, and `request.headers.get("User-Agent")`.
- Point to the terminal: `-->` printed by `before_request`, `<--` printed by `after_request`.

**DO** - Visit `/pets`, then `/pets?species=dog`, then `/pets?species=lizard`.

**SAY**

- "Query strings arrive in `request.args`, a dictionary-like object. They are **not** part of the route pattern."
- "Use `.get()` so a missing key returns `None` instead of raising an error."

**ASK** - "When would you put data in the path (`/pets/2`) versus the query string (`/pets?species=dog`)?"
(Path identifies *which* resource; query string filters, sorts, or searches.)

### Shaping the response (5 min)

**DO** - Visit `/pets/2`, then `/pets/99`, with DevTools Network open.

**SAY**

- "`make_response(body, status)` builds a response object we can customize."
- "We added a custom header, `X-Pet-Species`. Look for it in DevTools."
- "For `/pets/99` we return a **404**. The page still renders, but the status tells programs (and tests, and the lab grader) that nothing was found."

**DO** - Show the three ways to return a response:

```python
return "body"                            # 200 by default
return "body", 404                       # tuple: (body, status)
return "body", 200, {"X-Header": "v"}    # tuple: (body, status, headers)
return make_response("body", 404)        # explicit response object
```

**DO** - Visit `/pets/count` and show the `X-Total-Count` header.

**DO** - Visit `/adoptable`.

**SAY** - "The browser ended up on `/pets`. In DevTools you can see a **302** with a `Location` header, then a second request. `redirect()` just builds that response."

**DO** - Visit `/staff` (403 from `abort`), then `/does-not-exist` (custom 404 page from `@app.errorhandler(404)`).

**SAY** - "`abort()` stops the view immediately. `errorhandler` lets us replace Flask's default error pages."

**DO** - Point to the `X-Response-Time-ms` header on every response, including errors.

**SAY** - "`after_request` runs for every response, which makes it the right place for logging, timing, or headers every response needs."

**Lab tie-in:** "The Managing Contracts lab asks you to look up a record by id or name and return the right status code with `make_response`. That is `show_pet` with different data."

---

## 0:47 - 0:57 | Paired exercise: Movie Night

**SAY**

- "Pair up. Open `exercise/README.md`. You will build three routes in `exercise/app.py`."
- "Run `pytest exercise` to check your work. All the tests start red. Get them green."
- "Use `pytest exercise -m 'not stretch'` until the core routes pass."

**DO**

- Put the README's route table on screen.
- Circulate (or rotate through breakout rooms).

**WATCH FOR**

- Putting `?genre=` in the route pattern instead of reading `request.args`.
- Forgetting `.lower()` for the case-insensitive filter.
- Returning the 404 body with the default 200 status.
- Using `<movie_id>` without `int:`, so `MOVIES.get("3")` finds nothing.

**Solution:** `exercise/solution/app.py`.
At 0:55, if most pairs are stuck, live-code `show_movie` from the solution.

---

## 0:57 - 1:00 | Recap and what's next

**ASK** - Rapid-fire quiz prep (good preview of the module quizzes):

1. "What object do you create to start a Flask app?" (`Flask(__name__)`)
2. "What does `@app.route` do?" (Registers a view function for a URL pattern.)
3. "How do you capture an integer from the URL?" (`<int:name>`)
4. "Where do query string values live?" (`request.args`)
5. "What status code means 'not found'? 'redirect'? 'server error'?" (404, 302, 500)
6. "What runs before every view? After?" (`@app.before_request`, `@app.after_request`)
7. "What is `g` for?" (Storing data for the length of one request.)
8. "How do you return a 404 with a custom body?" (`make_response(body, 404)` or `return body, 404`)

**SAY**

- "Labs due this week: **Car Routes** (Module 9) and **Managing Contracts** (Module 10)."
- "Everything you need is in `demos/03_routing` and `demos/04_request_response`."
- "Next module: Retrieving Data from APIs, where *our* Python code becomes the client sending requests."

---

## Troubleshooting quick reference

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'flask'` | venv not active | `source .venv/bin/activate` |
| `Address already in use` | old server still running, or AirPlay on 5000 | `Ctrl+C` the old server, or use another port |
| `Could not locate a Flask application` | wrong folder or file name | `cd` into the demo folder, or `flask --app path/to/app.py run` |
| Changes do not show up | debug mode off | `flask run --debug` or `app.run(debug=True)` |
| `TypeError: ... got an unexpected keyword argument` | route variable name does not match parameter name | make them identical |
| 404 for `/weight/10` | float converter requires a decimal point | use `/weight/10.0` or `<int:...>` |
| 404 for `/about/` | route defined without trailing slash | define `/about/` or drop the slash |
