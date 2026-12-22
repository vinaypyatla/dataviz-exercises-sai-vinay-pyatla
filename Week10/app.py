"""Week 10 — CO₂ Emissions Explorer: interactive filters and KPI exercise."""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="CO₂ Emissions Explorer", page_icon="🌱", layout="wide")

@st.cache_data
def load_data():
    path = Path(__file__).resolve().parent.parent / "data" / "co2_emissions.csv"
    return pd.read_csv(path)

df = load_data()
st.title("CO₂ Emissions Explorer")
st.caption("Compare selected countries' emissions over time · Course dataset: 2000–2022")

with st.sidebar:
    st.header("Filters")
    regions = ["All regions"] + sorted(df["Region"].unique().tolist())
    region = st.selectbox("Region", regions)
    available = df if region == "All regions" else df[df["Region"].eq(region)]
    options = sorted(available["Country"].unique().tolist())
    defaults = [c for c in ["China", "United States", "India", "Germany"] if c in options]
    countries = st.multiselect("Countries", options, default=defaults or options[:3],
                               key=f"countries_{region}")
    first, last = st.slider("Year range", int(df["Year"].min()), int(df["Year"].max()),
                            (int(df["Year"].min()), int(df["Year"].max())))
    metric = st.radio("Chart metric", ["Total CO₂ (Mt)", "CO₂ per capita"])

if not countries:
    st.warning("Select at least one country.")
    st.stop()

filtered = df[df["Country"].isin(countries) & df["Year"].between(first, last)].copy()
if filtered.empty:
    st.warning("No records match the selected countries and year range.")
    st.stop()

# KPIs use total emissions in Mt, independent of the chart metric.
# The percentage change compares like-for-like: selected countries, first and last year.
start_year, end_year = int(filtered["Year"].min()), int(filtered["Year"].max())
start_rows = filtered[filtered["Year"].eq(start_year)]
end_rows = filtered[filtered["Year"].eq(end_year)]
start_total = start_rows["CO2_Mt"].sum()
end_total = end_rows["CO2_Mt"].sum()
pct_change = (end_total / start_total - 1) * 100 if start_total else None
leader = end_rows.loc[end_rows["CO2_Mt"].idxmax()]
st.caption(f"{len(countries)} selected countries · {len(filtered)} observations · {start_year}–{end_year}")

k1, k2, k3 = st.columns(3)
k1.metric(f"Total CO₂ in {end_year}", f"{end_total:,.1f} Mt")
k2.metric(f"Change {start_year}–{end_year}",
          f"{pct_change:+.1f}%" if pct_change is not None else "N/A")
k3.metric(f"Highest emitter in {end_year}", leader["Country"],
          f'{leader["CO2_Mt"]:,.1f} Mt', delta_color="off")
st.caption("KPI totals and highest emitter use absolute CO₂ (Mt), even when charts show per-capita emissions.")

y = "CO2_Mt" if metric == "Total CO₂ (Mt)" else "CO2_per_capita"
label = "CO₂ emissions (Mt)" if y == "CO2_Mt" else "CO₂ per capita"
left, right = st.columns([1.3, 1])

with left:
    line = px.line(filtered.sort_values("Year"), x="Year", y=y, color="Country",
                   color_discrete_sequence=px.colors.qualitative.Safe,
                   labels={y: label, "Year": "", "Country": ""},
                   title=f"{metric} over time", template="plotly_white", markers=True)
    line.update_xaxes(showgrid=False)
    line.update_layout(legend=dict(orientation="h", y=-.2))
    st.plotly_chart(line, use_container_width=True)

with right:
    latest = end_rows.sort_values(y)
    bar = px.bar(latest, x=y, y="Country", orientation="h",
                 title=f"{metric} ranking in {end_year}", template="plotly_white",
                 labels={y: label, "Country": ""}, color_discrete_sequence=["#2E75B6"])
    bar.update_xaxes(rangemode="tozero")
    bar.update_yaxes(showgrid=False)
    st.plotly_chart(bar, use_container_width=True)
