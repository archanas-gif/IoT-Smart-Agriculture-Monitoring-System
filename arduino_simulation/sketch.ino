#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT22

#define SOIL_SENSOR A0
#define WATER_SENSOR A1
#define LDR_SENSOR A2

#define PUMP_LED 7

DHT dht(DHTPIN, DHTTYPE);

void setup()
{
  Serial.begin(9600);

  dht.begin();

  pinMode(PUMP_LED, OUTPUT);
}

void loop()
{
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  int soil = analogRead(SOIL_SENSOR);
  int water = analogRead(WATER_SENSOR);
  int light = analogRead(LDR_SENSOR);

  bool lowMoisture = soil < 400;

  if(lowMoisture)
  {
    digitalWrite(PUMP_LED,HIGH);
  }
  else
  {
    digitalWrite(PUMP_LED,LOW);
  }

  Serial.println("===== SENSOR STATUS =====");

  Serial.print("Temperature: ");
  Serial.println(temperature);

  Serial.print("Humidity: ");
  Serial.println(humidity);

  Serial.print("Soil Moisture: ");
  Serial.println(soil);

  Serial.print("Water Level: ");
  Serial.println(water);

  Serial.print("Light: ");
  Serial.println(light);

  if(lowMoisture)
  {
    Serial.println("Pump ON");
  }
  else
  {
    Serial.println("Pump OFF");
  }

  Serial.println();

  delay(2000);
}