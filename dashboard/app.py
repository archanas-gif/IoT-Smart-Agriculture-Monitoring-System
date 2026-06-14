import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IoT Smart Agriculture",
    layout="wide"
)

st.title("IoT Smart Agriculture Monitoring System")

df = pd.read_csv("data/sensor_log.csv")

latest = df.iloc[-1]

st.subheader("Current Sensor Status")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Temperature",
    f"{latest['temperature']} °C"
)

c2.metric(
    "Humidity",
    f"{latest['humidity']} %"
)

c3.metric(
    "Soil Moisture",
    f"{latest['soil_moisture']} %"
)

c4.metric(
    "Water Level",
    f"{latest['water_level']} %"
)

c5.metric(
    "Light",
    f"{latest['light']} lux"
)

st.divider()

st.subheader("Pump Status")

if latest["pump"] == "ON":
    st.error("Pump Status : ON")
else:
    st.success("Pump Status : OFF")

st.divider()

st.subheader("Farm Health Status")

if latest["health"] == "GOOD":
    st.success("GOOD")

elif latest["health"] == "MODERATE":
    st.warning("MODERATE")

else:
    st.error("CRITICAL")

st.divider()

st.subheader("Soil Moisture Trend")

st.line_chart(df["soil_moisture"])

st.subheader("Water Level Trend")

st.line_chart(df["water_level"])

st.subheader("Temperature Trend")

st.line_chart(df["temperature"])

st.subheader("Recent Sensor Records")

st.dataframe(df.tail(20))