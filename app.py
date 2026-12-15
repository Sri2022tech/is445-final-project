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
   "Unemployment is a very important way to understand how the economy is doing. "
   "It is a way to measure the percentage of people in the labor force who aren't working right now but are still looking for a job. "
   "Iowa's unemployment rate changed over time. The rate really changed during major economic events like the 2008 recession and the COVID-19 pandemic. "
   "However, unemployment is only one part of truly understanding the economy. "
   "This project explores how unemployment in Iowa has changed since 2000 and how these changes are related to the state's overall economic performance. "
   "We can better understand how major events have affected Iowa's economy and workers by comparing unemployment rates with other economic data. "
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

st.header("Iowa's Economy Over Time")

st.write(
   "Gross Domestic Product or GDP measures the total value of goods and services that are produced in an economy. "
   "When we look at Iowa's GDP, it can help us understand how the state's economy has changed over time. "
   "To see how the economic performance and the job market are related, we can compare these changes with unemployment trends. "
)

gdp = pd.read_csv("IARGSP.csv")
gdp["observation_date"] = pd.to_datetime(gdp["observation_date"])
gdp["year"] = gdp["observation_date"].dt.year
gdp = gdp[gdp["year"] >= 2000]

gdp_chart = alt.Chart(gdp).mark_line(point = True).encode(
    x = alt.X("year:O", title = "Year"),
   y = alt.Y("IARGSP:Q", title = "Real GDP (Millions of Dollars)"),
   tooltip = ["year", "IARGSP"]
).properties(
  height = 350,
  title = "Iowa Real GDP Over Time"
)

st.altair_chart(gdp_chart, use_container_width = True)

st.write(
   "When looking at the graph we can see that Iowa's GDP has generally increased since 2000 which shows that the state's economy has grown over time. "
   "However we can still see that there were some periods when economic growth slowed or GDP decreased. "
   "We can see small decreases around 2009 during the recession and in 2020 during the COVID-19 pandemic. "
   "One thing to notice is that these changes happened around the same time unemployment increased in Iowa. "
   "This shows how changes in economic output and unemployment can be connected during major economic events. "
)

st.header("The Impact of the 2008 Recession")

st.write("The 2008 recession caused an increase in Iowa's unemployment rate. "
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
   "The 2008 recession had a big impact on Iowa's job market. "
   "The unemployment had been low before the recession, but it increased a lot in 2009 as the economy struggled. "
   "Iowa's average unemployment rate went up to around 6.5% in 2009 before slowly decreasing over the following years. "
   "This shows how economic events can affect workers even after the recession begins to end."
)

st.header("The Impact of COVID-19 in 2020")

st.write("The unemployment rate increased a lot in Iowa during the COVID-19 pandemic. "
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
   "The COVID-19 pandemic brought another major change in Iowa's unemployment rate in 2020. "
   "In April, the unemployment rate rose to almost 11%. "
   "The rate slowly dropped after April as businesses reopened and more people went back to work. "
   "When comparing the increase in unemployment during COVID-19 to the 2008 recession we can see that the increase during COVID-19 was way quicker, but the recovery also happened way faster. "
   "These two events show how different economic challenges can impact Iowa's workers differently."
)

st.header("Iowa vs. US Unemployment")

st.write(
   "To get a better understanding of Iowa's unemployment trends, we can compare the trends with the US's trends. "
   "This comparison helps us see if Iowa experienced similar changes in unemployment during major economic events. "
)

us = pd.read_csv("UNRATENSA.csv")
us["observation_date"] = pd.to_datetime(us["observation_date"])
us["year"] = us["observation_date"].dt.year

us_data = us.groupby("year", as_index = False)["UNRATENSA"].mean()
us_data = us_data.rename(columns = {"UNRATENSA" : "unemployment_rate"})
us_data["Location"] = "United States"

iowa_data = data[data["area_type"] == "State"].groupby("year", as_index = False)["unemployment_rate"].mean()
iowa_data["Location"] = "Iowa"

comparison_data = pd.concat([iowa_data, us_data])
comparison_data = comparison_data[comparison_data["year"].between(2000,2025)]

comparison_chart = alt.Chart(comparison_data).mark_line(point = True).encode(
   x = alt.X("year:O", title = "Year"),
   y = alt.Y("unemployment_rate:Q", title = "Average Unemployment Rate (%)"),
   color = alt.Color("Location:N", title = "Location"),
   tooltip = ["year", "Location", "unemployment_rate"]
).properties(
  height = 350,
  title = "Iowa vs US Unemployment Rate Over Time"
)

st.altair_chart(comparison_chart, use_container_width = True)

st.write(
   "When looking at the graph, we can see that Iowa's unemployment rate was generally lower than the US unemployment rate from 2000 to 2025. "
   "Iowa and the US went through increases in unemployment during the 2008 recession and the COVID-19 pandemic. "
   "We noticed however that the unemployment rate in the US increased by way more during these events compared to Iowa. "
   "This shows that even though Iowa was affected by these major economic events, its job market went through smaller increases in unemployment than the US overall."
)

st.header("Conclusion")

st.write(
   "In conclusion, Iowa's unemployment rate changed a lot since 2000. The rate changed a lot especially during major economic events. "
   "The 2008 recession and COVID-19 pandemic both caused unemployment to increase. We noticed however that the changes happened at different speeds. "
   "When looking at Iowa's GDP, we can see that the state's economy has grown over time. We notice though that there were periods of economic decline as well. "
   "When comparing Iowa with the US, we can also see that Iowa generally had lower unemployment rates. "
   "These findings show that the economic conditions and unemployment are connected. This also shows that major events can affect Iowa's economy and workers in different ways."
)

st.header("Data Sources")

st.write(
   "I created all five visualizations using data from the State of Iowa and the Federal Reserve Economic Data. "
   "The unemployment data shows changes in Iowa's job market. The GDP and US unemployment data give more economic context."
        )

st.write("Iowa Unemployment Dataset: https://catalog.data.gov/dataset/iowa-local-area-unemployment-statistics")

st.write("Iowa Real GDP Dataset: https://fred.stlouisfed.org/series/IARGSP")

st.write("US Unemployment Dataset: https://fred.stlouisfed.org/series/UNRATENSA")

st.write("Visualization Code: https://github.com/Sri2022tech/is445-final-project/blob/main/app.py")


