from pymongo import MongoClient

class AnimalShelter(object):
    def __init__(self, username, password):
        USER = "aacuser"
        PASS = "NewStrongPassword123!"
        HOST = "localhost"
        PORT = 27017
        DB = "aac"
        COL = "animals"

        uri = f"mongodb://{USER}:{PASS}@{HOST}:{PORT}/{DB}?authSource=aac"
        self.client = MongoClient(uri)
        self.database = self.client[DB]
        self.collection = self.database[COL]


    # Create method to implement the C in CRUD.
    def create(self, data):
        """
        Insert a single document into the animals collection.
        Returns True if insert succeeds, False otherwise.
        """
        if data is None or not isinstance(data, dict):
            return False
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except Exception:
            return False

    # Read method to implement the R in CRUD.
    def read(self, query):
        """
        Read documents from the animals collection.
        Returns a list of documents that match the query.
        If query is None, return all documents.
        """
        if query is None:
            query = {}
        try:
            cursor = self.collection.find(query)
            results = list(cursor)
            return results
        except Exception:
            return []

    # Update method to implement the U in CRUD.
    def update(self, query, new_values):
        """
        Update documents in the animals collection.
        query: filter dict to match documents.
        new_values: dict of fields to set (without $set).
        Returns the number of documents modified.
        """
        if query is None or new_values is None:
            return 0
        try:
            result = self.collection.update_many(query, {"$set": new_values})
            return result.modified_count
        except Exception:
            return 0

    # Delete method to implement the D in CRUD.
    def delete(self, query):
        """
        Delete documents from the animals collection.
        query: filter dict to match documents.
        Returns the number of documents deleted.
        """
        if query is None:
            return 0
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except Exception:
            return 0

