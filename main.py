import time

from simulation.sensor_generator import generate_sensor_data
from simulation.decision_engine import process_sensor_data
from simulation.logger import initialize, save_data

initialize()

print("\n========================================")
print(" IoT SMART AGRICULTURE MONITORING SYSTEM")
print("========================================")

print("\nConnected Components")
print("--------------------")
print("DHT22 Sensor")
print("Soil Moisture Sensor")
print("Water Level Sensor")
print("LDR Sensor")
print("Arduino UNO")
print("Pump Relay")
print("CSV Data Logger")
print("Dashboard Module")

while True:

    data = generate_sensor_data()

    pump, health, alerts = process_sensor_data(data)

    save_data(data, pump, health)

    print("\n========================================")
    print(" CURRENT SENSOR STATUS")
    print("========================================")

    print(f"Temperature    : {data['temperature']} °C")
    print(f"Humidity       : {data['humidity']} %")
    print(f"Soil Moisture  : {data['soil_moisture']} %")
    print(f"Water Level    : {data['water_level']} %")
    print(f"Light Intensity: {data['light']} lux")

    print("\n========================================")
    print(" PUMP STATUS")
    print("========================================")

    print(f"Pump Status : {pump}")

    print("\n========================================")
    print(" FARM HEALTH STATUS")
    print("========================================")

    print(f"Farm Health : {health}")

    print("\n========================================")
    print(" ALERTS")
    print("========================================")

    if alerts:
        for alert in alerts:
            print(f"• {alert}")
    else:
        print("No Alerts")

    print("\n========================================")
    print(" IRRIGATION DECISION")
    print("========================================")

    if pump == "ON":
        print("Recommendation : START IRRIGATION")
    else:
        print("Recommendation : NO IRRIGATION REQUIRED")

    print("\n========================================")
    print(" DATA LOGGING")
    print("========================================")
    print("Sensor data saved to data/sensor_log.csv")

    time.sleep(3)