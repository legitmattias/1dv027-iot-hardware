from config import WIFI_SSID, WIFI_PASSWORD, MQTT_BROKER_IP, MQTT_TOPIC, MQTT_CLIENT_ID, MQTT_PORT
import time
import ujson
import os
import ntptime
import network
from machine import I2C, Pin
import dht
from adafruit_sgp30 import Adafruit_SGP30
from umqtt_simple import MQTTClient

# ───── Wi-Fi Setup ─────
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    print("Connecting to Wi-Fi...")
    wlan.connect(WIFI_SSID, WIFI_PASSWORD)
    while not wlan.isconnected():
        time.sleep(0.5)
print("Wi-Fi connected:", wlan.ifconfig())

# ───── Time Sync ─────
try:
    print("Syncing time via NTP...")
    ntptime.settime()
    print("Time synced:", time.localtime())
except Exception as e:
    print("NTP sync failed:", e)

UTC_OFFSET = 2 * 3600  # UTC+2 (Stockholm)

def get_timestamp():
    t = time.localtime(time.time() + UTC_OFFSET)
    return "{:04d}-{:02d}-{:02d}T{:02d}:{:02d}:{:02d}Z".format(*t[:6])

# ───── MQTT Setup ─────
mqtt = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER_IP, MQTT_PORT)

try:
    mqtt.connect()
    print("Connected to MQTT broker.")
except Exception as e:
    print("MQTT connection failed:", e)

# ───── Sensor Setup ─────
i2c = I2C(0, scl=Pin(17), sda=Pin(16))
dht_sensor = dht.DHT22(Pin(15))
sgp = Adafruit_SGP30(i2c)
led = Pin("LED", Pin.OUT)

# ───── Baseline Restore ─────
baseline_file = "baseline.json"
baseline_saved = False

if baseline_file in os.listdir():
    try:
        with open(baseline_file, "r") as f:
            data = ujson.load(f)
            sgp.set_iaq_baseline(data["eco2"], data["tvoc"])
            print("Baseline restored.")
            baseline_saved = True
    except Exception as e:
        print("Could not load baseline:", e)

start_time = time.time()

print("Sensors initialized. Starting loop...")

# ───── Main Loop ─────
while True:
    timestamp = get_timestamp()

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

    # Print to serial
    print("[{}] Temp: {}°C, Humidity: {}%, eCO2: {} ppm, TVOC: {} ppb".format(
        timestamp, temp, hum, eco2, tvoc
    ))

    # MQTT publish
    try:
        payload = ujson.dumps({
            "timestamp": timestamp,
            "temp": temp,
            "humidity": hum,
            "eco2": eco2,
            "tvoc": tvoc
        })
        mqtt.publish(MQTT_TOPIC, payload)
    except Exception as e:
        led.toggle()
        print(timestamp, "MQTT publish failed:", e)

    # Save baseline after 12 hours
    if not baseline_saved and time.time() - start_time > 12 * 3600:
        try:
            eco2_base, tvoc_base = sgp.get_iaq_baseline()
            with open(baseline_file, "w") as f:
                ujson.dump({"eco2": eco2_base, "tvoc": tvoc_base}, f)
            print(timestamp, "Baseline saved to flash.")
            baseline_saved = True
        except Exception as e:
            led.toggle()
            print(timestamp, "Failed to save baseline:", e)

    time.sleep(2)
