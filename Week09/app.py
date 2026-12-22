from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="World Happiness Dashboard", page_icon="🌍", layout="wide")
df = pd.read_csv(Path(__file__).resolve().parent.parent / "data" / "world_happiness_2023.csv")
df.columns = ["Country", "Region", "Score", "GDP", "Social_Support", "Life_Expectancy", "Freedom", "Generosity", "Corruption"]
global_mean = df["Score"].mean()

st.title("🌍 World Happiness Dashboard")
st.caption("World Happiness Report 2023 | Course dataset")
with st.sidebar:
    st.header("Filters")
    region = st.selectbox("Region", ["All Regions"] + sorted(df["Region"].unique().tolist()))
    top_n = st.slider("Show top N countries", 5, 25, 15)

filtered = df if region == "All Regions" else df[df["Region"] == region]
ranked = filtered.nlargest(top_n, "Score").sort_values("Score")
a, b, c = st.columns(3)
a.metric("Countries", len(filtered))
b.metric("Average score", f"{filtered['Score'].mean():.2f}", f"{filtered['Score'].mean()-global_mean:+.2f} vs global")
c.metric("Happiest country", ranked.iloc[-1]["Country"])

fig = px.bar(ranked, x="Score", y="Country", orientation="h",
             title=f"Top {len(ranked)} happiest countries — {region}",
             labels={"Score": "Happiness score (0–10)", "Country": ""},
             template="plotly_white")
fig.update_layout(xaxis_range=[0, 10], height=max(400, len(ranked)*28))
st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Happiness relative to the global average")
# Keep the reference and colour limits fixed across region selections.
comparison = filtered.assign(Difference=filtered["Score"] - global_mean).sort_values("Difference")
limit = float((df["Score"] - global_mean).abs().max())
fig2 = px.bar(comparison, x="Difference", y="Country", orientation="h",
              color="Difference", color_continuous_scale="RdBu",
              color_continuous_midpoint=0, range_color=[-limit, limit],
              labels={"Difference": "Difference from global mean (points)", "Country": ""},
              hover_data={"Score": ":.3f", "Region": True}, template="plotly_white")
fig2.add_vline(x=0, line_dash="dash", line_color="black")
fig2.add_annotation(x=0, y=1.02, xref="x", yref="paper",
                    text=f"Midpoint: 0 = global mean ({global_mean:.2f})",
                    showarrow=False)
fig2.update_layout(height=max(450, len(comparison)*25), margin=dict(t=65),
                   xaxis_range=[-limit*1.05, limit*1.05])
st.plotly_chart(fig2, use_container_width=True)
st.caption(f"Red = below average; blue = above average. Reference: unweighted mean of all {len(df)} countries in the course dataset. The second chart includes all countries in the selected region.")
