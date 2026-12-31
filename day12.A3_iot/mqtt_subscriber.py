import paho.mqtt.client as mqtt
import mysql.connector


db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='abcd',
    database='smart_home'
)

cursor = db.cursor()


sub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)


def on_connect(client, userdata, flags, rc):
    print("Connected with broker")
    client.subscribe("sensor/#")


def on_message(client, userdata, msg):
    value = float(msg.payload.decode())

    print("Topic:", msg.topic)
    print("Value:", value)

    sql = "INSERT INTO data(topic, value) VALUES (%s, %s)"
    data = (msg.topic, value)

    cursor.execute(sql, data)
    db.commit()

    print("Data inserted successfully")


sub_cli.on_connect = on_connect
sub_cli.on_message = on_message


sub_cli.connect(host='127.0.0.1', port=1883)


sub_cli.loop_forever()