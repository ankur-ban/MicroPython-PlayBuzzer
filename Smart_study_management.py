from machine import Pin,I2C,ADC
import dht
import time
from i2c_lcd import I2cLcd

i2c = I2C(0,scl=Pin(22),sda=Pin(21))
lcd = I2cLcd(i2c,0x27,2,16)
temp = 0
dht_sensor = dht.DHT11(Pin(4))
pir = Pin(27,Pin.IN)

trig = Pin(5,Pin.OUT)
echo = Pin(18,Pin.IN)

ldr = ADC(Pin(34))
ldr.atten(ADC.ATTN_11DB)

def get_distance():
    trig.off()
    time.sleep_us(2)
    
    trig.on()
    time.sleep_us(10)
    trig.off()
    
    while echo.value() == 0:
        start = time.ticks_us()
    while echo.value() == 1:
        end = time.ticks_us()
        
    duration = end - start
    distance = (duration*0.0343)/2
    return distance

while True:
    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        hum = dht_sensor.humidity()
    except OSError as e:
        print("Sensor reading failed")
    
    motion = pir.value()
    light = ldr.read()
    print("Ldr value: ",light)
    dist = get_distance()
    lcd.clear()
    
    if dist < 20:
        lcd.putstr("Too Close!")
        lcd.move_to(0,1)
        lcd.putstr("Sit properly")
        
    elif temp > 30:
        lcd.putstr("Room is too hot!")
        lcd.move_to(0,1)
        lcd.putstr("Take break")
        
    elif light >= 2700:
        lcd.putstr("very low light!")
        lcd.move_to(0,1)
        lcd.putstr("Turn on light")
        
    elif motion == 0:
        lcd.putstr("No student")
        lcd.move_to(0,1)
        lcd.putstr("System Idle")
    
    else:
        lcd.putstr("Good study")
        lcd.move_to(0,1)
        lcd.putstr("Keep Going!")
        
    time.sleep(3)