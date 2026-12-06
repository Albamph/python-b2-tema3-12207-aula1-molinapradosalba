"""
Enunciado:

En este ejercicio, aplicarás conceptos de programación funcional en Python para enriquecer un
conjunto de datos representando libros. Utilizarás funciones lambda y la función map para añadir
un campo nuevo a cada libro que estime el tiempo de lectura basado en el número de páginas. 

Se te proporciona un archivo JSON que contiene una lista de diccionarios. Cada diccionario
representa un libro con los campos title, author y pages. Tu tarea es añadir un campo adicional
a cada libro llamado reading_time. Este campo estará basado en una estimación de 250 palabras por
página y una velocidad de lectura promedio de 200 palabras por minuto.

Instrucciones:
    - Carga los datos del archivo JSON books_data.json para obtener la lista de libros.
    - Crea una función lambda para calcular el tiempo de lectura estimado para cada libro. El tiempo de lectura se calcula con la fórmula: 
    reading_time = round(pages * 250 / 200), donde pages es el número de páginas del libro.
    - Utiliza la función map para aplicar tu función lambda a la lista de libros, añadiendo el campo reading_time a cada diccionario de libro.
    - Guarda el resultado en un nuevo archivo JSON dentro de un directorio llamado output. Asegúrate de crear el directorio si no existe.
    - Imprime los primeros 3 libros de la lista enriquecida para verificar que el campo reading_time ha sido añadido correctamente.

Ejemplo de Salida Esperada:
{'title': 'Book Title 1', 'author': 'Author A', 'pages': 300, 'reading_time': 375}
{'title': 'Book Title 2', 'author': 'Author B', 'pages': 150, 'reading_time': 188}
{'title': 'Book Title 3', 'author': 'Author C', 'pages': 450, 'reading_time': 562}
"""

from pathlib import Path
import json
import os
from typing import Dict, List, Callable

path = Path(__file__).parent

# Carreguem la llista de llibres del fitxer JSON
with open(path / "data/books_data.json", encoding="utf-8") as file:
    books: List[Dict] = json.load(file)["books"]

# Minuts de lectura: pàgines × 250 paraules / 200 paraules per minut
calculate_reading_time: Callable = lambda book: round(  # noqa: E731
    (book["pages"] * 250) / 200
)

# map: per a cada llibre, en fem una còpia amb el camp reading_time
books_with_reading_time: List[Dict] = list(
    map(lambda book: {**book, "reading_time": calculate_reading_time(book)},
        books)
)

if __name__ == "__main__":
    # Carpeta de sortida (la creem si no existeix)
    save_directory = path / "data/output"
    if not os.path.exists(save_directory):
        os.makedirs(save_directory)

    # Guardem els llibres enriquits en un JSON nou
    with open(save_directory / "books_with_reading_time.json", "w",
              encoding="utf-8") as file:
        json.dump({"books": books_with_reading_time}, file, indent=4)

    # Mostrem els 3 primers
    for book in books_with_reading_time[:3]:
        print(book)

# Para probar el código, descomenta las siguientes líneas
# save_directory: str = path / "data/output"
# if not os.path.exists(save_directory):
#     os.makedirs(save_directory)

# with open(f"{save_directory}/books_with_reading_time.json", "w") as file:
#     json.dump({"books": books_with_reading_time}, file)

# for book in books_with_reading_time[:3]:
#     print(book)
