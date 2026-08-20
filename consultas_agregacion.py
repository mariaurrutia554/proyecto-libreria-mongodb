from database import obtener_conexion
import pprint

pp = pprint.PrettyPrinter(indent=2)


def crear_indice_genero(coleccion):
    """Crea un índice en el campo 'genero' y devuelve el nombre del índice."""
    nombre_indice = coleccion.create_index([('genero', 1)])
    print(f"Índice creado: {nombre_indice}")
    return nombre_indice


def consulta_1_promedio_por_genero(coleccion):
    """Agrupa libros impresos con precio >= 15 por género, calcula avg precio y stock total."""
    pipeline = [
        {"$match": {"formato": "Impreso", "precio": {"$gte": 15}}},
        {"$group": {
            "_id": "$genero",
            "avgPrecio": {"$avg": "$precio"},
            "count": {"$sum": 1},
            "stockTotal": {"$sum": {"$add": ["$stock_fisico", "$stock_online"]}}
        }},
        {"$sort": {"avgPrecio": -1}}
    ]
    print("\nConsulta 1 — Promedio por género (Impreso, precio>=15):")
    resultados = list(coleccion.aggregate(pipeline))
    pp.pprint(resultados)
    return resultados


def consulta_2_autores_top(coleccion):
    """Cuenta libros por autor, filtra autores con >=2 títulos, ordena por cantidad."""
    pipeline = [
        {"$group": {
            "_id": "$autor",
            "libros": {"$sum": 1},
            "precioMax": {"$max": "$precio"}
        }},
        {"$match": {"libros": {"$gte": 2}}},
        {"$sort": {"libros": -1, "precioMax": -1}},
        {"$limit": 10}
    ]
    print("\nConsulta 2 — Autores con >=2 títulos (top 10):")
    resultados = list(coleccion.aggregate(pipeline))
    pp.pprint(resultados)
    return resultados


def consulta_3_top_por_genero(coleccion):
    """Para cada género, lista los 5 títulos con más stock online, ordenados por precio descendente."""
    pipeline = [
        {"$match": {"genero": {"$exists": True}}},
        {"$sort": {"stock_online": -1, "precio": -1}},
        {"$group": {
            "_id": "$genero",
            "top": {"$push": {"titulo": "$titulo", "autor": "$autor", "precio": "$precio", "stock_online": "$stock_online"}}
        }},
        {"$project": {"top": {"$slice": ["$top", 5]}}},
        {"$sort": {"_id": 1}}
    ]
    print("\nConsulta 3 — Top 5 por género (más stock online):")
    resultados = list(coleccion.aggregate(pipeline))
    pp.pprint(resultados)
    return resultados


def demostrar_explain(coleccion, filtro):
    """Muestra el explain() de una consulta que usa el campo 'genero' (para ver uso del índice).
    Usa el comando `explain` a nivel de base de datos para compatibilidad con distintas versiones de PyMongo.
    """
    print(f"\nEjecutando explain() para filtro: {filtro}")
    db = coleccion.database
    # Construir el cuerpo del comando explain con la operación find
    find_cmd = {
        'find': coleccion.name,
        'filter': filtro,
        'sort': {'precio': -1}
    }
    explain_res = db.command('explain', find_cmd, verbosity='executionStats')

    # Imprimir partes relevantes
    pp.pprint({
        'queryPlanner': explain_res.get('queryPlanner'),
        'executionStats': {
            'nReturned': explain_res.get('executionStats', {}).get('nReturned'),
            'executionTimeMillis': explain_res.get('executionStats', {}).get('executionTimeMillis')
        }
    })
    return explain_res


def main():
    db = obtener_conexion()
    if db is None:
        print("No hay conexión a la base de datos. Abortando.")
        return

    coleccion = db['catalogo']

    # 1) Crear índice en 'genero'
    indice = crear_indice_genero(coleccion)

    # 2) Ejecutar 3 consultas de agregación
    consulta_1_promedio_por_genero(coleccion)
    consulta_2_autores_top(coleccion)
    consulta_3_top_por_genero(coleccion)

    # 3) Demostrar explain() para un filtro sobre 'genero'
    # Elegimos un género probable presente en la colección
    filtro = {"genero": "Autoayuda/Productividad"}
    explain_res = demostrar_explain(coleccion, filtro)

    # Indicar si el plan ganador usa un IXSCAN (índice)
    winning = explain_res.get('queryPlanner', {}).get('winningPlan', {})
    plan_str = str(winning)
    usa_indice = 'IXSCAN' in plan_str or 'indexName' in plan_str
    print(f"\n¿El plan ganador usa índice? {'Sí' if usa_indice else 'No'}")


if __name__ == '__main__':
    main()
