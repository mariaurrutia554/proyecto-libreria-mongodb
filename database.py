import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv()

# Obtener la URL de conexión (si no existe, usa la local por defecto)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")

def obtener_conexion():
    try:
        cliente = MongoClient(MONGO_URI)
        # Cambia 'mi_proyecto_db' por el nombre que quieras para tu base de datos
        db = cliente['mi_proyecto_db']
        print("¡Conexión exitosa a MongoDB!")
        return db
    except Exception as e:
        print(f"Error al conectar a MongoDB: {e}")
        return None
