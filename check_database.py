import os
import chromadb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_DIR = os.path.join(BASE_DIR, "database")

client = chromadb.PersistentClient(path=DATABASE_DIR)

collection = client.get_collection(
    name="university_admissions"
)

print("Total stored chunks:", collection.count())

results = collection.get(limit=3)

print("\nStored document samples:")

for document in results["documents"]:
    print("--------------------")
    print(document[:300])
