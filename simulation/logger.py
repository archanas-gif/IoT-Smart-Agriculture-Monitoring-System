import csv
import os

FILE = "data/sensor_log.csv"

def initialize():

    os.makedirs("data", exist_ok=True)

    if not os.path.exists(FILE):

        with open(FILE, "w", newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                "temperature",
                "humidity",
                "soil_moisture",
                "water_level",
                "light",
                "pump",
                "health"
            ])

def save_data(data, pump, health):

    with open(FILE, "a", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            data["temperature"],
            data["humidity"],
            data["soil_moisture"],
            data["water_level"],
            data["light"],
            pump,
            health
        ])