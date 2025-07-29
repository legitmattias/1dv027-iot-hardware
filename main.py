import time
import json
import os
import ntptime
from machine import I2C, Pin
import dht
from adafruit_sgp30 import Adafruit_SGP30

# Set up I2C (GP16 = SDA, GP17 = SCL)
i2c = I2C(0, scl=Pin(17), sda=Pin(16))

# Set up DHT21 sensor
dht_pin = Pin(15)
dht_sensor = dht.DHT22(dht_pin)  # driver uses DHT22 for DHT21 as well

# Set up SGP30 sensor
sgp = Adafruit_SGP30(i2c)

# Set up onboard LED
led = Pin("LED", Pin.OUT)

# Load saved baseline if exists
baseline_file = "baseline.json"
baseline_saved = False

if baseline_file in os.listdir():
    try:
        with open(baseline_file, "r") as f:
            data = json.load(f)
            sgp.set_iaq_baseline(data["eco2"], data["tvoc"])
            print("Baseline restored.")
            baseline_saved = True  # Keep baseline
    except Exception as e:
        print("Could not load baseline:", e)

# Sync time with NTP
try:
    ntptime.settime()
    print("Time synced via NTP.")
except Exception as e:
    print("NTP sync failed:", e)

# Time offset for UTC+2 (in seconds)
UTC_OFFSET = 2 * 3600

# Start tracking script start time
start_time = time.time()

print("Sensors initialized. Starting measurements...")

# Main measuring loop
while True:
    now = time.localtime(time.time() + UTC_OFFSET)
    timestamp = "[{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}]".format(
        now[0], now[1], now[2], now[3], now[4], now[5]
    )

    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        hum = dht_sensor.humidity()
    except Exception as e:
        temp = None
        hum = None
        led.toggle()
        print(timestamp, "DHT read error:", e)

    try:
        eco2, tvoc = sgp.iaq_measure()
    except Exception as e:
        eco2, tvoc = None, None
        led.toggle()
        print(timestamp, "SGP30 read error:", e)

    print("{} Temp: {}°C, Humidity: {}%, eCO2: {} ppm, TVOC: {} ppb".format(
        timestamp, temp, hum, eco2, tvoc
    ))

    # Save baseline after 12 hours if not already saved
    if not baseline_saved and time.time() - start_time > 12 * 3600:
        try:
            print(timestamp, "Attempting to read baseline...")
            eco2_base, tvoc_base = sgp.get_iaq_baseline()
            print(timestamp, "Baseline read. Saving...")

            with open(baseline_file, "w") as f:
                json.dump({"eco2": eco2_base, "tvoc": tvoc_base}, f)

            print(timestamp, "Baseline saved to flash.")
            baseline_saved = True

        except Exception as e:
            led.toggle()
            print(timestamp, "Failed to save baseline:", e)

    time.sleep(2)
