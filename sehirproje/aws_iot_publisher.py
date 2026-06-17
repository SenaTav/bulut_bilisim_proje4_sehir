import os
import json
from dotenv import load_dotenv
from awscrt import mqtt
from awsiot import mqtt_connection_builder


load_dotenv()

endpoint = os.getenv("AWS_IOT_ENDPOINT")
topic = os.getenv("AWS_IOT_TOPIC")

cert_path = "certs/device.pem.crt"
key_path = "certs/private.pem.key"
root_ca_path = "certs/AmazonRootCA1.pem"
client_id = "smart_city_sensor_client"


mqtt_connection = mqtt_connection_builder.mtls_from_path(
    endpoint=endpoint,
    cert_filepath=cert_path,
    pri_key_filepath=key_path,
    ca_filepath=root_ca_path,
    client_id=client_id,
    clean_session=False,
    keep_alive_secs=30
)


def connect_to_aws_iot():
    connect_future = mqtt_connection.connect()
    connect_future.result()


def publish_sensor_data(data):
    payload = json.dumps(data, ensure_ascii=False)

    publish_future, packet_id = mqtt_connection.publish(
        topic=topic,
        payload=payload,
        qos=mqtt.QoS.AT_LEAST_ONCE
    )

    publish_future.result()

    return packet_id


def disconnect_from_aws_iot():
    disconnect_future = mqtt_connection.disconnect()
    disconnect_future.result()