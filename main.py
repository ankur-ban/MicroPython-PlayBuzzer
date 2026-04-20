import dht
from machine import Pin
import time
sensor = dht.DHT11(Pin(14))

while True:
    try:
        sensor.measure()
        
        temperature = sensor.temperature()
        humidity = sensor.humidity()

        print("Temp:", temperature, "C  Hum:", humidity, "%")

    except OSError as e:
        print("Sensor reading failed")

    time.sleep(2)