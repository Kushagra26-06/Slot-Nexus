import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "slotwise.db"
OUT_PATH = Path(__file__).parent / "slotwise_mysql_dump.sql"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

tables = ["users", "vehicles", "parking_slots", "reservations"]
lines = [
    "-- SlotWise MySQL Workbench Export",
    "CREATE DATABASE IF NOT EXISTS slotwise_db;",
    "USE slotwise_db;",
    "",
]

for table in tables:
    cur.execute(f"PRAGMA table_info({table});")
    cols_info = cur.fetchall()
    if not cols_info:
        continue

    col_names = [c[1] for c in cols_info]
    cur.execute(f"SELECT * FROM {table};")
    rows = cur.fetchall()

    lines.append(f"-- Table: {table} ({len(rows)} rows)")
    lines.append(f"DROP TABLE IF EXISTS `{table}`;")

    col_defs = []
    for cid, name, ctype, notnull, dflt, pk in cols_info:
        mysql_type = "TEXT"
        u = (ctype or "").upper()
        if "INT" in u:
            mysql_type = "INT"
        elif "FLOAT" in u or "REAL" in u:
            mysql_type = "DOUBLE"
        elif "BOOL" in u:
            mysql_type = "TINYINT(1)"
        elif "DATETIME" in u:
            mysql_type = "DATETIME"
        elif "VARCHAR" in u:
            mysql_type = u
        pk_str = " PRIMARY KEY" if pk else ""
        col_defs.append(f"  `{name}` {mysql_type}{pk_str}")

    lines.append(f"CREATE TABLE `{table}` (\n" + ",\n".join(col_defs) + "\n);")

    if rows:
        cols_sql = ", ".join(f"`{c}`" for c in col_names)
        for row in rows:
            vals = []
            for v in row:
                if v is None:
                    vals.append("NULL")
                elif isinstance(v, (int, float)):
                    vals.append(str(v))
                else:
                    escaped = str(v).replace("\\", "\\\\").replace("'", "\\'")
                    vals.append(f"'{escaped}'")
            lines.append(f"INSERT INTO `{table}` ({cols_sql}) VALUES ({', '.join(vals)});")
    lines.append("")

conn.close()
OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
print(f"Exported to {OUT_PATH}")
