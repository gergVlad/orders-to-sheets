# Orders to Sheets

A command-line tool that cleans orders from a CSV file and adds the new ones to Google Sheets.

![Orders in Google Sheets](docs/screenshot.png)

## What it does

- Converts US phone numbers to one format: `(212) 555-0101` → `+12125550101`
- Checks totals and dates
- Saves invalid rows to `errors.csv` with the reason for each one
- Skips orders that are already in the sheet, so it is safe to run again

## Setup

```bash
git clone https://github.com/gergVlad/orders-to-sheets.git
cd orders-to-sheets
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

1. Create a Google service account, enable the Google Sheets API, and download its JSON key.
2. Add these headers to the first row of your sheet: `order_id`, `customer`, `phone`, `total`, `created_at`.
3. Share the sheet with the service account email as an Editor.
4. Put the key path and the spreadsheet ID in `.env`.

## Usage

```bash
python main.py sample_orders.csv --dry-run
python main.py sample_orders.csv
```

```
Added: 5, skipped: 1, errors: 4
```

## Input format

The CSV file needs the columns `order_id`, `customer`, `phone`, `total` and `created_at`. Dates must be `YYYY-MM-DD`. Totals use US format, for example `$1,250.00`.

## Tests

```bash
pytest
```