from machine import Pin, ADC, PWM
import dht
import time
import network
import socket

# WiFi credentials
ssid = "moto g(40) fusion_8302"
password = "ankur98@/"

# Connect WiFi
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, password)

print("Connecting to WiFi...")

while wifi.isconnected() == False:
    pass

print("Connected!")
print("IP Address:", wifi.ifconfig()[0])

# Sensors
mq9 = ADC(Pin(34))
mq9.atten(ADC.ATTN_11DB)

dht_sensor = dht.DHT11(Pin(4))

trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

buzzer = Pin(12, Pin.OUT)

servo = PWM(Pin(13), freq=50)


# Servo function
def set_servo(angle):
    duty = int((angle / 180) * 75 + 40)
    servo.duty(duty)


# Ultrasonic distance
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


# Web page
def webpage(gas, temp, hum, fresh, dist):

    html = f"""
    <html>
    <head>
        <title>Smart Food Freshness Monitor</title>
        <meta http-equiv="refresh" content="5">
        <style>
            body {{font-family: Arial; text-align:center; background:#f2f2f2}}
            h1 {{color:#2c3e50}}
            .box {{background:white; padding:20px; margin:20px; border-radius:10px}}
        </style>
    </head>

    <body>
        <h1>Smart Food Freshness Monitoring System</h1>

        <div class="box">
        <h2>Gas Level: {gas}</h2>
        <h2>Temperature: {temp} C</h2>
        <h2>Humidity: {hum} %</h2>
        <h2>Distance: {dist} cm</h2>
        <h2>Food Freshness: {fresh}%</h2>
        </div>

    </body>
    </html>
    """
    return html


# Start server
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(addr)
server.listen(5)

print("Web server running...")

while True:

    # Sensor reading
    gas = mq9.read()

    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        hum = dht_sensor.humidity()
    except OSError as e:
        print("Sensor reading failed")

    dist = read_distance()

    freshness = 100 - (gas / 50) - (temp * 0.5) - (hum * 0.2)

    print("Gas:", gas)
    print("Temp:", temp)
    print("Humidity:", hum)
    print("Freshness:", freshness)

    if freshness < 40:
        buzzer.on()
        set_servo(90)
        print("Food Spoilage Warning!")
    else:
        buzzer.off()
        set_servo(0)

    # Web client
    conn, addr = server.accept()
    request = conn.recv(1024)

    response = webpage(gas, temp, hum, freshness, dist)

    conn.send("HTTP/1.1 200 OK\n")
    conn.send("Content-Type: text/html\n")
    conn.send("Connection: close\n\n")
    conn.sendall(response)

    conn.close()
