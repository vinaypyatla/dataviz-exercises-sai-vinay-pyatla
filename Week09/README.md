# Week 09 — World Happiness Dashboard

The lecture dashboard is expanded with a second bar chart using a continuous diverging red-to-blue colour scale. The annotated midpoint is zero, meaning the mean happiness score of the 63 countries in the course dataset. Both charts respond to region selection; the top-N slider controls the ranking chart only. The comparison chart retains all selected countries and a fixed reference and colour scale.

## Run locally

From the repository root:

```bash
pip install -r Week09/requirements.txt
streamlit run Week09/app.py
```

Data: `data/world_happiness_2023.csv` (provided course dataset).

## Deploy

Visit https://share.streamlit.io/ and select this repository, branch `main`, and main file path `Week09/app.py`. Deploy and share the resulting public URL.
