import pymongo

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["practise_database"]
collection=db["practise"]

print(list(collection.find()))

s=input("What u want to search:")
w=input("Name:")
print(collection.find_one({s:w}))