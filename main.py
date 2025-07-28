import network
import ntptime
from machine import Pin, I2C
from adafruit_sgp30 import Adafruit_SGP30
import time

# Wi-Fi credentials
WIFI_SSID = "YOUR_WIFI_SSID"
WIFI_PASS = "YOUR_WIFI_PASSWORD"

# Connect to Wi-Fi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    print("Connecting to Wi-Fi...")
    wlan.connect(WIFI_SSID, WIFI_PASS)
    while not wlan.isconnected():
        time.sleep(0.5)
print("Wi-Fi connected:", wlan.ifconfig())

# Sync time via NTP
print("Syncing time via NTP...")
ntptime.settime()
print("Time synced:", time.localtime())

# Helper to format timestamp (Offset for UTC+2 - Stockholm)
def get_timestamp(offset_hours=2):
    t = time.localtime(time.time() + offset_hours * 3600)
    return "{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(
        t[0], t[1], t[2], t[3], t[4], t[5]
    )

# Set up I2C and SGP30
i2c = I2C(0, scl=Pin(17), sda=Pin(16))
sgp = Adafruit_SGP30(i2c)
sgp.iaq_init()

print("SGP30 initialized. Waiting for baseline to stabilize...")
time.sleep(15)

# Read loop
while True:
    eco2, tvoc = sgp.iaq_measure()
    print("[{}] eCO2: {} ppm, TVOC: {} ppb".format(get_timestamp(), eco2, tvoc))
    time.sleep(2)

