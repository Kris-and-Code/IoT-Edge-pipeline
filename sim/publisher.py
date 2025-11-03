import os
import time
import json
import random
from datetime import datetime
import paho.mqtt.client as mqtt

HOST = os.getenv("MQTT_BROKER_HOST", "localhost")
PORT = int(os.getenv("MQTT_BROKER_PORT", "1883"))
TOPIC = os.getenv("MQTT_TOPIC", "sensors/telemetry")

client = mqtt.Client()
client.connect(HOST, PORT, 60)
print(f"[sim] Connected to {HOST}:{PORT}")

while True:
    payload = {
        "device_id": "demo-001",
        "timestamp": datetime.utcnow().isoformat(),
        "temperature": round(20 + random.uniform(-2, 8), 2),
        "humidity": round(50 + random.uniform(-10, 10), 2)
    }
    client.publish(TOPIC, json.dumps(payload))
    print("[sim] Published:", payload)
    time.sleep(2)
