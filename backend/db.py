from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

# Try to connect to MongoDB, but handle connection errors gracefully
chats_collection = None
try:
    # Connect to local MongoDB instance with a short timeout
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000)
    # Test the connection
    client.server_info()
    # Define the database name
    db = client['health_assistant']
    # Define the collection for chats
    chats_collection = db['chats']
    print("MongoDB connection successful")
except (ConnectionFailure, ServerSelectionTimeoutError, Exception) as e:
    print(f"MongoDB connection failed: {e}")
    print("Continuing without database - chat history will not be saved")
    chats_collection = None