
import json
import paho.mqtt.client as mqtt

pub_cli = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

pub_cli.connect("broker.hivemq.com", 1883, 60)
pub_cli.loop_start()


def publish_status(topic, data):
    message = json.dumps(data)

    result = pub_cli.publish(topic, message)

    print("MQTT Status:", message)

    return result
