import sqlite3
import pytest


def test_db_e_insert_select():
    # INSERT, a następnie SELECT po id zwraca zapisany wiersz z poprawnymi wartościami
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ksiazki (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tytul TEXT NOT NULL,
            autor TEXT NOT NULL
        )
    """)
    conn.commit()

    cursor.execute("INSERT INTO ksiazki (tytul, autor) VALUES (?, ?)", ("Wiedźmin", "Andrzej Sapkowski"))
    conn.commit()
    row_id = cursor.lastrowid

    cursor.execute("SELECT id, tytul, autor FROM ksiazki WHERE id = ?", (row_id,))
    row = cursor.fetchone()

    assert row is not None
    assert row[0] == row_id
    assert row[1] == "Wiedźmin"
    assert row[2] == "Andrzej Sapkowski"

    conn.close()


def test_db_f_delete_select():
    # DELETE usuwa wiersz, a kolejny SELECT po tym samym id nie zwraca żadnego wyniku
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ksiazki (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tytul TEXT NOT NULL,
            autor TEXT NOT NULL
        )
    """)
    conn.commit()

    cursor.execute("INSERT INTO ksiazki (tytul, autor) VALUES (?, ?)", ("Pan Tadeusz", "Adam Mickiewicz"))
    conn.commit()
    row_id = cursor.lastrowid

    cursor.execute("DELETE FROM ksiazki WHERE id = ?", (row_id,))
    conn.commit()

    cursor.execute("SELECT * FROM ksiazki WHERE id = ?", (row_id,))
    row = cursor.fetchone()

    assert row is None

    conn.close()