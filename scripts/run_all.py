import csv
import sqlite3
from pathlib import Path

sql_text = Path("sql/01_target_window_ranking.sql").read_text(encoding="utf-8")
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE target_scores (target_id TEXT, pathway TEXT, evidence_score REAL)")
rows = [
("T1", "DDR", 0.88),
("T2", "DDR", 0.64),
("T3", "PI3K", 0.91),
("T4", "PI3K", 0.52),
("T5", "IMMUNE", 0.77),
("T6", "IMMUNE", 0.41),
]
cur.executemany("INSERT INTO target_scores VALUES (?, ?, ?)", rows)
res = cur.execute(sql_text)
cols = [d[0] for d in res.description]
out_rows = res.fetchall()

out_path = Path("results/target_window_ranking.csv")
with out_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    w.writerows(out_rows)
print(f"Wrote {len(out_rows)} rows to {out_path}")
