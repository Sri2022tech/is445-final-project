import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title = "Iowa Unemployment Trends", layout = "wide")

st.title("How Has Unemployment Changed in Iowa?")
st.write("By Sri Chirumanilla")

st.write("Exploring unemployment trends across Iowa from 2000 to 2026.")

df = pd.read_csv("iowa_local_area_unemployment_statistics_969_rows.csv")
df["report_month"] = pd.to_datetime(df["report_month"])
df["year"] = df["report_month"].dt.year
df["month"] = df["report_month"].dt.month
data = df[df["is_seasonally_adjusted"] == False].copy()

st.header("Iowa Unemployment Over Time")

st.write("Explore how unemployment rates have changed across different areas of Iowa.")

area = st.selectbox("Select an Area Type", data["area_type"].unique())

chart_data = data[data["area_type"] == area].groupby("year", as_index = False)["unemployment_rate"].mean()

chart = alt.Chart(chart_data).mark_line(point = True).encode(
   x = alt.X("year:O", title = "Year"),
   y = alt.Y("unemployment_rate:Q", title = "Average Unemployment Rate (%)"),
   tooltip = ["year", "unemployment_rate"]
).properties(
  height = 400,
  title = "Average Unemployment Rate Over Time"
)

st.altair_chart(chart, use_container_width = True)
