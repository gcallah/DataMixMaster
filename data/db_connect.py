"""
This file contains some common MongoDB code.
"""
import os
import json
import pymongo as pm
# from pymongo.server_api import ServerApi
import bson.json_util as bsutil


# all of these will eventually be put in the env:
user_nm = "gcallah"
cloud_svc = "serverlessinstance0.irvgp.mongodb.net"
passwd = os.environ.get("MONGO_PASSWD", '')
cloud_mdb = "mongodb+srv"
db_params = "retryWrites=true&w=majority"

REMOTE = "0"
LOCAL = "1"

client = None


def use_testDB(db_nm):
    if os.environ.get("TEST_MODE", ''):
        db_nm = "test_" + db_nm
    return db_nm


def connectDB():
    """
    This provides a uniform way to connect to the DB across all uses.
    Returns a mongo client object... maybe we shouldn't?
    Also set global client variable.
    """
    global client
    if os.environ.get("LOCAL_MONGO", REMOTE) == LOCAL:
        print("Connecting to Mongo locally.")
        client = pm.MongoClient()
    else:
        print("Connecting to Mongo remotely.")
        # do we need a default DB?
        # skip this for now for local testing.
        # client = pm.MongoClient(f"mongodb+srv://gcallah:{passwd}@"
        #                         + f"{cloud_svc}/{db_nm}?"
        #                         + "retryWrites=true&w=majority",
        #                         server_api=ServerApi('1'))
    return client


def fetch_one(db_nm, collect_nm, filters={}):
    """
    Fetch one record that meets filters.
    """
    return client[db_nm][collect_nm].find_one(filters)


def del_one(db_nm, collect_nm, filters={}):
    """
    Fetch one record that meets filters.
    """
    return client[db_nm][collect_nm].delete_one(filters)


def fetch_all(db_nm, collect_nm, key_nm=None):
    all_docs = {}
    for doc in client[db_nm][collect_nm].find():
        # print(doc)
        all_docs[doc[key_nm]] = json.loads(bsutil.dumps(doc))
    return all_docs


def insert_doc(db_nm, collect_nm, doc):
    client[db_nm][collect_nm].insert_one(doc)
