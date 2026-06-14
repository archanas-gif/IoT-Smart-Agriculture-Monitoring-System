# IoT Smart Agriculture Monitoring System

## Overview

This project is a simulation-based IoT Smart Agriculture Monitoring System that monitors environmental conditions such as temperature, humidity, soil moisture, water level, and light intensity. The system uses virtual sensors in Wokwi and a Streamlit dashboard for real-time monitoring and visualization.

## Features

- Soil moisture monitoring
- Temperature and humidity monitoring
- Water level monitoring
- Light intensity monitoring
- Automatic irrigation decision logic
- Pump ON/OFF status
- Farm health status evaluation
- Alert generation
- CSV data logging
- Streamlit dashboard visualization
- Wokwi circuit simulation

## Technologies Used

- Python
- Streamlit
- Pandas
- Arduino UNO
- DHT22 Sensor
- Soil Moisture Sensor (Simulated)
- Water Level Sensor (Simulated)
- LDR Sensor
- Wokwi Simulator

## Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
├── arduino_simulation/
├── dashboard/
├── simulation/
├── data/
├── images/
├── README.md
├── requirements.txt
└── main.py
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run sensor simulation:

```bash
python main.py
```

Run dashboard:

```bash
python -m streamlit run dashboard/app.py
```

## Dashboard Modules

- Current Sensor Status
- Pump Status
- Farm Health Status
- Soil Moisture Trend
- Water Level Trend
- Temperature Trend
- Sensor Data Table

## Outputs

- Wokwi Circuit Simulation
- Arduino Serial Monitor Output
- Streamlit Dashboard
- CSV Sensor Logs
- Farm Monitoring Reports

## Learning Outcomes

- IoT System Architecture
- Sensor Data Monitoring
- Smart Irrigation Logic
- Data Logging
- Dashboard Development
- Virtual IoT Simulation
- Agriculture Automation Concepts