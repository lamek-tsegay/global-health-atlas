# Global Health Atlas

A small **data engineering + analytics** project that builds a merged, country-level dataset by joining:

- **WHO COVID-19 data (2022)**: cases, deaths, and vaccination coverage
- **CIA World Factbook indicators (2022)**: population, life expectancy, literacy, internet access, etc.

The goal is to provide a reproducible pipeline to **ingest → normalize → join → analyze** global health signals.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

health-atlas build
health-atlas analyze
```

Outputs:
- `data/processed/merged_health_2022.csv`
- `reports/summary.md`
- `reports/correlation_heatmap.png`

## CLI

### Build merged dataset

```bash
health-atlas build \
  --who data/raw/who_covid_data_2022.json \
  --cia data/raw/cia_world_factbook_2022.json \
  --out data/processed/merged_health_2022.csv
```

### Run analysis

```bash
health-atlas analyze \
  --csv data/processed/merged_health_2022.csv \
  --report reports/summary.md
```

## Notes

- Joining country names across sources is messy. This repo uses:
  1. a small alias table for common mismatches (e.g., "United States of America" → "United States")
  2. a canonicalization step (lowercase + strip punctuation)
  3. a best-effort exact match on canonical names

If you want stronger matching later, you can swap in fuzzy matching or an ISO-country-code mapping.

## License

MIT
