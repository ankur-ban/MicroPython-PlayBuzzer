from machine import Pin
import network
import socket
import time

# WiFi credentials
ssid = "moto g(40) fusion_8302"
password = "ankur98@/"
# Connect to WiFi
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, password)

print("Connecting to WiFi...")

while not wifi.isconnected():
    pass

print("Connected!")
print("IP Address:", wifi.ifconfig()[0])

# Create web server
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

print("Server running...")

while True:
    conn, addr = server.accept()
    print("Client connected:", addr)

    request = conn.recv(1024)
    print(request)

    html = """<!DOCTYPE html>
<html>
<head>
<title>ESP32 CAM</title>
</head>
<body>
<h1>ESP32 CAM Server Running</h1>
<p>Hello from MicroPython!</p>
</body>
</html>
"""

    conn.send("HTTP/1.1 200 OK\n")
    conn.send("Content-Type: text/html\n")
    conn.send("Connection: close\n\n")
    conn.sendall(html)
    conn.close()