import random

def generate_sensor_data():

    return {
        "temperature": round(random.uniform(20, 45), 1),
        "humidity": random.randint(40, 90),
        "soil_moisture": random.randint(10, 100),
        "water_level": random.randint(10, 100),
        "light": random.randint(200, 1000)
    }