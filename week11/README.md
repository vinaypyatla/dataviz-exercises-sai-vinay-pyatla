# Week 11 — Superstore Multi-page Dashboard

Expanded the two-page lecture app using the course's shared data loader and colour conventions.

- **Overview:** Over time, Where, Who. The new Where tab compares latest-year state profit margin on a USA choropleth (orange–white–blue, midpoint 0) and regional margin in a sorted horizontal bar chart.
- **Products:** Original sub-category and category × region diagnostic charts.
- **Discounts:** New Diagnose page with the required KPI band: discounted share of sales, discounted-line profit margin and gap vs full-price margin, and count of loss-making order lines.

All margins use sum(profit) / sum(sales), not a mean of individual line margins.

Run from the repository root:

```bash
pip install -r week11/requirements.txt
streamlit run week11/app.py
```

The app reads the original class-provided `data/superstore.csv` (9,994 order lines, 2014–2017). Source: [Superstore dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).

Deployment (optional for Week 11): choose this repository, branch `main`, and main file `week11/app.py` in Streamlit Community Cloud.
