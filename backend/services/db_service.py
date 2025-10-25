import os
from pymongo import MongoClient
from urllib.parse import quote_plus, urlparse, urlunparse

# MongoDB connection (local or cloud)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
print(f"MONGO_URI: {MONGO_URI}")

fallback = False
# If MONGO_URI is not set, use default local
if MONGO_URI == "mongodb://localhost:27017/":
    client = MongoClient(MONGO_URI)
    db_name = "predictive_maintenance_db"
    collection_name = "sensor_data"
else:
    # Properly escape the password in the URI
    try:
        parsed = urlparse(MONGO_URI)
        escaped_username = quote_plus(parsed.username)
        escaped_password = quote_plus(parsed.password)
        netloc = f"{escaped_username}:{escaped_password}@{parsed.hostname}"
        if parsed.port:
            netloc += f":{parsed.port}"
        MONGO_URI = urlunparse((parsed.scheme, netloc, parsed.path, parsed.params, parsed.query, parsed.fragment))
        print(f"Escaped MONGO_URI: {MONGO_URI}")
        client = MongoClient(MONGO_URI)
        db_name = "predpostai"
        collection_name = "Sensordata"
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        print("Falling back to local MongoDB")
        client = MongoClient("mongodb://localhost:27017/")
        db_name = "predictive_maintenance_db"
        collection_name = "sensor_data"
        fallback = True
        print("✅ Connected to local MongoDB successfully.")

# Create or connect to database
db = client[db_name]

# Collection for sensor data
sensor_collection = db[collection_name]

# Collections for readings and alerts (from database.py)
readings_col = db['readings']
alerts_col = db['alerts']

if not fallback:
    print("✅ Connected to MongoDB successfully.")
    def initialize_collections():
        """Ensure necessary collections exist."""
        try:
            existing_collections = db.list_collection_names()
            required_collections = [collection_name, 'readings', 'alerts']

            for coll in required_collections:
                if coll not in existing_collections:
                    db.create_collection(coll)
                    print(f"Created collection: {coll}")
                else:
                    print(f"Collection already exists: {coll}")
        except Exception as e:
            print(f"Error initializing collections: {e}")
            # Skip initialization if connection fails
    initialize_collections()
else:
    print("✅ Connected to local MongoDB successfully.")

# Example function to insert a sample record
def insert_sample_record(record):
    try:
        sensor_collection.insert_one(record)
        print("Inserted record:", record)
    except Exception as e:
        print(f"Error inserting record: {e}")
# Example usage
# insert_sample_record({
#     "temperature": 75.0,
#     "vibration": 0.02,
#     "rpm_dev": 150,
#     "current_delta": 0.5,
#     "label": 0
# }) # 0 = Normal, 1 = Fault

# Example function to fetch all records
def fetch_all_records():
    try:
        records = list(sensor_collection.find())
        return records
    except Exception as e:
        print(f"Error fetching records: {e}")
        return []
# Example usage
# records = fetch_all_records()
# print("Fetched records:", records)