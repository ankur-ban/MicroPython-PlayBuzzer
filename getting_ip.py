import network
ssid = 'Ankur'
password = 'ankur98@/'
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    print('Connecting:...')
    wlan.connect(ssid,password)
    while not wlan.isconnected():
        pass
    
status = wlan.ifconfig()
print('connected')
print('Ip add: ',status)