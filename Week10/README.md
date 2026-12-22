# Week 10 — CO₂ Emissions Explorer

The lecture dashboard now has the required KPI row above its interactive charts:
- Total CO₂ (Mt) across selected countries in the last selected year.
- Percentage change in the same total from the first to last selected year.
- Country with the highest absolute emissions in the last selected year.

The region selector narrows the available countries. Both charts respond to country, year range and metric filters; the KPIs always describe absolute CO₂ in Mt.

Run from the repository root:

```bash
pip install -r Week10/requirements.txt
streamlit run Week10/app.py
```

For Streamlit Community Cloud, choose this repository, branch `main`, and main file `Week10/app.py`. The app uses the existing `data/co2_emissions.csv`.
