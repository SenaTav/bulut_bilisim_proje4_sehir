import random
import json
from datetime import datetime
import time
from aws_iot_publisher import connect_to_aws_iot, publish_sensor_data, disconnect_from_aws_iot


def generate_sensor_data():
    districts = ["Kadikoy", "Besiktas", "Uskudar", "Sisli", "Bakirkoy"]

    data = {
        "device_id": f"Akıllı Sensör {random.randint(1, 5)}",
        "city": "Istanbul",
        "district": random.choice(districts),
        "temperature": round(random.uniform(18, 35), 2),
        "air_quality": random.randint(20, 100),
        "traffic_density": random.randint(0, 100),
        "parking_occupancy": random.randint(0, 100),
        "noise_level": random.randint(30, 90),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    return data


try:
    connect_to_aws_iot()
    print("AWS IoT Core bağlantısı kuruldu.")

    while True:
        sensor_data = generate_sensor_data()

        packet_id = publish_sensor_data(sensor_data)

        json_data = json.dumps(sensor_data, indent=4, ensure_ascii=False)

        print(json_data)
        print(f"AWS IoT packet ID: {packet_id}")
        print("-" * 50)

        time.sleep(3)

except KeyboardInterrupt:
    print("\nSensör simülasyonu durduruldu.")

finally:
    disconnect_from_aws_iot()