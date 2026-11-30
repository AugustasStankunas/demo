"""Mažos e. parduotuvės užsakymų modulis (demonstracinis projektas)."""
import sqlite3

DB_PATH = "shop.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS products "
            "(sku TEXT PRIMARY KEY, name TEXT, price REAL, stock INTEGER)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS orders "
            "(id INTEGER PRIMARY KEY AUTOINCREMENT, customer TEXT, total REAL)"
        )


def get_product(sku):
    """Grąžina prekę pagal kodą arba None, jei prekės nėra."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT sku, name, price, stock FROM products WHERE sku = ?", (sku,)
        ).fetchone()
    if row is None:
        return None
    return {"sku": row[0], "name": row[1], "price": row[2], "stock": row[3]}
