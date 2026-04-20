import machine
import socket
import network

led = machine.Pin(4,machine.Pin.OUT)

def start_server():
    s = socket.socket(socket.getaddrinfo('0.0.0.0',80)[0][-1])
    s.bind(('',80))
    s.listen(5)
    print("online light system active.")
    while True:
        conn,addr = s.accept()
        request = conn.recv(1024).decode()
        if '/lighton' in request:
            led.value(1)
        elif '/lightoff' in request:
            led.value(0)
        response = "HTTP/1.1 200 OK\n\nLight status updated!"
        conn.send(response)
        conn.close()
        
start_server()