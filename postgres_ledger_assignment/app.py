# Permanent Ledger with PostgreSQL (psycopg + get_conn + %s parameters)

from db import get_conn


def setup_table():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS notes (
                    id SERIAL PRIMARY KEY,
                    item VARCHAR(100) NOT NULL,
                    amount INT NOT NULL
                )
                """
            )
        conn.commit()


def add_note(item, amount):
    # SQL goes in a string, values go in separate with %s
    sql = "INSERT INTO notes (item, amount) VALUES (%s, %s)"
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (item, amount))
        conn.commit()


def get_notes():
    sql = "SELECT id, item, amount FROM notes ORDER BY id"
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()


if __name__ == "__main__":
    setup_table()
    add_note("Rice", 120)
    add_note("Sugar", 50)
    print("Saved ledger rows:", get_notes())
