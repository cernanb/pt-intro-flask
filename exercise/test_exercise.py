"""Tests for the Movie Night exercise.

Students:     pytest exercise
Facilitator:  EXERCISE_SOLUTION=1 pytest exercise   (checks the solution)
"""

import importlib.util
import os
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def _load_app():
    target = "solution/app.py" if os.environ.get("EXERCISE_SOLUTION") else "app.py"
    spec = importlib.util.spec_from_file_location("movie_night_app", HERE / target)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.app


@pytest.fixture
def client():
    app = _load_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Movie Night" in response.get_data(as_text=True)


def test_movies_lists_every_title(client):
    body = client.get("/movies").get_data(as_text=True)
    for title in ["Spirited Away", "Paddington 2", "Arrival", "The Grand Budapest Hotel"]:
        assert title in body


def test_movies_filters_by_genre_case_insensitively(client):
    response = client.get("/movies?genre=COMEDY")
    body = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Paddington 2" in body
    assert "The Grand Budapest Hotel" in body
    assert "Arrival" not in body


def test_movies_with_no_matches(client):
    response = client.get("/movies?genre=horror")
    assert response.status_code == 200
    assert "No movies found" in response.get_data(as_text=True)


def test_show_movie(client):
    response = client.get("/movies/3")
    body = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Arrival" in body
    assert "2016" in body


def test_show_missing_movie_returns_404(client):
    response = client.get("/movies/99")
    assert response.status_code == 404
    assert "Movie 99 not found" in response.get_data(as_text=True)


def test_non_integer_id_is_not_found(client):
    assert client.get("/movies/abc").status_code == 404


@pytest.mark.stretch
def test_stretch_movie_night_header(client):
    assert client.get("/").headers.get("X-Movie-Night") == "true"
    assert client.get("/movies/99").headers.get("X-Movie-Night") == "true"
