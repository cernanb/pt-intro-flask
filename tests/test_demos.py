"""Smoke tests that keep the live-coding demos honest."""

import importlib.util
from pathlib import Path

import pytest

DEMOS = Path(__file__).parent.parent / "demos"


def load_client(relative_path):
    path = DEMOS / relative_path
    spec = importlib.util.spec_from_file_location(path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.app.config["TESTING"] = True
    return module.app.test_client()


@pytest.fixture
def hello():
    return load_client("02_hello_flask/app.py")


@pytest.fixture
def routing():
    return load_client("03_routing/app.py")


@pytest.fixture
def cycle():
    return load_client("04_request_response/app.py")


def text(response):
    return response.get_data(as_text=True)


# --- 02 hello flask -----------------------------------------------------------

def test_hello_index(hello):
    response = hello.get("/")
    assert response.status_code == 200
    assert "Paws &amp; Claws" in text(response)


def test_hello_unknown_route_is_404(hello):
    assert hello.get("/nope").status_code == 404


# --- 03 routing ---------------------------------------------------------------

@pytest.mark.parametrize("path", ["/", "/home"])
def test_routing_multiple_urls_one_view(routing, path):
    assert "Paws &amp; Claws Shelter" in text(routing.get(path))


def test_routing_greet_escapes_input(routing):
    body = text(routing.get("/greet/<script>"))
    assert "<script>" not in body
    assert "&lt;script&gt;" in body


def test_routing_int_converter(routing):
    assert "Python type: int" in text(routing.get("/pets/2"))
    assert routing.get("/pets/abc").status_code == 404


def test_routing_dog_years(routing):
    assert "21 dog years" in text(routing.get("/dog-years/3"))


def test_routing_float_converter(routing):
    assert "22.0 lb" in text(routing.get("/weight/10.0"))


def test_routing_path_converter(routing):
    assert "docs/2026/report.pdf" in text(routing.get("/files/docs/2026/report.pdf"))


def test_routing_links_uses_url_for(routing):
    body = text(routing.get("/links"))
    assert "/greet/Ada" in body
    assert "/pets/3" in body


# --- 04 request-response cycle -----------------------------------------------

def test_cycle_index_reads_request(cycle):
    body = text(cycle.get("/", headers={"User-Agent": "pytest-browser"}))
    assert "GET request to /" in body
    assert "pytest-browser" in body


def test_cycle_query_string_filter(cycle):
    body = text(cycle.get("/pets?species=DOG"))
    assert "Biscuit" in body
    assert "Pepper" in body
    assert "Mochi" not in body


def test_cycle_query_string_no_match(cycle):
    response = cycle.get("/pets?species=lizard")
    assert response.status_code == 200
    assert "No pets match" in text(response)


def test_cycle_show_pet_sets_custom_header(cycle):
    response = cycle.get("/pets/2")
    assert response.status_code == 200
    assert response.headers["X-Pet-Species"] == "cat"


def test_cycle_missing_pet_is_404(cycle):
    response = cycle.get("/pets/99")
    assert response.status_code == 404
    assert "Pet 99 not found" in text(response)


def test_cycle_tuple_response(cycle):
    response = cycle.get("/pets/count")
    assert response.status_code == 200
    assert response.headers["X-Total-Count"] == "4"


def test_cycle_redirect(cycle):
    response = cycle.get("/adoptable")
    assert response.status_code == 302
    assert response.headers["Location"] == "/pets"


def test_cycle_abort(cycle):
    assert cycle.get("/staff").status_code == 403


def test_cycle_custom_404_handler(cycle):
    response = cycle.get("/does-not-exist")
    assert response.status_code == 404
    assert "Lost?" in text(response)


def test_cycle_after_request_hook_runs_on_every_response(cycle):
    for path in ["/", "/pets/99", "/staff"]:
        assert "X-Response-Time-ms" in cycle.get(path).headers
