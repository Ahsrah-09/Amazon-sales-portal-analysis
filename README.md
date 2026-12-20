# Amazon India Sales: Data Cleaning and Business Analysis

An end-to-end analysis of **128,975 Amazon India sale records** (31 March to 29 June 2022, a fashion seller). The notebook cleans every column with a case-by-case assessment, normalises state and city names, removes duplicates, and answers six business questions about categories, products, cities and fulfilment, with presentation-style charts. A corrected analysis script is included because the notebook's revenue still counts cancelled orders.

## Dataset

`Amazon Sale Report.csv`, 128,975 rows and 24 columns (the last, `Unnamed: 22`, is empty). The file is inside the zip in the repository.

| Column | Description |
|---|---|
| `Order ID`, `Date` | Order identifier; order date (`MM-DD-YY`) |
| `Status`, `Courier Status` | 13 order statuses; Shipped, Unshipped, Cancelled |
| `Fulfilment`, `fulfilled-by` | Amazon (69.5%) or Merchant (30.5%, Easy Ship) |
| `Category`, `SKU`, `Style`, `Size`, `ASIN` | Product details (9 categories, 7,190 ASINs) |
| `Qty`, `Amount` | Units and amount in INR |
| `ship-city`, `ship-state`, `ship-postal-code` | Delivery location |
| `promotion-ids`, `B2B`, `currency` | Promotions, business order flag, currency (INR only) |

## What the notebook does

1. **Missing values, column by column:** `Courier_Status` filled with `Unknown`, `Amount` with 0, `Currency` with `INR`, promotions with `No Promo`, address fields with `Unknown` or 0, `fulfilled_by` with `FBA`. A check confirms `Amount` and `Currency` are missing in exactly the same 7,795 rows.
2. **Standardises text:** strips spaces and upper-cases IDs, SKUs, categories and cities; converts `Date` to datetime and adds a `month` column.
3. **Normalises geography:** fixes state abbreviations and spellings (for example `ORISSA` to `ODISHA`, `RJ` to `RAJASTHAN`), and merges the spellings of Bangalore, New Delhi and Puducherry.
4. **Removes 6 duplicate rows** and the redundant `fulfilled_by` column.
5. **Answers six questions** with charts: top categories, top 20 products by quantity and by revenue, top 20 cities by orders and by revenue, and fulfilment by Amazon against Merchant, plus a shipping overview.

## Results from the notebook

| Question | Answer |
|---|---|
| Top categories by revenue | **Set** INR 39.2 M, **Kurta** 21.3 M, **Western Dress** 11.2 M |
| Top products by quantity | 20 ASINs: 8 Western Dress, 8 Set, 4 Kurta (best: 661 units) |
| Top products by revenue | Only Set (10) and Western Dress (10) |
| Top cities by orders | **Bangalore** 13,342, Hyderabad 9,092, Mumbai 7,122 |
| Fulfilment | Amazon 89,692 (69.5%), Merchant 39,277 (30.5%) |

## Corrected results

These figures come from `analyze_sales.py`, which excludes cancelled orders. They are extra analysis I computed and differ from the notebook.

| Measure | Notebook | Corrected |
|---|---|---|
| Total revenue | INR 78.6 M | **INR 71.7 M** (notebook overstates by 9.7%) |
| Set / Kurta revenue | 39.2 M / 21.3 M | 35.7 M / 19.4 M |
| Top city by revenue | Bangalore | Bangalore, **7.6 M** (10.5% of net revenue) |
| Top 5 cities' share of revenue | not computed | **32.8%** (Bangalore, Hyderabad, Mumbai, New Delhi, Chennai) |
| Cancelled share of rows | not computed | **14.2%** |
| Cancellation rate | not computed | Merchant **17.5%**, Amazon **12.8%** |
| Net revenue by month | not computed | April 26.2 M, May 24.0 M, June 21.4 M (**18.5% fall**) |

The notebook's conclusion that fulfilment is evenly spread across cities holds: Amazon's share of orders in the top 20 cities ranges only from 65.9% to 74.6%.

![Category revenue](assets/category_revenue.png)
![Monthly revenue](assets/monthly_revenue.png)

## Known issues in the original notebook

- **Cancelled orders still carry revenue.** 10,766 of the 18,329 cancelled rows have an `Amount`, worth INR 6.9 million, so every revenue figure is inflated (INR 78.6 M against 71.7 M). Units are inflated too: 5,631 cancelled rows have `Qty` above zero.
- **The shipment table is misaligned.** One column of order counts is sorted differently from the table it is pasted into, so rows show the wrong numbers (for example Unshipped by Amazon shows 6,872 orders; the true count is 6,157). The 6,872 is really the count of blank courier statuses, all Merchant orders.
- **Copy-paste check.** The second question in the `fulfilled_by` check repeats the Merchant test, so the "Amazon equals FBA" claim is not actually tested (it happens to be true).
- **`Amount` filled with 0** also zeroes the 229 non-cancelled orders whose amount is missing, so their revenue is lost (a small effect).
- **Postal codes become text like `560085.0`.** Converting the float with `astype(str)` keeps the `.0`, and the 33 missing codes become `0.0`.
- **City cleaning is partial.** Only Bangalore, New Delhi and Puducherry are merged (the notebook says this is for demonstration), so Delhi neighbourhood strings such as `JOSHI ROAD KAROL BAGH NEW DELHI` remain as separate cities.
- **Environment issues:** Colab path `/content/...`, Windows-style output paths (`Data out\\` and `img\\`) that fail on Linux or macOS, `inplace=True` on a column (a pandas warning that stops working in pandas 3), and unused plotly imports.

## How to run

```bash
git clone https://github.com/<your-username>/amazon-sales-portal-analysis.git
cd amazon-sales-portal-analysis
pip install -r requirements.txt
unzip "Amazon Sales.zip"                     # gives Amazon Sale Report.csv
python analyze_sales.py "Amazon Sale Report.csv"
jupyter notebook "Amazon_Sales(portal).ipynb"
```

Create `Data out/` and `img/` folders (or change the paths) before running the notebook's save cells.

## Files

| File | Purpose |
|---|---|
| `Amazon_Sales(portal).ipynb` | Original notebook (from the Skillit repository) |
| `analyze_sales.py` | Corrected analysis (no cancelled revenue, correct shipment table, clean postal codes) |
| `Project_Report.pdf` | Full project report |
| `assets/` | Charts used in this README |

## License

MIT
