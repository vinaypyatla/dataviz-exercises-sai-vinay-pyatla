"""Diagnose: How do discounts affect profit? (Week 11 KPI exercise.)"""
import streamlit as st
# Streamlit Cloud can run a page with app_pages/ as its import root.
# Add the repository root and use an explicit package import.
import sys
from pathlib import Path

REPO_ROOT = str(Path(__file__).resolve().parents[2])
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)
from week11.utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"
discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]
total_sales = df['sales'].sum()

# Sales-weighted measures, not the percentage of order lines or mean of line margins.
share = discounted['sales'].sum() / total_sales
discounted_margin = kpis(discounted)['margin']
full_price_margin = kpis(full_price)['margin']
margin_gap = 100 * (discounted_margin - full_price_margin)
loss_lines = int(df['profit'].lt(0).sum())

st.title("How do discounts affect profit?")
st.caption(f"All Superstore order lines, {period}. Discounted lines have discount > 0; full-price lines have discount = 0.")

c1, c2, c3 = st.columns(3)
c1.metric("Share of sales at a discount", f"{share:.1%}", border=True)
c2.metric("Margin on discounted lines", f"{discounted_margin:.1%}",
          f"{margin_gap:+.1f} pts vs full price", border=True,
          delta_color='blue' if margin_gap >= 0 else 'orange')
c3.metric("Loss-making order lines", f"{loss_lines:,}", border=True)
st.caption(f"Full-price margin: {full_price_margin:.1%}. Margin = total profit ÷ total sales. "
           "Loss-making lines have profit < 0.")
