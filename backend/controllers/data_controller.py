from backend.services.db_service import sensor_collection
from math import ceil

def get_sensor_data_paginated(page: int, limit: int):
    skip = (page - 1) * limit
    total_records = sensor_collection.count_documents({})
    total_pages = ceil(total_records / limit)

    records = list(sensor_collection.find().skip(skip).limit(limit).sort("_id", -1))  # Sort by _id descending (newest first)

    # Convert ObjectId to string for JSON serialization
    for record in records:
        record["_id"] = str(record["_id"])

    return {
        "data": records,
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "total_pages": total_pages
    }
