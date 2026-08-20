from database import obtener_conexion

def ejecutar_pruebas():
    db = obtener_conexion()
    if db is None:
        return

    # Seleccionar la colección 'usuarios'
    coleccion_usuarios = db['usuarios']

    # 1. EJEMPLO DE INSERCIÓN (Create)
    nuevo_usuario = {"nombre": "Kamila", "correo": "kamila@example.com", "rol": "estudiante"}
    resultado = coleccion_usuarios.insert_one(nuevo_usuario)
    print(f"\nUsuario insertado con el ID: {resultado.inserted_id}")

    # 2. EJEMPLO DE LECTURA (Read)
    print("\nLista de usuarios en la base de datos:")
    for usuario in coleccion_usuarios.find():
        print(f"- {usuario['nombre']} ({usuario['correo']})")

if __name__ == "__main__":
    ejecutar_pruebas()
