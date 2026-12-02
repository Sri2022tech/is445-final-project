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

st.write(
   "Unemployment is an important way to know how the economy is doing. "
   "It measures the percentage of people in the labor force who are not working but are actively looking for a job. "
   "Iowa's unemployment rate has changed a lot since 2000, especially during major economic events. "
   "Looking at these changes can help us know how the economy has affected workers across different parts of Iowa."
)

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

st.header("The Impact of the 2008 Recession")

st.write("Iowa's unemployment rate increased during the 2008 recession. "
        "The graph below shows how unemployment changed between 2007 and 2012.")

recession_data = data[(data["area_type"] == "State") & (data["year"].between(2007,2012))].groupby("year", as_index = False)["unemployment_rate"].mean()

recession_chart = alt.Chart(recession_data).mark_bar().encode(
   x = alt.X("year:O", title = "Year"),
   y = alt.Y("unemployment_rate:Q", title = "Average Unemployment Rate (%)"),
   tooltip = ["year", "unemployment_rate"]
).properties(
  height = 300,
  title = "Iowa Unemployment During the 2008 Recession"
)

st.altair_chart(recession_chart, use_container_width = True)

st.write(
   "The 2008 recession had a major impact on Iowa's job market. "
   "Before the recession, unemployment was low, but it increased a lot in 2009 as the economy struggled. "
   "Iowa's average unemployment rate reached around 6.5% in 2009 before slowly decreasing over the following years. "
   "This shows how economic downturns can affect workers even after the recession begins to end."
)

st.header("The Impact of COVID-19 in 2020")

st.write("Unemployment increased a lot in Iowa during the COVID-19 pandemic. "
        "The graph below shows how the unemployment rate changed each month in 2020.")

covid_data = data[(data["area_type"] == "State") & (data["year"] == 2020)].sort_values("month")

covid_chart = alt.Chart(covid_data).mark_line(point = True).encode(
   x = alt.X("month:O", title = "Month"),
   y = alt.Y("unemployment_rate:Q", title = "Average Unemployment Rate (%)"),
   tooltip = ["month", "unemployment_rate"]
).properties(
  height = 300,
  title = "Iowa Monthly Unemployment Rate in 2020"
)

st.altair_chart(covid_chart, use_container_width = True)

st.write(
   "The COVID-19 pandemic caused another major change in Iowa's unemployment rate in 2020. "
   "The unemployment rate increased a lot in April, reaching almost 11%. "
   "After April, the rate slowly decreased as businesses reopened and more people returned to work. "
   "Compared to the 2008 recession, the increase in unemployment during COVID-19 was way quicker, but the recovery also happened way faster. "
   "These two events show how different economic challenges can affect Iowa's workers in different ways."
)

st.header("Data Sources")

st.write("All three visualizations were created by me using the Iowa Local Area Unemployment Statistics dataset published by the State of Iowa.")

st.write("Dataset link: https://catalog.data.gov/dataset/iowa-local-area-unemployment-statistics")

st.write("Visualization Code: https://github.com/Sri2022tech/is445-final-project/blob/main/app.py")


