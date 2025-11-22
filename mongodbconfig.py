from pymongo import MongoClient
import json

client = MongoClient("mongodb://localhost:27017/")

def list_databases():
    return client.list_database_names()

def get_database(db_name):
    return client[db_name]

def get_collection(db_name, collection_name):  
    db = get_database(db_name)
    return db[collection_name]

def get_all_documents(db_name, collection_name):
    collection = get_collection(db_name, collection_name)
    return list(collection.find({}, {"_id": 0}))

def get_documents(db_name, collection_name, query):
    collection = get_collection(db_name, collection_name)
    #return json.dumps(list(collection.aggregate(query)), indent=4, sort_keys=True, ensure_ascii=False)
    return list(collection.aggregate(query))
    
def get_documents_no_serialized(db_name, collection_name, query):
    collection = get_collection(db_name, collection_name)
    return list(collection.aggregate(query))


def update_documents(db_name, collection_name, query_filter, query_update):
    collection = get_collection(db_name, collection_name)
    return collection.update_many(query_filter, query_update).modified_count

def delete_documents(db_name, collection_name, query):
    collection = get_collection(db_name, collection_name)
    return collection.delete_many(query).deleted_count

def delete_all_documents(db_name, collection_name):
    collection = get_collection(db_name, collection_name)
    return collection.delete_many({}).deleted_count

def import_dataset(db_name, collection_name, dataset):
    collection = get_collection(db_name, collection_name)
    with open(dataset, "r", encoding="utf-8") as file:
        data = json.load(file)
        collection.insert_many(data)
    
    