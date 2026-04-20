from machine import Pin,ADC,PWM
import dht
import time

mq9 = ADC(Pin(34))
mq9.atten(ADC.ATTN_11DB)
dht_sensor = dht.DHT11(Pin(4))

trig = Pin(5,Pin.OUT)
echo = Pin(18,Pin.IN)

buzzer = Pin(12,Pin.OUT)

servo = PWM(Pin(13),freq = 50)
def set_servo(angle):
    duty = int((angle/180)*75+40)
    servo.duty(duty)
    
def read_distance():
    trig.off()
    time.sleep_us(2)
    trig.on()
    time.sleep_us(10)
    trig.off()
    
    while echo.value()==0:
        pass
    start = time.ticks_us()
    
    while echo.value()== 1:
        pass
    end = time.ticks_us()
    duration = end-start
    distance = duration*0.034/2
    return distance

while True:
    gas = mq9.read()
    dht_sensor.measure()
    temp = dht_sensor.temperature()
    hum = dht_sensor.humidity()
    
    distance = read_distance()
    freshness = 100 - (gas/50) - (temp*0.5) - (hum*0.2)
    print("Gas: ",gas)
    print("Temp: ",temp)
    print("Humidity: ",hum)
    print("Freashness: ",freshness)
    
    if freshness < 40:
        buzzer.on()
        set_servo(90)
        print("Food spoiladge warning!!")
    else:
        buzzer.off()
        set_servo(0)
        
    time.sleep(3)