# IoT Hardware

This repository contains the code for the hardware portion of the IoT project, specifically for sensor data collection using a **Pico 2 WH** with **DHT-22** and **SGP30** sensors. It is part of the **Internet of Things** module of the **1DV027 The Web as an Application Platform** course at **Linnaeus University (LNU)**, focusing on building and managing IoT systems for data collection, storage, and visualization.

## Components

- **Pico 2 WH**: The main microcontroller running the sensor code.
- **DHT-22**: A temperature and humidity sensor.
- **SGP30**: A TVOC (Total Volatile Organic Compounds) sensor (coming soon).

## Requirements

- **PlatformIO**: The recommended IDE for managing libraries and uploading code to the Pico 2 WH.
- **MicroPython**: For programming the Pico 2 WH.

## Setup

1. Clone this repository:
   `git clone https://gitlab.com/mu222cu/iot-hardware.git
`
2. Open the project in VS Code with PlatformIO extension.

3. Install necessary libraries for **DHT-22** and **SGP30**.

4. Upload code to the **Pico 2 WH**.

## Usage

The Pico 2 WH will collect data from the connected sensors and publish the data to an MQTT broker for further processing.

## License

MIT License