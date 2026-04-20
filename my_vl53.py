import network
import time
import upip # <-- Changed from mip

# 1. Enter your Wi-Fi details here
WIFI_SSID = "YOUR_WIFI_NAME"
WIFI_PASS = "YOUR_WIFI_PASSWORD"

# 2. Connect to the Internet
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connecting to Wi-Fi...")
while not wifi.isconnected():
    time.sleep(1)
    
print("Connected to Internet!")
print("Downloading VL53L0X library using upip...")

# 3. Download and install the library automatically
try:
    upip.install("micropython-vl53l0x")
    print("\nSUCCESS! The library is installed.")
except Exception as e:
    print("\nDownload failed.")
    print(e)