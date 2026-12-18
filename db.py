# db.py: the ledger. Balances are arithmetic, so they live in SQLite, not in memory.
import sqlite3

conn = sqlite3.connect("khata.db", check_same_thread=False)
conn.execute("""CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    shop_id TEXT NOT NULL,
    customer TEXT NOT NULL,
    kind TEXT NOT NULL,
    amount REAL NOT NULL,
    note TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
)""")
conn.commit()


def add_entry(shop_id: str, customer: str, kind: str, amount: float, note: str = "") -> int:
    customer = customer.strip().title()
    cur = conn.execute(
        "INSERT INTO entries (shop_id, customer, kind, amount, note) VALUES (?, ?, ?, ?, ?)",
        (shop_id, customer, kind, amount, note),
    )
    conn.commit()
    return cur.lastrowid


def dues(shop_id: str, customer: str) -> float:
    customer = customer.strip().title()
    row = conn.execute(
        """SELECT COALESCE(SUM(CASE WHEN kind = 'order' THEN amount
                                    WHEN kind = 'payment' THEN -amount END), 0)
           FROM entries WHERE shop_id = ? AND customer = ?""",
        (shop_id, customer),
    ).fetchone()
    return row[0]


def customers_with_dues(shop_id: str) -> list:
    rows = conn.execute(
        """SELECT customer, SUM(CASE WHEN kind = 'order' THEN amount ELSE -amount END) AS due
           FROM entries WHERE shop_id = ?
           GROUP BY customer HAVING due > 0 ORDER BY due DESC""",
        (shop_id,),
    ).fetchall()
    return [{"customer": c, "due": d} for c, d in rows]


def last_order(shop_id: str, customer: str):
    customer = customer.strip().title()
    row = conn.execute(
        """SELECT amount, note FROM entries
           WHERE shop_id = ? AND customer = ? AND kind = 'order'
           ORDER BY id DESC LIMIT 1""",
        (shop_id, customer),
    ).fetchone()
    return {"amount": row[0], "note": row[1]} if row else None