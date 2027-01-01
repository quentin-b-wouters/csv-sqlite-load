import csv
import sqlite3
import sys

with open(sys.argv[1], newline="", encoding="utf-8") as source:
    rows = list(csv.reader(source))
if rows:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE imported (data TEXT)")
    db.executemany("INSERT INTO imported VALUES (?)", ((row[0],) for row in rows))
    print("| data |\n| --- |\n" + "\n".join(f"| {r[0]} |" for r in db.execute("SELECT data FROM imported")))
else:
    print("| data |\n| --- |")