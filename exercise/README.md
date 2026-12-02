# Exercise: Movie Night

Practice routing and the request-response cycle by building a tiny movie catalog.
Work in `exercise/app.py`; the movie data is already there.

## Routes to build

| Request | Status | Body must include |
| --- | --- | --- |
| `GET /` | 200 | `Movie Night` |
| `GET /movies` | 200 | every movie title |
| `GET /movies?genre=comedy` | 200 | only comedies (match case-insensitively) |
| `GET /movies?genre=horror` | 200 | `No movies found` |
| `GET /movies/3` | 200 | the title and year (`Arrival`, `2016`) |
| `GET /movies/99` | 404 | `Movie 99 not found` |
| `GET /movies/abc` | 404 | (Flask handles this for you if you use the right converter) |

**Stretch:** make every response include the header `X-Movie-Night: true`.

## Check your work

```bash
pytest exercise
```

Skip the stretch test while you work on the core routes:

```bash
pytest exercise -m "not stretch"
```

You can also run the app and try it in the browser:

```bash
cd exercise
python app.py
```

## Hints

- Query strings live in `request.args`, not in the route's arguments.
- `make_response(body, status)` lets you pick the status code.
- `<int:movie_id>` both converts the value and rejects non-numbers.
