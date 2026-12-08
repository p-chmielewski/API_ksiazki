import sqlite3


DB_NAME = "dane.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Pozwala na odczyt kolumn po nazwie słownika
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ksiazki (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tytul TEXT NOT NULL,
            autor TEXT NOT NULL
        )
    """)
    cursor.execute("SELECT COUNT(*) FROM ksiazki")
    count = cursor.fetchone()[0]
    # Dodanie przykładowej książki, jeśli tabela jest pusta:
    if count == 0:
        cursor.execute("INSERT INTO ksiazki (tytul, autor) VALUES (?, ?)", ("Wiedźmin", "Andrzej Sapkowski"))
    conn.commit()

    # Sprawdzenie liczby wierszy dla komunikatu startowego
    cursor.execute("SELECT COUNT(*) FROM ksiazki")
    count = cursor.fetchone()[0]
    conn.close()

    if count > 0:
        print(f"Polaczono z {DB_NAME} (tabela 'ksiazki': {count} wiersz{'e' if count > 1 else ''})")
    else:
        print(f"Polaczono z {DB_NAME} (tabela 'ksiazki': utworzono lub juz istnieje)")