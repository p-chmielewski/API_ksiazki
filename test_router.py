import pytest
from http_types import HttpMethod, RouteNotFoundError, MethodNotAllowedError
from router import RegexRouter

@pytest.fixture
def router():
    r = RegexRouter()
    r.add_route("/api/ksiazki", HttpMethod.GET, lambda req: None, "lista")
    r.add_route("/api/ksiazki", HttpMethod.POST, lambda req: None, "utworz")
    r.add_route("/api/ksiazki/<id>", HttpMethod.GET, lambda req: None, "szczegoly")
    r.add_route("/api/ksiazki/<id>", HttpMethod.DELETE, lambda req: None, "usun")
    r.add_route("/api/statystyki", HttpMethod.GET, lambda req: None, "statystyki")
    return r

def test_poprawne_dopasowanie(router):
    res_statyczna = router.match("GET", "/api/ksiazki")
    assert res_statyczna.route.name == "lista"
    assert res_statyczna.params == {}

    res_dynamiczna = router.match("GET", "/api/ksiazki/123")
    assert res_dynamiczna.route.name == "szczegoly"
    assert res_dynamiczna.params == {"id": "123"}

def test_route_not_found(router):
    with pytest.raises(RouteNotFoundError):
        router.match("GET", "/api/nieznana-sciezka")

def test_method_not_allowed(router):
    with pytest.raises(MethodNotAllowedError):
        router.match("PUT", "/api/ksiazki")

def test_niepoprawny_wzorzec(router):
    with pytest.raises(ValueError):
        router.add_route("/api/<id>/<id>", HttpMethod.GET, lambda req: None, "duplikat")