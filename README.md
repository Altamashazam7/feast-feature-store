# Feast Feature Store

A Feast-based automated feature store to streamline ML preprocessing workflows.

## Features
- Centralized feature definitions with Feast
- Automated materialization of feature views for training and serving
- Consistent online/offline feature retrieval, eliminating training-serving skew
- Reusable feature transformations across models

## Project Structure
```
feast-feature-store/
├── feature_repo/     # Feast repo: feature_store.yaml, entities, feature views
├── data/              # Sample source data (parquet/CSV)
└── src/               # Ingestion & materialization automation scripts
```

## Setup
```bash
pip install -r requirements.txt
cd feature_repo
feast apply
```

## Usage
```bash
# Materialize features into the online store
feast materialize-incremental $(date -u +"%Y-%m-%dT%H:%M:%S")

# Retrieve features for training
python src/get_training_data.py
```

## Status
🚧 Personal project — in progress.
