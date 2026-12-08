# Mini serwer REST API: książki

Mały serwer HTTP w Pythonie, który udostępnia REST API do zarządzania książkami. Routing jest napisany od zera (bez Flask i FastAPI) na module standardowym `http.server`, a dane przechowuje SQLite. 

## Co zawiera
- **Własny router** oparty na wyrażeniach regularnych (trasy statyczne i dynamiczne, np. `/api/ksiazki/<id>`), z obsługą błędów 404 i 405.
- **REST API** do książek z zapisem w bazie SQLite (zapytania parametryzowane).
- **Prosty front** (`static/index.html`, `app.js`) pobierający listę książek z API.
- **Testy jednostkowe** (pytest) sprawdzające routing i operacje na bazie.
- **Wizualizacja**: wykres zależności średniej liczby operacji algorytmu routingu od liczby zarejestrowanych tras.

## Wymagania
- Python 3.10 lub nowszy
- `matplotlib`, `pytest`

## Uruchomienie
```bash
python main.py
```
Serwer startuje pod adresem `http://127.0.0.1:8000`. Przy pierwszym uruchomieniu tworzy bazę `dane.db` z jedną przykładową książką.

## Dostępne endpointy

| Metoda | Ścieżka | Opis |
|---|---|---|
| GET | `/api/ksiazki` | lista książek |
| POST | `/api/ksiazki` | dodanie książki (JSON: `tytul`, `autor`) |
| GET | `/api/ksiazki/<id>` | szczegóły książki |
| DELETE | `/api/ksiazki/<id>` | usunięcie książki |
| GET | `/` | strona główna |

Przykład:
```bash
curl -X POST http://127.0.0.1:8000/api/ksiazki \
  -H "Content-Type: application/json" \
  -d '{"tytul": "Wiedźmin", "autor": "Andrzej Sapkowski"}'
```

## Testy
```bash
pytest
```

## Wizualizacja
```bash
python wizualizacja.py
```
Skrypt rejestruje w routerze od 10 do 600 tras i dla zestawu zapytań liczy średnią liczbę prób dopasowania wyrażenia regularnego na jedno zapytanie. Wynik zapisuje do `routing_skalowanie.png`. Router sprawdza trasy po kolei, więc liczba prób rośnie wraz z liczbą tras.

## Struktura projektu
```
main.py            # start serwera i rejestracja tras
router.py          # router oparty na wyrażeniach regularnych
http_types.py      # typy żądań, odpowiedzi i wyjątków
server.py          # obsługa żądań HTTP
handlers.py        # logika endpointów
db.py              # połączenie z SQLite i inicjalizacja tabeli
wizualizacja.py    # benchmark routera i wykres
test_router.py     # testy routera
test_db.py         # testy operacji na bazie
static/            # index.html, app.js
```
