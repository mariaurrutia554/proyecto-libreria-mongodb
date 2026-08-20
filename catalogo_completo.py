from database import obtener_conexion

# Lista de 40 libros (29 clásicos + 11 autoayuda/famosos)
libros = [
    {"titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "genero": "Novela clásica", "precio": 24.90, "stock_fisico": 10, "stock_online": 50, "formato": "Impreso"},
    {"titulo": "Orgullo y prejuicio", "autor": "Jane Austen", "genero": "Romance/Novela", "precio": 14.50, "stock_fisico": 8, "stock_online": 60, "formato": "Impreso"},
    {"titulo": "La Odisea", "autor": "Homero", "genero": "Épica", "precio": 12.00, "stock_fisico": 5, "stock_online": 40, "formato": "Impreso"},
    {"titulo": "El Principito", "autor": "Antoine de Saint-Exupéry", "genero": "Infantil/Novela filosófica", "precio": 10.00, "stock_fisico": 15, "stock_online": 80, "formato": "Impreso"},
    {"titulo": "Romeo y Julieta", "autor": "William Shakespeare", "genero": "Tragedia", "precio": 9.50, "stock_fisico": 7, "stock_online": 70, "formato": "Impreso"},
    {"titulo": "Crimen y castigo", "autor": "Fiódor Dostoyevski", "genero": "Novela psicológica", "precio": 13.50, "stock_fisico": 6, "stock_online": 30, "formato": "Impreso"},
    {"titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "genero": "Realismo mágico", "precio": 18.00, "stock_fisico": 12, "stock_online": 100, "formato": "Impreso"},
    {"titulo": "La Divina Comedia", "autor": "Dante Alighieri", "genero": "Poesía épica", "precio": 20.00, "stock_fisico": 4, "stock_online": 20, "formato": "Impreso"},
    {"titulo": "Hamlet", "autor": "William Shakespeare", "genero": "Tragedia", "precio": 11.00, "stock_fisico": 5, "stock_online": 35, "formato": "Impreso"},
    {"titulo": "Anna Karenina", "autor": "Leo Tolstoy", "genero": "Novela", "precio": 16.00, "stock_fisico": 6, "stock_online": 40, "formato": "Impreso"},
    {"titulo": "Guerra y paz", "autor": "Leo Tolstoy", "genero": "Novela histórica", "precio": 22.00, "stock_fisico": 3, "stock_online": 15, "formato": "Impreso"},
    {"titulo": "Los hermanos Karamázov", "autor": "Fiódor Dostoyevski", "genero": "Filosófico", "precio": 17.00, "stock_fisico": 4, "stock_online": 25, "formato": "Impreso"},
    {"titulo": "Madame Bovary", "autor": "Gustave Flaubert", "genero": "Realismo", "precio": 14.00, "stock_fisico": 5, "stock_online": 20, "formato": "Impreso"},
    {"titulo": "Moby-Dick", "autor": "Herman Melville", "genero": "Aventura", "precio": 15.00, "stock_fisico": 4, "stock_online": 30, "formato": "Impreso"},
    {"titulo": "Frankenstein", "autor": "Mary Shelley", "genero": "Gótica/Ciencia ficción", "precio": 12.50, "stock_fisico": 6, "stock_online": 40, "formato": "Impreso"},
    {"titulo": "Drácula", "autor": "Bram Stoker", "genero": "Terror", "precio": 13.00, "stock_fisico": 5, "stock_online": 35, "formato": "Impreso"},
    {"titulo": "El retrato de Dorian Gray", "autor": "Oscar Wilde", "genero": "Filosófica", "precio": 11.50, "stock_fisico": 6, "stock_online": 40, "formato": "Impreso"},
    {"titulo": "El extranjero", "autor": "Albert Camus", "genero": "Existencialismo", "precio": 10.50, "stock_fisico": 8, "stock_online": 50, "formato": "Impreso"},
    {"titulo": "Ficciones", "autor": "Jorge Luis Borges", "genero": "Cuentos", "precio": 14.00, "stock_fisico": 7, "stock_online": 45, "formato": "Impreso"},
    {"titulo": "La Ilíada", "autor": "Homero", "genero": "Épica", "precio": 12.00, "stock_fisico": 5, "stock_online": 30, "formato": "Impreso"},
    {"titulo": "Siddhartha", "autor": "Hermann Hesse", "genero": "Filosófico", "precio": 9.99, "stock_fisico": 10, "stock_online": 60, "formato": "Impreso"},
    {"titulo": "El proceso", "autor": "Franz Kafka", "genero": "Novela", "precio": 11.00, "stock_fisico": 6, "stock_online": 25, "formato": "Impreso"},
    {"titulo": "Las uvas de la ira", "autor": "John Steinbeck", "genero": "Realista", "precio": 13.00, "stock_fisico": 4, "stock_online": 20, "formato": "Impreso"},
    {"titulo": "Matar a un ruiseñor", "autor": "Harper Lee", "genero": "Novela", "precio": 12.50, "stock_fisico": 6, "stock_online": 40, "formato": "Impreso"},
    {"titulo": "El viejo y el mar", "autor": "Ernest Hemingway", "genero": "Novela corta", "precio": 9.50, "stock_fisico": 10, "stock_online": 50, "formato": "Impreso"},
    {"titulo": "La isla del tesoro", "autor": "Robert Louis Stevenson", "genero": "Aventura", "precio": 8.99, "stock_fisico": 8, "stock_online": 35, "formato": "Impreso"},
    {"titulo": "Robinson Crusoe", "autor": "Daniel Defoe", "genero": "Aventura", "precio": 10.00, "stock_fisico": 7, "stock_online": 30, "formato": "Impreso"},
    {"titulo": "La metamorfosis", "autor": "Franz Kafka", "genero": "Novela corta", "precio": 8.50, "stock_fisico": 9, "stock_online": 55, "formato": "Impreso"},
    {"titulo": "Los Miserables", "autor": "Victor Hugo", "genero": "Novela histórica", "precio": 19.00, "stock_fisico": 3, "stock_online": 20, "formato": "Impreso"},

    # 11 autoayuda / desarrollo personal (incluye algunos títulos solicitados)
    {"titulo": "Hábitos atómicos", "autor": "James Clear", "genero": "Autoayuda/Productividad", "precio": 16.00, "stock_fisico": 20, "stock_online": 200, "formato": "Impreso"},
    {"titulo": "El arte de no amargarse la vida", "autor": "Rafael Santandreu", "genero": "Autoayuda/Psicología", "precio": 14.00, "stock_fisico": 18, "stock_online": 150, "formato": "Impreso"},
    {"titulo": "La sombra del viento", "autor": "Carlos Ruiz Zafón", "genero": "Ficción/Novela", "precio": 18.00, "stock_fisico": 12, "stock_online": 90, "formato": "Impreso"},
    {"titulo": "El poder del ahora", "autor": "Eckhart Tolle", "genero": "Espiritualidad/Autoayuda", "precio": 15.50, "stock_fisico": 14, "stock_online": 120, "formato": "Impreso"},
    {"titulo": "Los 7 hábitos de la gente altamente efectiva", "autor": "Stephen R. Covey", "genero": "Autoayuda/Gestión", "precio": 17.00, "stock_fisico": 10, "stock_online": 110, "formato": "Impreso"},
    {"titulo": "Cómo ganar amigos e influir sobre las personas", "autor": "Dale Carnegie", "genero": "Autoayuda/Comunicación", "precio": 13.50, "stock_fisico": 16, "stock_online": 140, "formato": "Impreso"},
    {"titulo": "Piense y hágase rico", "autor": "Napoleon Hill", "genero": "Autoayuda/Finanzas personales", "precio": 12.00, "stock_fisico": 15, "stock_online": 100, "formato": "Impreso"},
    {"titulo": "El monje que vendió su Ferrari", "autor": "Robin Sharma", "genero": "Autoayuda/Desarrollo personal", "precio": 11.50, "stock_fisico": 14, "stock_online": 95, "formato": "Impreso"},
    {"titulo": "Mindset: La actitud del éxito", "autor": "Carol S. Dweck", "genero": "Psicología/Autoayuda", "precio": 14.50, "stock_fisico": 12, "stock_online": 85, "formato": "Impreso"},
    {"titulo": "El hombre en busca de sentido", "autor": "Viktor Frankl", "genero": "Psicología/Autobiografía", "precio": 12.00, "stock_fisico": 11, "stock_online": 90, "formato": "Impreso"},
    {"titulo": "La semana laboral de 4 horas", "autor": "Tim Ferriss", "genero": "Productividad/Negocios", "precio": 15.00, "stock_fisico": 13, "stock_online": 105, "formato": "Impreso"}
]


def insertar_libros():
    """Inserta o actualiza los 40 libros en la colección 'catalogo'."""
    db = obtener_conexion()
    if db is None:
        print("No hay conexión a la base de datos. Abortando inserción.")
        return

    coleccion = db['catalogo']
    operaciones = 0
    for libro in libros:
        filtro = {"titulo": libro["titulo"], "autor": libro["autor"]}
        # Usar replace_one con upsert para evitar duplicados y permitir re-ejecutar
        resultado = coleccion.replace_one(filtro, libro, upsert=True)
        if resultado.upserted_id or resultado.modified_count:
            operaciones += 1

    print(f"Inserción/actualización completada. Documentos afectados: {operaciones}")


def listar_libros():
    """Lista todos los libros de la colección 'catalogo' en consola."""
    db = obtener_conexion()
    if db is None:
        print("No hay conexión a la base de datos. Abortando listado.")
        return

    coleccion = db['catalogo']
    for libro in coleccion.find().sort([('titulo', 1)]):
        print(f"- {libro.get('titulo')} — {libro.get('autor')} | {libro.get('genero')} | Precio: {libro.get('precio')} | Stock físico: {libro.get('stock_fisico')} | Stock online: {libro.get('stock_online')} | Formato: {libro.get('formato')}")


if __name__ == "__main__":
    # Al ejecutar el módulo directamente, inserta y luego lista los libros
    insertar_libros()
    listar_libros()
