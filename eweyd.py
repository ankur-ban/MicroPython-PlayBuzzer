import network
import socket
import camera
import time

# WIFI
ssid = "Ankur"
password = "ankur98@/"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, password)

print("Connecting ESP32-CAM...")

while not wifi.isconnected():
    pass

ip = wifi.ifconfig()[0]
print("ESP32-CAM IP:", ip)

# CAMERA INIT
camera.init(0, format=camera.JPEG)

addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]

server = socket.socket()
server.bind(addr)
server.listen(5)

print("Camera server running...")

while True:

    conn, addr = server.accept()
    request = conn.recv(1024)

    if b"/capture" in request:

        img = camera.capture()

        conn.send("HTTP/1.1 200 OK\r\n")
        conn.send("Content-Type: image/jpeg\r\n\r\n")
        conn.send(img)

    conn.close()