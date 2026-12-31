

import paho.mqtt.client as mqtt
import time



pub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)


pub_cli.connect(host='127.0.0.1',port=1883)


pub_cli.loop_start()
intensity = input("Enter light intencity:")
temperature = input ("Enter temp:")


msg_info1 =  pub_cli.publish(topic='sensor/ldr', payload=intensity, qos=1)
msg_info1.wait_for_publish()

msg_info2 =  pub_cli.publish(topic='sensor/lm35', payload=temperature, qos=1)
msg_info2.wait_for_publish()
print("Published ldr : ", intensity)
print("Published lm35 : ", temperature)


pub_cli.loop_stop()


pub_cli.disconnect()
