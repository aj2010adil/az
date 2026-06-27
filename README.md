# DP-700 Sample Data Solution

This repository contains a small sample project aligned with DP-700 data solution design principles.

## Project overview

- `dp700_sample/pipeline.py`: simple ETL pipeline using CSV data
- `dp700_sample/data/sample_sales.csv`: sample sales data
- `dp700_sample/output/sales_summary.csv`: generated output by the pipeline
- `requirements.txt`: Python dependencies

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python dp700_sample/pipeline.py
```

## Run with saved state

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m dp700_sample.run_with_state
```

This will load any saved state from `dp700_sample/state.json`, run the pipeline, and persist the latest run metadata.

## DP-700 relevance

This small sample demonstrates:
- data ingestion from a source file
- data transformation and cleansing
- aggregation for analytical reporting
- output preparation for consumption by a data warehouse or analytics engine

For full Azure DP-700 solutions, this pipeline can be adapted to use Azure Data Factory, Azure Synapse, Azure SQL Database, and Azure Blob Storage.
