# Proyecto: Catálogo de libros

Este proyecto contiene un catálogo de 40 libros (29 clásicos literarios y 11 de autoayuda) y scripts para insertar y listar los registros en una base de datos MongoDB.

Archivos principales
- `database.py`: función `obtener_conexion()` que devuelve la conexión a la base de datos (usa la variable de entorno `MONGO_URI` o `mongodb://localhost:27017/` por defecto).
- `catalogo_completo.py`: lista de 40 libros y funciones `insertar_libros()` y `listar_libros()`.
- `app.py`: ejemplo de uso de la conexión y operaciones CRUD básicas.

Requisitos
- Python 3.8+ (se usó un `venv` en este proyecto).
- MongoDB en ejecución o una URI de MongoDB accesible.

Instalación

1. Crear y activar un entorno virtual (Windows - PowerShell):

```powershell
python -m venv venv
./venv/Scripts/Activate.ps1
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Crear un archivo `.env` en la raíz del proyecto con la variable `MONGO_URI` (opcional). Ejemplo:

```
MONGO_URI=mongodb://localhost:27017/
```

Uso

Para insertar y listar los 40 libros en la colección `catalogo`, ejecutar:

```bash
python catalogo_completo.py
```

Notas
- `database.py` imprime un mensaje al conectar exitosamente.
- `catalogo_completo.py` usa `replace_one(..., upsert=True)` para evitar duplicados y permitir re-ejecuciones seguras.
- Si deseas cambiar el nombre de la base de datos o la colección, edita `database.py` y/o `catalogo_completo.py` según corresponda.

¿Siguiente paso?
- Puedo crear un commit con estos cambios si quieres, o añadir tests/CI.
