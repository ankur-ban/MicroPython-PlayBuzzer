import serial
import time
ser = serial.Serial('COM3',115200,timeout=1)
time.sleep(2)
def trigger_remote_wipe():
    print("Sending wipe command")
    ser.write(b'WIPE REMOTE DEVICE\n')
    while True:
        line = ser.readline().decode('utf-8').strip()
        if line:
            print(f"ESP-32 status: {line}")
        if "Success" in line or "Error" in line:
            break
        
trigger_remote_wipe()
ser.close()