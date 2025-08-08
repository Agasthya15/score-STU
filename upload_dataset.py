import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017")
db=client["Food_prediction"]
collection=db["dataset"]
