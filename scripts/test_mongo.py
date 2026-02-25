from pymongo import MongoClient

uri = "mongodb+srv://helmaafifah14_db_user:Banjarbaru23@cluster0.x55nnng.mongodb.net/?appName=Cluster0"
try:
    client = MongoClient(uri)
    print("Koneksi berhasil!")
    print(client.list_database_names())
except Exception as e:
    print("Koneksi gagal:", e)