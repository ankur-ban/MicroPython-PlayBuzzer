from machine import Pin,I2C,RTC
from i2c_lcd import I2cLcd
import dht
import time

sensor = dht.DHT11(Pin(4))
i2c = I2C(0,scl=Pin(22), sda=Pin(21))
print(i2c.scan())

lcd = I2cLcd(i2c,39,2,16)
rtc = RTC()
rtc.datetime((2026,3,3,0,20,22,0,0))

while True:
    #lcd.putstr("Hello World !")
    dt = rtc.datetime()
    time_string = "{:02}:{:02}:{:02}".format(dt[4],dt[5],dt[6])
    #time.sleep(1)
    #lcd.clear()
    try:
        sensor.measure()
        temperature = sensor.temperature()
        humidity = sensor.humidity()
        lcd.putstr("Temp: ")
        lcd.putstr(str(temperature))
        lcd.putstr(" Hum: ")
        lcd.putstr(str(humidity))
        lcd.putstr(" Time: ")
        lcd.putstr(time_string)
    except OSError as e:
        print("Sensor reading failed")
    time.sleep(1)
    lcd.clear()
    
