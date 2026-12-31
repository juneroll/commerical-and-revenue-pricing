# The data

`python scripts/build_database.py` creates `data/pricing.db`, a SQLite database with six tables. Five hold real data. One is invented, and says so.

## Where it comes from

| Tables | What it is | Source | Terms |
|---|---|---|---|
| `juice_products`, `juice_stores`, `juice_sales` | Weekly orange juice sales at 83 Dominick's supermarkets in Chicago, about 1990 to 1992 | James M. Kilts Center, University of Chicago Booth, through the `bayesm` R package | **Academic research only.** Credit the Kilts Center |
| `hotel_bookings` | 119,390 bookings at two hotels in Portugal, stays from July 2015 to August 2017 | Antonio, de Almeida and Nunes, *Data in Brief* 22 (2019) | CC BY 4.0 |
| `shop_lines` | 541,909 receipt lines from a UK online gift shop, December 2010 to December 2011 | Chen, UCI Machine Learning Repository (2015) | CC BY 4.0 |
| `b2b_invoices` | 2,400 invoices from a company that does not exist | Invented for this course | Use it freely |

**Never commit the data to GitHub.** The `.gitignore` file already blocks it. The juice data may only be used for academic work, and employers notice when a candidate publishes data they had no right to share. Publish your code and your findings.

## What the columns mean

**juice_sales**, one row per store, product and week

| Column | Meaning |
|---|---|
| `store_id`, `product_id`, `week` | What identifies the row. Weeks run from 40 to 160. Some stores are missing some weeks |
| `units` | Cartons sold |
| `price` | Shelf price per carton, in dollars |
| `on_deal` | 1 if there was an in-store coupon or deal |
| `featured` | 1 if it was featured in an ad |
| `margin_pct` | Gross margin, as a percent of price |

**juice_products**: `product_id`, `product_name`, `brand`, `size_oz`, `tier`. The tier labels are this course's own.

**juice_stores**: `store_id`, `median_income` (dollars, 1990 census), `college_share`, `large_household_share` (5 or more people), `miles_to_warehouse_store`. The source also has columns on ethnicity and on women's employment. They are left out on purpose; Chapter 6 explains why.

**hotel_bookings**, one row per booking

| Column | Meaning |
|---|---|
| `is_canceled` | 1 if the booking was canceled or the guest never came |
| `status` | Check-Out, Canceled or No-Show |
| `lead_time_days` | Days between booking and arrival |
| `booked_on`, `arrival_date`, `nights` | When it was made, when the stay starts, how long it lasts |
| `market_segment` | How the booking came in. TA is travel agent, TO is tour operator |
| `deposit_type` | Handle with care. See the trap in Chapter 5 |
| `adr` | Average daily rate: price per night, in euros |

**shop_lines**, one row per product on a receipt: `invoice_no` (starts with C if canceled), `stock_code`, `description`, `quantity` (negative for returns), `invoice_date`, `unit_price` (pounds), `customer_id` (often missing), `country`. Some codes, such as POST, are fees and not products.

**b2b_invoices**, one row per invoice: `list_price` and `unit_cost` are per unit. `invoice_discount`, `volume_rebate`, `early_payment_discount` and `freight_absorbed` are dollar totals for the whole invoice.
