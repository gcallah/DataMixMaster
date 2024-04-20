import backendcore.data.db_connect as dbc
from sentence_transformers import SentenceTransformer
from itertools import chain
# from transformers import GPT2TokenizerFast

model = SentenceTransformer('obrizum/all-MiniLM-L6-v2')

def stringEncoding(model, str):
    return model.encode(str).tolist()

# connect to Atlas cluster
client = dbc.connectDB()

# Create a new collection called collection_embeddings_name that's the same as collection_name
# but with key embedded in a new field called <key>_embedding
def encodeDatabase(db, collection_name, collection_embeddings_name, key):
  embedding_key = key + "_embedding"
  collection = dbc.get_collect(db, collection_name)
  for item in collection.find():
    try:
      item[embedding_key] = stringEncoding(model, item[key])
    except:
      print(item['name'], 'has no key', key)
    try:
     dbc.upsert_doc(db, collection_embeddings_name, {'name': item['name']}, item)
    except Exception as inst:
      print('\nSomething up with this one:', item['name'])
      print('Error type', type(inst), inst.args)

def queryVectorSearch(db, collection, index, path, queryString, numCandidates, limit):
  # define pipeline
  pipeline = [
    {
      '$vectorSearch': {
        'index': index, 
        'path': path, 
        'queryVector': stringEncoding(model, queryString), 
        'numCandidates': numCandidates, 
        'limit': limit,
      }
    }
  ]

  # run pipeline
  return dbc.get_collect(db, collection).aggregate(pipeline)

# encodeDatabase("apiDB", "APIs", "API_embeddings", "name") 
# print('\n\n\n\n')
# encodeDatabase("apiDB", "APIs", "API_embeddings", "descr")

# queryString = 'large tools for farming'
# candidates = 5000
# limit = 5
# results1 = queryVectorSearch('apiDB', 'API_embeddings', 'API_vector_index', "name_embedding", queryString, candidates, limit)
# results2 = queryVectorSearch('apiDB', 'API_embeddings', 'API_vector_index', "descr_embedding", queryString, candidates, limit)
# print("\nTop", limit, "results for query string '" + queryString + "':\n")
# resultList = [x for x in results1]
# for i in results1:
#   print(i['name'])
# print()

# combine = [x for x in chain(results1, results2)]
# for i in combine:
#   print(i['name'])

# print()