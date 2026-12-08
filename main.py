import os
from http.server import HTTPServer
from db import init_db
from router import RegexRouter
from http_types import HttpMethod
from server import create_request_handler
from handlers import (
    api_lista_ksiazek,
    api_utworz_ksiazke,
    api_szukaj_ksiazek,
    api_statystyki_ksiazek,
    api_lista_kategorii,
    api_utworz_kategorie,
    api_ksiazka_szczegoly,
    api_aktualizuj_ksiazke,
    api_usun_ksiazke,
    api_ksiazka_recenzje,
    serve_index,
    serve_app_js
)


def run():
    # Inicjalizacja bazy danych SQLite (tworzy plik bazy i tabele)
    init_db()

    # Upewnienie się, że katalog static istnieje
    os.makedirs("static", exist_ok=True)

    # Konfiguracja routera i jawna rejestracja tras
    router = RegexRouter()

    # Trasy statyczne (8 tras)
    router.add_route("/api/ksiazki", HttpMethod.GET, api_lista_ksiazek, "api_lista_ksiazek")
    router.add_route("/api/ksiazki", HttpMethod.POST, api_utworz_ksiazke, "api_utworz_ksiazke")
    router.add_route("/api/ksiazki/szukaj", HttpMethod.GET, api_szukaj_ksiazek, "api_szukaj_ksiazek")
    router.add_route("/api/ksiazki/statystyki", HttpMethod.GET, api_statystyki_ksiazek, "api_statystyki_ksiazek")
    router.add_route("/api/kategorie", HttpMethod.GET, api_lista_kategorii, "api_lista_kategorii")
    router.add_route("/api/kategorie", HttpMethod.POST, api_utworz_kategorie, "api_utworz_kategorie")
    router.add_route("/", HttpMethod.GET, serve_index, "serve_index")
    router.add_route("/static/app.js", HttpMethod.GET, serve_app_js, "serve_app_js")

    # Trasy dynamiczne z parametrem <id> (4 trasy)
    router.add_route("/api/ksiazki/<id>", HttpMethod.GET, api_ksiazka_szczegoly, "api_ksiazka_szczegoly")
    router.add_route("/api/ksiazki/<id>", HttpMethod.PUT, api_aktualizuj_ksiazke, "api_aktualizuj_ksiazke")
    router.add_route("/api/ksiazki/<id>", HttpMethod.DELETE, api_usun_ksiazke, "api_usun_ksiazke")
    router.add_route("/api/ksiazki/<id>/recenzje", HttpMethod.GET, api_ksiazka_recenzje, "api_ksiazka_recenzje")

    # Uruchomienie serwera HTTP
    server_handler = create_request_handler(router)
    server_address = ('127.0.0.1', 8000)
    httpd = HTTPServer(server_address, server_handler)

    print("Serwer uruchomiony na http://127.0.0.1:8000")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    httpd.server_close()
    print("Serwer zatrzymany.")


if __name__ == "__main__":
    run()