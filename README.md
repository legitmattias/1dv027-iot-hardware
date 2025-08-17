# IoT Sensor Platform

MicroPython-based sensor platform using **Raspberry Pi Pico 2 WH** for environmental monitoring with real-time data publishing to MQTT infrastructure.

## Overview

Custom IoT edge device that collects temperature, humidity, and air quality data with intelligent error handling, time synchronization, and sensor calibration. Designed for 24/7 operation with automatic recovery and baseline management.

## Hardware Platform

- **Pico 2 WH**: WiFi-enabled microcontroller with MicroPython v1.25.0
- **DHT-21**: Precision temperature and humidity sensor
- **SGP30**: TVOC and eCO2 air quality sensor with baseline calibration
- **Status LED**: Visual error indication and system health monitoring

## Key Features

- **Intelligent Sensor Management**: Automatic SGP30 baseline save/restore after 12-hour warm-up
- **Network Resilience**: WiFi reconnection handling with NTP time synchronization
- **Error Recovery**: Comprehensive exception handling with LED status indication
- **Real-time Publishing**: 2-second interval data transmission via MQTT
- **Structured Data**: JSON message format with UTC+2 timestamps

## Quick Start

```bash
# Copy configuration template
cp config_template.py config.py

# Edit config.py with your WiFi and MQTT settings
# Upload to Pico 2 WH via IDE or ampy
```

## Data Output
```json
{
  "timestamp": "2025-01-17T10:30:00Z",
  "temp": 22.5,
  "humidity": 45.2,
  "eco2": 400,
  "tvoc": 10
}
```

## Documentation

📁 **`deliverables/`** - Detailed hardware documentation:
- `hardware-setup.md` - Complete setup guide, pin configuration, and technical specifications

## Infrastructure Integration

Connects to the broader IoT pipeline:
- **MQTT Broker**: Publishes to Mosquitto on Synology NAS
- **Data Processing**: Consumed by Telegraf → InfluxDB → Grafana visualization
- **Repository**: **iot-dev** contains the complete TIG stack infrastructure

*Part of the 1DV027 Web as Application Platform course at Linnaeus University*