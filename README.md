# Website Sessions - ETL + Dashboard

A small data pipeline using DuckDB and Parquet, ending with a Streamlit dashboard.

## Files

| File | What it does |
|------|--------------|
| `website_sessions.csv` | The raw data (714 rows) |
| `extract.py` | Reads the CSV and saves it as `extract.parquet` |
| `transform.py` | Cleans the data and saves it as `cleaned.parquet` |
| `dashboard.py` | Streamlit dashboard that reads `cleaned.parquet` using raw DuckDB SQL (no pandas) |

## What transform.py cleans

- Removes duplicate rows (714 rows -> 700 rows) using `DISTINCT`
- Removes extra spaces in `session_id` using `TRIM()`
- Splits `browser_os` into `browser` and `os` using `SPLIT_PART()`
- Fills the 21 missing `session_quality_score` values with the average using `COALESCE()`

## How to run

```
pip install -r requirements.txt

python extract.py
python transform.py
streamlit run dashboard.py
```

Run the commands inside this folder. The parquet files are already included,
so you can also skip straight to `streamlit run dashboard.py`.

## What the dashboard shows

- Filters: device type and store ID
- Total sessions, purchases, conversion rate, average duration, average quality score
- Charts: sessions by device, conversion rate by device, sessions by browser,
  sessions by OS, sessions per month, sessions by store
- A checkbox to show the first 50 raw rows
