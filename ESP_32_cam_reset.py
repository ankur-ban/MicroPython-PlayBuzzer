import esptool
import sys
PORT = 'COM5'
def factory_reset_esp32():
    print(f"Attempting to wipe ESP-32 CAM on port{PORT}")
    try:
        esptool.main(['--port', PORT, 'erase_flash'])
        print("\n Success...")
    except Exception as e:
        print(f"\n Failed...{e}")
        
if __name__ == "__main__":
    factory_reset_esp32()