import os
from dotenv import load_dotenv
from pymongo import MongoClient


load_dotenv()

mongo_uri = os.getenv("MONGO_URI")

client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)

database = client["smart_city_db"]

sensor_collection = database["sensor_data_from_lambda"]


def insert_sensor_data(data):
    data_to_insert = data.copy()
    result = sensor_collection.insert_one(data_to_insert)
    return str(result.inserted_id)


def get_latest_sensor_data(limit=20):
    records = list(sensor_collection.find().sort("_id", -1).limit(limit))

    for record in records:
        record["_id"] = str(record["_id"])

    return records


def get_dashboard_stats():
    total_records = sensor_collection.count_documents({})

    latest_record = sensor_collection.find_one(sort=[("_id", -1)])

    if latest_record:
        latest_record["_id"] = str(latest_record["_id"])

    pipeline = [
        {
            "$group": {
                "_id": None,
                "avg_temperature": {"$avg": "$temperature"},
                "avg_air_quality": {"$avg": "$air_quality"},
                "avg_traffic_density": {"$avg": "$traffic_density"},
                "avg_parking_occupancy": {"$avg": "$parking_occupancy"},
                "avg_noise_level": {"$avg": "$noise_level"}
            }
        }
    ]

    result = list(sensor_collection.aggregate(pipeline))

    if result:
        averages = result[0]
    else:
        averages = {
            "avg_temperature": 0,
            "avg_air_quality": 0,
            "avg_traffic_density": 0,
            "avg_parking_occupancy": 0,
            "avg_noise_level": 0
        }

    stats = {
        "total_records": total_records,
        "latest_record": latest_record,
        "averages": {
            "temperature": round(averages.get("avg_temperature", 0), 2),
            "air_quality": round(averages.get("avg_air_quality", 0), 2),
            "traffic_density": round(averages.get("avg_traffic_density", 0), 2),
            "parking_occupancy": round(averages.get("avg_parking_occupancy", 0), 2),
            "noise_level": round(averages.get("avg_noise_level", 0), 2)
        }
    }

    return stats