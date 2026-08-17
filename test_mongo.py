from database.db import client

print("Connected Successfully!")

print(client.list_database_names())