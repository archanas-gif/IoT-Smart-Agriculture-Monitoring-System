import pandas as pd
import os

def generate_report():

    os.makedirs("outputs/reports", exist_ok=True)

    df = pd.read_csv("data/sensor_log.csv")

    report = f"""
SMART AGRICULTURE REPORT

Total Records : {len(df)}

Average Temperature :
{df['temperature'].mean():.2f}

Average Humidity :
{df['humidity'].mean():.2f}

Average Soil Moisture :
{df['soil_moisture'].mean():.2f}

Average Water Level :
{df['water_level'].mean():.2f}
"""

    with open(
        "outputs/reports/farm_report.txt",
        "w"
    ) as file:

        file.write(report)