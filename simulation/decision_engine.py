def process_sensor_data(data):

    alerts = []
    pump = "OFF"

    if data["soil_moisture"] < 40:
        pump = "ON"
        alerts.append("Low Soil Moisture")

    if data["temperature"] > 35:
        alerts.append("High Temperature")

    if data["water_level"] < 20:
        alerts.append("Low Water Level")

    score = 100

    if data["soil_moisture"] < 40:
        score -= 30

    if data["temperature"] > 35:
        score -= 20

    if data["water_level"] < 20:
        score -= 30

    if score >= 80:
        health = "GOOD"
    elif score >= 50:
        health = "MODERATE"
    else:
        health = "CRITICAL"

    return pump, health, alerts