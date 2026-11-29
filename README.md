# ARGUS // CSV Diff & Anomaly Engine

A lightweight data-auditing and anomaly-detection tool built with Python and Flask. Compares baseline and target CSV datasets in memory to flag field-level mutations, added or removed rows, and duplicate primary keys without retaining uploaded files.

## Capabilities
- **Field-Level Mutation Detection:** Indexes rows by a configurable primary key and compares column values to highlight exact `before` and `after` changes.
- **Row Delta Tracking:** Uses Python set operations to isolate newly added records and missing/deleted records.
- **Duplicate Key Collision Alerts:** Flags repeated primary keys in both baseline and target files before comparison.
- **Zero-Retention Web Interface (`app.py`):** Processes uploaded CSVs in RAM via `io.StringIO` and exports downloadable `anomaly_report.json` logs.
- **Standalone CLI (`argus.py`):** Run automated diffs directly from the terminal and generate structured JSON audit reports.

## Project Structure
- `argus.py` — Core CSV indexing, set-diff engine, and CLI entrypoint
- `app.py` — Flask web server (in-memory CSV parsing & report rendering)
- `templates/index.html` — High-contrast ledger UI and JSON exporter
- `old_records.csv` — Sample baseline dataset for testing
- `new_records.csv` — Sample target dataset with deliberate anomalies
- `requirements.txt` — Python dependencies (`Flask`, `Gunicorn`)
- `Procfile` — Production WSGI server command

## Run Locally

1. Clone the repository: `git clone [https://github.com/ayzhh/argus.git](https://github.com/ayzhh/argus.git) && cd argus`
2. Install dependencies & run the web UI: `pip install -r requirements.txt && python app.py`
3. Open `[http://127.0.0.1:5000](http://127.0.0.1:5000)` in your browser.
4. Or run via terminal CLI: `python argus.py old_records.csv new_records.csv id`
