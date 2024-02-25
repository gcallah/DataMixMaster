"""
This program is written to import text JSON files into Mongo collections.
It assumes the JSON files have the structure:
    [
        { "fld_name": "value", more fields },
        { some more fields },
        .
        .
        .
        { some more fields }
    ]
"""
import sys
import json

import backendcore.data.db_connect as dbc


def read_collection(json_version):
    """
    A function to read a colleciton off of disk.
    """
    try:
        with open(json_version) as file:
            return json.loads(file.read())
    except FileNotFoundError:
        print(f"{json_version} not found.")
        return None


client = dbc.connectDB()
print(client)

if len(sys.argv) < 4:
    print(f"Usage: {sys.argv[0]} db_name collection_name json_path")
    exit(1)

db = client[sys.argv[1]]
print(db)

collect_nm = sys.argv[2]
print(f"{collect_nm=}")
collection = db[collect_nm]

json_file = sys.argv[3] + '/' + collect_nm + ".json"
print(f"{json_file=}")

collect = read_collection(json_file)

for entity in collect:
    print(f"{entity=}")
    collection.insert_one(entity)

print(collection)
