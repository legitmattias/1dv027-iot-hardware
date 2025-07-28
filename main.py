from machine import Pin, I2C
from adafruit_sgp30 import Adafruit_SGP30
import time

# Set up I2C
i2c = I2C(0, scl=Pin(17), sda=Pin(16))

# Set up SGP30
sgp = Adafruit_SGP30(i2c)
sgp.iaq_init()

print("SGP30 initialized. Waiting for baseline to stabilize...")
time.sleep(15)  # Delay before first read

# Read loop
while True:
    eCO2, TVOC = sgp.iaq_measure()
    print("eCO2: {} ppm, TVOC: {} ppb".format(eCO2, TVOC))
    time.sleep(2)
