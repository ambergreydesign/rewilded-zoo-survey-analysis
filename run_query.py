"""
run_query.py
────────────
A simple interactive SQL runner so you can type queries and see results
without needing to install anything extra.

HOW TO RUN:
    python3 run_query.py

TYPE any SQL query, press Enter twice to run it, or type:
    .quit   → exit
    .tables → list available tables
    .cols1  → show survey1 columns
    .cols2  → show survey2 columns
"""

import sqlite3
import os

DB_PATH = "zoo_surveys.db"

if not os.path.exists(DB_PATH):
    print("Database not found. Run setup_database.py first.")
    exit(1)

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

def print_results(rows):
    if not rows:
        print("(no results)\n")
        return
    cols = rows[0].keys()
    widths = {c: max(len(c), max((len(str(r[c] or "")) for r in rows), default=0)) for c in cols}
    header = "  ".join(c.ljust(widths[c]) for c in cols)
    divider = "  ".join("-" * widths[c] for c in cols)
    print(header)
    print(divider)
    for row in rows:
        print("  ".join(str(row[c] or "").ljust(widths[c]) for c in cols))
    print(f"\n({len(rows)} row{'s' if len(rows) != 1 else ''})\n")

SHORTCUTS = {
    ".tables": "SELECT name FROM sqlite_master WHERE type='table'",
    ".cols1":  "PRAGMA table_info(survey1)",
    ".cols2":  "PRAGMA table_info(survey2)",
}

print("=" * 60)
print("  Zoo Survey SQL Explorer")
print("  Type .tables  .cols1  .cols2  .quit")
print("  Press Enter twice to run a query")
print("=" * 60)
print()

buffer = []
while True:
    try:
        line = input("sql> " if not buffer else "  -> ")
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")
        break

    if line.strip() == ".quit":
        print("Bye!")
        break
    elif line.strip() in SHORTCUTS:
        try:
            cursor.execute(SHORTCUTS[line.strip()])
            print_results(cursor.fetchall())
        except Exception as e:
            print(f"Error: {e}\n")
        buffer = []
    elif line.strip() == "" and buffer:
        query = " ".join(buffer).strip()
        buffer = []
        try:
            cursor.execute(query)
            print_results(cursor.fetchall())
        except Exception as e:
            print(f"Error: {e}\n")
    elif line.strip():
        buffer.append(line)

conn.close()
