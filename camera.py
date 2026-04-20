import camera
import time

# 1. Initialize the camera
# These settings are specific to the AI-Thinker ESP32-CAM module
try:
    camera.init(0, d0=5, d1=18, d2=19, d3=21, d4=36, d5=39, d6=34, d7=35,
                format=camera.JPEG, framesize=camera.FRAME_VGA, 
                xclk_freq=camera.XCLK_20MHz,
                href=23, vsync=25, reset=-1, pwdn=32,
                sioc=27, siod=26, xclk=0, pclk=22)
    print("Camera initialized successfully")
except Exception as e:
    print("Camera initialization failed:", e)

# 2. Configure camera settings (optional)
camera.brightness(0)     # -2 to 2
camera.quality(12)      # 10-63 (lower number = higher quality)

# 3. Capture an image
print("Taking a photo in 2 seconds...")
time.sleep(2) 

buf = camera.capture()

if buf:
    # 4. Save the image to the internal flash memory
    with open("picture.jpg", "wb") as f:
        f.write(buf)
    print("Image saved as picture.jpg")
else:
    print("Failed to capture image")

# 5. De-initialize to save power
camera.deinit()