import backendcore.data.db_connect as dbc
from sentence_transformers import SentenceTransformer
# from transformers import GPT2TokenizerFast

model = SentenceTransformer('obrizum/all-MiniLM-L6-v2')

def stringEncoding(model, str):
    return model.encode(str).tolist()

# connect to Atlas cluster
client = dbc.connectDB()

def encodeDatabase(db, collection_name, collection_embeddings_name, key):
  embedding_key = key + "_embedding"
  collection = dbc.get_collect(db, collection_name)
  for item in collection.find():
    try:
      item[embedding_key] = stringEncoding(model, item[key])
    except:
      print(item['name'], 'has no key', key)
    try:
      dbc.upsert_doc(db, collection_embeddings_name, {'_id': item['_id']}, item)
    except:
      print('\nSomething up with this one:', item['name'], '\n')
    print('|', end='')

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
queryString = 'large tools for doing farmwork'
limit = 10
results = queryVectorSearch('apiDB', 'API_embeddings', 'API_vector_index', 'name_embedding', queryString, 500, limit)
print("\nTop", limit, "results for query string '" + queryString + "':\n")
for i in results:
  print(i['name'])
print()