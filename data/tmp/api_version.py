
SERVER_API = os.getenv.get(SERVER_API, None)

if SERVER_API is not None:
    server_api = ServerApi(SERVER_API)

