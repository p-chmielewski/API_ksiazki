import json
import os
from http_types import HttpResponse
from db import get_db_connection


def api_lista_ksiazek(request):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ksiazki")
    rows = cursor.fetchall()
    conn.close()


    dane = [{"id": row["id"], "tytul": row["tytul"], "autor": row["autor"]} for row in rows]
    return HttpResponse.json(dane, status=200)


def api_ksiazka_szczegoly(request, id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, tytul, autor FROM ksiazki WHERE id = ?", (id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return HttpResponse.json({"error": "Nie znaleziono książki"}, status=404)

    return HttpResponse.json({"id": row["id"], "tytul": row["tytul"], "autor": row["autor"]}, status=200)


def api_utworz_ksiazke(request):
    try:
        body_data = json.loads(request.body) if request.body else {}
        tytul = body_data.get("tytul")
        autor = body_data.get("autor")
        if not tytul or not autor:
            return HttpResponse.json({"error": "Brak pola 'tytul' lub 'autor' w ciele żądania"}, status=400)
    except json.JSONDecodeError:
        return HttpResponse.json({"error": "Niepoprawny format JSON"}, status=400)

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO ksiazki (tytul, autor) VALUES (?, ?)", (tytul, autor))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return HttpResponse.json({"id": new_id, "tytul": tytul, "autor": autor}, status=201)


def api_usun_ksiazke(request, id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM ksiazki WHERE id = ?", (id,))
    conn.commit()
    rowcount = cursor.rowcount
    conn.close()

    if rowcount == 0:
        return HttpResponse.json({"error": "Nie znaleziono książki"}, status=404)

    return HttpResponse.json({"message": "Usunięto pomyślnie", "id": id}, status=200)


def serve_index(request):
    path = os.path.join("static", "index.html")
    if os.path.exists(path):
        with open(path, "rb") as f:
            content = f.read()
        return HttpResponse(status_code=200, headers={"Content-Type": "text/html; charset=utf-8"}, body=content)
    return HttpResponse(status_code=404, body=b"Not Found")


def serve_app_js(request):
    path = os.path.join("static", "app.js")
    if os.path.exists(path):
        with open(path, "rb") as f:
            content = f.read()
        return HttpResponse(status_code=200, headers={"Content-Type": "application/javascript; charset=utf-8"},
                            body=content)
    return HttpResponse(status_code=404, body=b"Not Found")


# Placeholdery dla pozostałych niezaimplementowanych tras
def api_szukaj_ksiazek(req): pass
def api_statystyki_ksiazek(req): pass
def api_lista_kategorii(req): pass
def api_utworz_kategorie(req): pass
def api_aktualizuj_ksiazke(req, id): pass
def api_ksiazka_recenzje(req, id): pass