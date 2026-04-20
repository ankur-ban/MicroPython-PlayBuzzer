import network
import socket
import dht
from machine import Pin
import time

sensor = dht.DHT11(Pin(14))

ssid = "moto g(40) fusion_8302"
password = "ankur98@/"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, password)

print("Connecting to WiFi...", end="")

while not wifi.isconnected():
    print(".", end="")
    time.sleep(0.5)

print("\nConnected!")
print("IP Address:", wifi.ifconfig()[0])

addr1 = socket.getaddrinfo('0.0.0.0', 80)
print(addr1)
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(69)

print("Web server running...")

while True:
    client, addr = server.accept()
    print("Client connected from", addr)

    request = client.recv(1024)

    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
    except:
        temp = "Error"
        hum = "Error"

    html = """\
HTTP/1.1 200 OK
Content-Type: text/html

<html>
<body style="font-size:50px; text-align:center;">
{} C<br>
{} %
</body>
</html>
""".format(temp, hum)

    client.send(html)
    client.close()