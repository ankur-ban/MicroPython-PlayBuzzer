from machine import Pin,PWM
import time
servo = PWM(Pin(13),freq=100)
while True:
    servo.duty(40)
    time.sleep(2)
    
    servo.duty(115)
    time.sleep(2)