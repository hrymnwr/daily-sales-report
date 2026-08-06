# Daily Sales Report

A Python pipeline that reads raw sales data from JSON files, cleans and enriches it, then outputs two dated CSV reports: a transactional detail report and a store summary report.

## Project Structure

```
daily-sales-report/
├── src/
│   ├── main.py                  # Entry point
│   ├── data/
│   │   ├── stores.json          # Store reference data
│   │   └── transactions.json    # Raw transaction data
│   ├── reporter/
│   │   ├── __init__.py
│   │   ├── cleaner.py           # Data cleaning and normalization
│   │   ├── json_loader.py       # JSON file loader
│   │   └── writer.py            # CSV report writer
│   └── output/                  # Generated reports (created at runtime)
```

## How It Works

1. **Load** — reads `stores.json` and `transactions.json` into memory.
2. **Clean** — resolves empty/null fields to `N/A`, strips currency symbols from revenue values, and coerces transaction counts to integers.
3. **Enrich** — joins each transaction to its store using `shop_id`, appending `shop_name` and `shop_city`.
4. **Aggregate** — rolls up per-store totals for units sold, revenue, and transaction count.
5. **Write** — outputs two dated CSV files to `src/output/`.

## Output Reports

Both reports are written to `src/output/` and named with today's date (e.g. `TransactionalDetailReport_2026-08-07.csv`).

### TransactionalDetailReport

One row per transaction, enriched with store details.

| Column | Description |
|---|---|
| `date` | Transaction date |
| `country` | Country code |
| `channel` | `online` or `in_store` |
| `category` | Product category |
| `units_sold` | Number of units sold |
| `revenue` | Cleaned revenue as a float |
| `transactions` | Number of transactions |
| `shop_name` | Store name (resolved from `shop_id`) |
| `shop_city` | Store city (resolved from `shop_id`) |

### StoreSummaryReport

One row per store, with aggregated totals.

| Column | Description |
|---|---|
| `shop_id` | Store identifier |
| `name` | Store name |
| `city` | Store city |
| `total_units_sold` | Sum of units sold across all transactions |
| `total_revenue` | Sum of revenue across all transactions |
| `total_transactions` | Sum of transaction counts |

## Getting Started

### Prerequisites

- Python 3.10+

### Setup

```bash
# Clone the repo
git clone <repo-url>
cd daily-sales-report

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate      # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Running the Report

```bash
cd src
python main.py
```

Reports will be written to `src/output/`. A `run.log` file is also created in `src/` with timestamped execution logs.

## Data Format

### stores.json

```json
[
  {
    "shop_id": "S100",
    "name": "Downtown Flagship",
    "city": "San Francisco"
  }
]
```

### transactions.json

```json
[
  {
    "date": "2024-03-01",
    "country": "US",
    "channel": "online",
    "category": "electronics",
    "shop_id": "S100",
    "units_sold": 150,
    "revenue": "123.45",
    "transactions": 80
  }
]
```

Revenue can be provided in various formats (`"$1,234.50"`, `"123.45"`, `null`, `""`) — the cleaner handles normalization automatically. Transactions with an unrecognized `shop_id` are still included in the detail report with `shop_name` and `shop_city` set to `N/A`.
