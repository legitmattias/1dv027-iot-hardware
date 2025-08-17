# Hardware Setup Documentation - IoT Sensor Platform

## Overview
Custom IoT sensor platform using Raspberry Pi Pico 2 WH with environmental sensors for temperature, humidity, and air quality monitoring. Data is published via WiFi to MQTT broker for integration with TIG stack infrastructure.

## Hardware Components
- **Raspberry Pi Pico 2 WH** with MicroPython v1.25.0
- **DHT-21** temperature and humidity sensor (Pin 15)
- **SGP30** TVOC sensor via I2C (SCL: Pin 17, SDA: Pin 16)
- **WiFi connectivity** for MQTT publishing
- **LED indicator** (Pin "LED") for error signaling

## Pin Configuration
```
Pin 15:  DHT-21 data line
Pin 16:  SGP30 SDA (I2C data)
Pin 17:  SGP30 SCL (I2C clock)
Pin LED: Status indicator for errors
```

## Software Configuration

### MicroPython Firmware
- **Version**: v1.25.0 for Pico 2 WH
- **Installation**: Flash .uf2 file to Pico in bootloader mode

### Configuration Setup
1. Copy `config_template.py` to `config.py`
2. Configure network and MQTT settings:
```python
WIFI_SSID = "your-network"
WIFI_PASSWORD = "your-password"
MQTT_BROKER_IP = "192.168.x.x"  # Synology NAS IP
MQTT_TOPIC = b"iot/home/inside"
MQTT_CLIENT_ID = "pico-sensor-1"
```

### Data Collection Features
- **Sampling Rate**: 2-second intervals
- **Time Synchronization**: NTP with UTC+2 offset for accurate timestamps
- **Error Handling**: WiFi reconnection, sensor failure recovery with LED indication
- **SGP30 Calibration**: Automatic baseline save/restore after 12-hour operation

### Message Format
```json
{
  "timestamp": "2025-01-17T10:30:00Z",
  "temp": 22.5,
  "humidity": 45.2,
  "eco2": 400,
  "tvoc": 10
}
```

## Infrastructure Context
This hardware connects to the broader IoT infrastructure:
- **MQTT Publishing**: Data sent to Mosquitto broker on Synology NAS
- **Data Pipeline**: Messages consumed by Telegraf and stored in InfluxDB
- **Visualization**: Real-time dashboard via Grafana on cscloud VM