"""Save three small CSV files to excel_pack/ for the spreadsheet exercises.

Run:  python scripts/make_excel_pack.py
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from run import connect  # noqa: E402

FILES = {
    "juice_store_5.csv": "SELECT week, product_id, units, price, on_deal, featured, margin_pct "
                         "FROM juice_sales WHERE store_id = 5 ORDER BY week, product_id",
    "juice_products.csv": "SELECT * FROM juice_products",
    "exam3_case.csv": "SELECT s.store_id, t.median_income, s.week, s.units, s.price, s.on_deal, "
                      "s.featured, s.margin_pct FROM juice_sales s JOIN juice_stores t USING (store_id) "
                      "WHERE s.product_id = 3 AND s.store_id <= 60 ORDER BY s.store_id, s.week",
}
out = ROOT / "excel_pack"
out.mkdir(exist_ok=True)
con = connect()
for name, sql in FILES.items():
    df = pd.read_sql(sql, con)
    df.to_csv(out / name, index=False)
    print(f"  excel_pack/{name:<20}{len(df):>7,} rows")
