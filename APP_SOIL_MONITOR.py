import dht
import machine
import time

adc = machine.ADC(machine.Pin(34))
adc.atten(machine.ADC.ATTN_11DB)
sensor = dht.DHT11(machine.Pin(4))
while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        print(f"Temp:{temp}*C")
        print(f"Humidity:{hum} %")
        print(f"Moisture:{adc.read()}")
        time.sleep(1)
    except OSError as e:
        print("Sensor reading failed")
        