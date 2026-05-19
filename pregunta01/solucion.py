from dotenv import load_dotenv
import os

load_dotenv()

broker = os.getenv("MQTT_BROKER")
user = os.getenv("MQTT_USER")
print(broker, user)


