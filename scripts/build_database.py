"""Build data/pricing.db: a SQLite database of real pricing data.

Run from the repo folder:   python scripts/build_database.py

It downloads three public datasets (about 62 MB), checks that each file is
exactly the version this course was written against, cleans up column names,
and loads everything into one database file. It also creates one small made-up
table (b2b_invoices), because companies do not publish their discount data.
"""
from __future__ import annotations

import hashlib
import sqlite3
import sys
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DB = ROOT / "data" / "pricing.db"
GH = "https://raw.githubusercontent.com"

# Each source is pinned to one commit, so the numbers never drift.
SOURCES = {
    "hotels.csv": (
        f"{GH}/rfordatascience/tidytuesday/16d1730d725ebda7d60573a4732284675c8b2447"
        "/data/2020/2020-02-11/hotels.csv",
        "7c2ae42a7353905ea136e5c2287f17c92c5435826598bfbb8491c6f0c7b1fc06",
    ),
    "orangeJuice.rda": (
        f"{GH}/cran/bayesm/453ae30857cf09a0c537f4deab64ed193493c8c9/data/orangeJuice.rda",
        "f1de7b212ee2503f719c54868eeecaa0bde477b7984cfaeeccf831c7dc96d4d3",
    ),
    "online_retail.csv": (
        f"{GH}/databricks/Spark-The-Definitive-Guide/fec0993e7d10521e948893e5296f1b69c420ef46"
        "/data/retail-data/all/online-retail-dataset.csv",
        "a2f79bbdd4463df6db8a3f5a50b9c980ae8f645a370bf5e2c0d6097f9e817b05",
    ),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def download(name: str) -> Path:
    url, expected = SOURCES[name]
    path = RAW / name
    if path.exists() and sha256(path) == expected:
        print(f"  {name}: already downloaded")
        return path
    print(f"  {name}: downloading ...", flush=True)
    try:
        urllib.request.urlretrieve(url, path)
    except Exception as err:
        sys.exit(
            f"\nCould not download {name} ({err}).\n"
            f"Open this link in a browser, save the file as data/raw/{name}, "
            f"then run this script again:\n{url}"
        )
    if sha256(path) != expected:
        path.unlink()
        sys.exit(f"\n{name} arrived damaged or changed. Run the script again.")
    return path


# --------------------------------------------------------------- juice tables
# Name, brand, ounces, tier. Tier is this course's own label, not in the source.
JUICE = [
    (1, "Tropicana Premium 64oz", "Tropicana Premium", 64, "premium"),
    (2, "Tropicana Premium 96oz", "Tropicana Premium", 96, "premium"),
    (3, "Florida's Natural 64oz", "Florida's Natural", 64, "premium"),
    (4, "Tropicana 64oz", "Tropicana", 64, "national"),
    (5, "Minute Maid 64oz", "Minute Maid", 64, "national"),
    (6, "Minute Maid 96oz", "Minute Maid", 96, "national"),
    (7, "Citrus Hill 64oz", "Citrus Hill", 64, "national"),
    (8, "Tree Fresh 64oz", "Tree Fresh", 64, "national"),
    (9, "Florida Gold 64oz", "Florida Gold", 64, "national"),
    (10, "Dominick's 64oz", "Dominick's", 64, "store brand"),
    (11, "Dominick's 128oz", "Dominick's", 128, "store brand"),
]


def juice(con: sqlite3.Connection) -> None:
    import rdata

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        obj = rdata.read_rda(str(download("orangeJuice.rda")))["orangeJuice"]
    sales, demo = obj["yx"].reset_index(drop=True), obj["storedemo"]

    products = pd.DataFrame(
        JUICE, columns=["product_id", "product_name", "brand", "size_oz", "tier"]
    )
    products.to_sql("juice_products", con, index=False, if_exists="replace")

    # Income is stored as a log in the source. Race and gender columns are left
    # out on purpose: they have no place in a pricing decision.
    pd.DataFrame(
        {
            "store_id": demo["STORE"].astype(int),
            "median_income": np.exp(demo["INCOME"].astype(float)).round(0).astype(int),
            "college_share": demo["EDUC"].astype(float).round(4),
            "large_household_share": demo["HHLARGE"].astype(float).round(4),
            "miles_to_warehouse_store": demo["SSTRDIST"].astype(float).round(2),
        }
    ).to_sql("juice_stores", con, index=False, if_exists="replace")

    size = products.set_index("product_id")["size_oz"]
    pid = sales["brand"].astype(int)
    ounces = np.exp(sales["logmove"].astype(float))  # source volume is log ounces
    per_oz = sales[[f"price{i}" for i in range(1, 12)]].to_numpy(float)
    price_oz = per_oz[np.arange(len(sales)), pid.to_numpy() - 1]
    pack = pid.map(size).to_numpy(float)
    out = pd.DataFrame(
        {
            "store_id": sales["store"].astype(int),
            "product_id": pid,
            "week": sales["week"].astype(int),
            "units": np.rint(ounces / pack).astype(int),
            "price": (price_oz * pack).round(2),
            "on_deal": sales["deal"].astype(int),
            "featured": (sales["feat"].astype(float) > 0).astype(int),
            "margin_pct": sales["profit"].astype(float).round(2),
        }
    )
    out.to_sql("juice_sales", con, index=False, if_exists="replace")
    con.execute("CREATE INDEX ix_juice ON juice_sales(store_id, product_id, week)")


# --------------------------------------------------------------- hotel table
def hotels(con: sqlite3.Connection) -> None:
    h = pd.read_csv(download("hotels.csv"))
    arrival = pd.to_datetime(
        h["arrival_date_year"].astype(str)
        + "-" + h["arrival_date_month"]
        + "-" + h["arrival_date_day_of_month"].astype(str),
        format="%Y-%B-%d",
    )
    pd.DataFrame(
        {
            "booking_id": np.arange(1, len(h) + 1),
            "hotel": h["hotel"],
            "is_canceled": h["is_canceled"],
            "status": h["reservation_status"],
            "lead_time_days": h["lead_time"],
            "booked_on": (arrival - pd.to_timedelta(h["lead_time"], unit="D")).dt.strftime("%Y-%m-%d"),
            "arrival_date": arrival.dt.strftime("%Y-%m-%d"),
            "nights": h["stays_in_weekend_nights"] + h["stays_in_week_nights"],
            "adults": h["adults"],
            "children": h["children"].fillna(0).astype(int),
            "country": h["country"],
            "market_segment": h["market_segment"],
            "customer_type": h["customer_type"],
            "deposit_type": h["deposit_type"],
            "room_type": h["reserved_room_type"],
            "adr": h["adr"],
        }
    ).to_sql("hotel_bookings", con, index=False, if_exists="replace")


# --------------------------------------------------------------- shop table
def shop(con: sqlite3.Connection) -> None:
    r = pd.read_csv(
        download("online_retail.csv"),
        dtype={"InvoiceNo": str, "StockCode": str, "CustomerID": "Int64"},
        encoding="utf-8", encoding_errors="replace",
    )
    when = pd.to_datetime(r["InvoiceDate"], format="%m/%d/%Y %H:%M")
    pd.DataFrame(
        {
            "invoice_no": r["InvoiceNo"],
            "stock_code": r["StockCode"],
            "description": r["Description"].str.strip(),
            "quantity": r["Quantity"],
            "invoice_date": when.dt.strftime("%Y-%m-%d"),
            "unit_price": r["UnitPrice"],
            "customer_id": r["CustomerID"],
            "country": r["Country"],
        }
    ).to_sql("shop_lines", con, index=False, if_exists="replace")
    con.execute("CREATE INDEX ix_shop ON shop_lines(stock_code)")


# --------------------------------------------------------------- made-up table
def b2b(con: sqlite3.Connection) -> None:
    """PRACTICE DATA, INVENTED for this course and shipped with the repo."""
    pd.read_csv(ROOT / "data" / "b2b_invoices.csv").to_sql(
        "b2b_invoices", con, index=False, if_exists="replace"
    )


EXPECTED = {"juice_products": 11, "juice_stores": 83, "juice_sales": 106139,
            "hotel_bookings": 119390, "shop_lines": 541909, "b2b_invoices": 2400}


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    DB.unlink(missing_ok=True)
    print("Building data/pricing.db")
    con = sqlite3.connect(DB)
    for step in (juice, hotels, shop, b2b):
        step(con)
    con.commit()
    print("\nTables ready:")
    for table, rows in EXPECTED.items():
        got = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        note = "" if got == rows else f"   <- expected {rows:,}. Run the script again."
        print(f"  {table:<16}{got:>9,} rows{note}")
    con.close()
    print('\nDone. Next, try:  python run.py "SELECT * FROM juice_products"')


if __name__ == "__main__":
    main()
