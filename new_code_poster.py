from machine import Pin, ADC, PWM
import dht
import time
import network
import socket
import json

# ---------------- WIFI SETUP ----------------

ssid = "Ankur"
password = "ankur98@/"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, password)

print("Connecting to WiFi...")

while not wifi.isconnected():
    pass

ip = wifi.ifconfig()[0]
print("Connected!")
print("ESP32 IP:", ip)

# ---------------- SENSORS ----------------

mq9 = ADC(Pin(34))
mq9.atten(ADC.ATTN_11DB)

dht_sensor = dht.DHT11(Pin(4))

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

buzzer = Pin(12, Pin.OUT)

servo = PWM(Pin(13), freq=50)


# ---------------- SERVO FUNCTION ----------------

def set_servo(angle):
    duty = int((angle / 180) * 75 + 40)
    servo.duty(duty)


# ---------------- ULTRASONIC FUNCTION ----------------

def read_distance():

    trig.off()
    time.sleep_us(2)

    trig.on()
    time.sleep_us(10)
    trig.off()

    while echo.value() == 0:
        pass
    start = time.ticks_us()

    while echo.value() == 1:
        pass
    end = time.ticks_us()

    duration = end - start
    distance = duration * 0.034 / 2

    return distance


# ---------------- SENSOR READ FUNCTION ----------------

def read_sensors():

    gas = mq9.read()

    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        hum = dht_sensor.humidity()
    except:
        temp = 0
        hum = 0

    dist = read_distance()

    freshness = 100 - (gas / 50) - (temp * 0.5) - (hum * 0.2)

    if freshness < 0:
        freshness = 0

    # Alarm logic
    if freshness < 40:
        buzzer.on()
        set_servo(90)
        print("⚠ Food Spoilage Warning")
    else:
        buzzer.off()
        set_servo(0)

    print("Gas:", gas)
    print("Temp:", temp)
    print("Humidity:", hum)
    print("Distance:", dist)
    print("Freshness:", freshness)

    return gas, temp, hum, dist, freshness


# ---------------- WEB SERVER ----------------

addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind(addr)
server.listen(5)

print("Server running at http://" + ip)


# ---------------- MAIN LOOP ----------------

while True:

    conn, addr = server.accept()
    print("Client connected:", addr)

    request = conn.recv(1024)
    request = str(request)

    # Read sensors
    gas, temp, hum, dist, freshness = read_sensors()

    # Create JSON response
    data = {
        "gas": gas,
        "temperature": temp,
        "humidity": hum,
        "distance": dist,
        "freshness": freshness
    }

    response = json.dumps(data)

    # Send HTTP response with CORS support
    conn.send("HTTP/1.1 200 OK\r\n")
    conn.send("Content-Type: application/json\r\n")
    conn.send("Access-Control-Allow-Origin: *\r\n")
    conn.send("Connection: close\r\n\r\n")

    conn.sendall(response)

    conn.close()