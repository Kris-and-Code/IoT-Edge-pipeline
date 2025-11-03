# IoT Edge Pipeline

A scalable IoT edge computing pipeline that processes sensor telemetry data using MQTT for communication and optional Firebase integration for event storage.

## Project Overview

This project implements an edge computing pipeline with the following components:

- MQTT Broker (Eclipse Mosquitto) for message handling
- Edge API service for data processing and inference
- Sensor Simulator for testing and demonstration

## Architecture

```
                   ┌─────────────┐
                   │   Sensor    │
                   │  Simulator  │
                   └──────┬──────┘
                          │
                          │ MQTT
                          │ (sensors/telemetry)
                          ▼
                   ┌─────────────┐
                   │    MQTT     │
                   │   Broker    │
                   └──────┬──────┘
                          │
                          │ MQTT
                          │ (sensors/telemetry)
                          ▼
                   ┌─────────────┐
                   │  Edge API   │──┐
                   │   Service   │  │
                   └─────────────┘  │
                                    ▼
                              Firebase
                              Storage
```

## Components

### MQTT Broker (Eclipse Mosquitto)
- Handles message routing between sensors and the edge API
- Runs on port 1883
- Anonymous access enabled for demonstration
- Non-persistent message storage

### Edge API Service
- Processes incoming sensor telemetry
- Performs inference on data streams
- Optional Firebase integration for event storage
- Configurable inference threshold and buffer size
- Exposes API on port 8000

### Sensor Simulator
- Simulates IoT device telemetry
- Configurable publishing period
- Customizable device ID

## Getting Started

### Prerequisites
- Docker and Docker Compose
- Python 3.x (for local development)

### Running the Pipeline

1. Clone the repository:
   ```bash
   git clone https://github.com/Kris-and-Code/IoT-Edge-pipeline.git
   cd IoT-Edge-pipeline
   ```

2. Start the services:
   ```bash
   docker-compose up -d
   ```

3. The following services will be available:
   - MQTT Broker: localhost:1883
   - Edge API: localhost:8000
   - Sensor Simulator: automatically publishing to MQTT

## Configuration

### Environment Variables

#### Edge API Service
- `MQTT_BROKER_HOST`: MQTT broker hostname
- `MQTT_BROKER_PORT`: MQTT broker port (default: 1883)
- `MQTT_TOPIC`: Telemetry topic (default: sensors/telemetry)
- `INFERENCE_THRESHOLD`: Threshold for inference (default: 0.8)
- `BUFFER_SIZE`: Data buffer size (default: 500)
- `FIREBASE_ENABLE`: Enable Firebase integration (default: false)
- `FIREBASE_COLLECTION`: Firebase collection name (default: iot_events)

#### Sensor Simulator
- `MQTT_BROKER_HOST`: MQTT broker hostname
- `MQTT_BROKER_PORT`: MQTT broker port (default: 1883)
- `MQTT_TOPIC`: Telemetry topic (default: sensors/telemetry)
- `DEVICE_ID`: Simulated device ID (default: edge-demo-001)
- `PERIOD_MS`: Publishing period in milliseconds (default: 1000)

## Project Structure
```
iot-edge-pipeline/
├─ docker-compose.yml     # Docker services configuration
├─ README.md             # Project documentation
├─ mosquitto/            # MQTT broker configuration
│  └─ mosquitto.conf     # Mosquitto configuration file
├─ api/                  # Edge API service
│  ├─ Dockerfile        # API service container build
│  ├─ requirements.txt  # Python dependencies
│  └─ app/             # API application code
│     ├─ main.py       # API entry point
│     ├─ config.py     # Configuration handling
│     ├─ models.py     # Data models
│     ├─ inference.py  # Inference logic
│     └─ firebase_client.py  # Firebase integration
└─ sim/                  # Sensor simulator
   ├─ Dockerfile        # Simulator container build
   └─ publisher.py      # Telemetry publisher
```

## License

[MIT License](LICENSE)
Free to use, modify, and learn

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request
