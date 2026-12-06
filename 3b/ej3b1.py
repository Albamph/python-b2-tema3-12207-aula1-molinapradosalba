"""
Enunciado:
Desarrolla un decorador de función para medir el tiempo de ejecución de la función decorada
la finalidad es calcular el tiempo que toma guardar un DataFrames de Pandas en formatos: 
(JSON, CSV y Excel).

Las funciones a desarrollar son:
    - measure_time(func): Decorador que mide el tiempo de ejecución de una función.
        Parámetros: func (function): Función a decorar.
        Salida: El tiempo de ejecución debe ser impreso en el formato: 
        "Execution time of [nombre_de_la_función]: [tiempo] seconds."

Funciones existentes:
    - df_to_json(df, filename): Exporta un DataFrame a un archivo JSON.
    - df_to_csv(df, filename): Exporta un DataFrame a un archivo CSV.
    - df_to_excel(df, filename): Exporta un DataFrame a un archivo Excel.
    
Ejemplo:
    df_from_json, used_params_json = df_to_json(df_credit, 'data/output/df_to_json_credit.json')
    
Salida esperada:
    - Para cada función de exportación, se debe imprimir el tiempo de ejecución correspondiente.
"""


import time
from typing import Tuple, Dict, Any, Callable
import pandas as pd
from pathlib import Path


def measure_time(func: Callable) -> Callable:
    def wrapper(*args, **kwargs) -> Tuple[Any, float]:
        # Apuntem l'hora d'inici, executem la funció original
        # i calculem quant ha trigat
        start = time.perf_counter()
        result = func(*args, **kwargs)
        execution_time = time.perf_counter() - start

        print(f"Execution time of {func.__name__}: "
              f"{execution_time} seconds.")
        # Retornem el resultat original i el temps
        return result, execution_time
    return wrapper


@measure_time
def df_to_json(df: pd.DataFrame, filename: str,
               path_output: Path) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    params = {"orient": "records", "lines": True}
    df.to_json(path_output / filename, **params)
    loaded_df = pd.read_json(path_output / filename, lines=params["lines"],
                             orient=params["orient"])
    return loaded_df, params


@measure_time
def df_to_csv(df: pd.DataFrame, filename: str,
              path_output: Path) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    params = {"sep": ";", "header": None, "encoding": "utf-8"}
    # Escrivim sense capçalera ni índex, i llegim amb header=None
    df.to_csv(path_output / filename, sep=params["sep"], header=False,
              index=False, encoding=params["encoding"])
    loaded_df = pd.read_csv(path_output / filename, sep=params["sep"],
                            header=params["header"],
                            encoding=params["encoding"])
    return loaded_df, params


@measure_time
def df_to_excel(df: pd.DataFrame, filename: str,
                path_output: Path) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    params = {"sheet_name": "Pandas to Excel"}
    df.to_excel(path_output / filename, index=False, **params)
    loaded_df = pd.read_excel(path_output / filename, **params)
    return loaded_df, params


if __name__ == "__main__":
    path = Path(__file__).parent
    df_credit = pd.read_csv(path / "data/german_credit_data.csv")
    path_output = path / "data/output"
    path_output.mkdir(parents=True, exist_ok=True)

    (df_json, params_json), time_json = df_to_json(
        df_credit, "df_to_json_credit.json", path_output
    )
    (df_csv, params_csv), time_csv = df_to_csv(
        df_credit, "df_to_csv_credit.csv", path_output
    )
    (df_excel, params_excel), time_excel = df_to_excel(
        df_credit, "credit.xlsx", path_output
    )


# Para probar el código, descomenta las siguientes líneas
# if __name__ == "__main__":
#     path = Path(__file__).parent
#     test_csv_filename = path / "data/german_credit_data.csv"
#     path_output = path / "data/output"
#     path_output.mkdir(parents=True, exist_ok=True)
#     df_credit = pd.read_csv(test_csv_filename)
#     df_from_json, used_params_json = df_to_json(
#         df_credit, "df_to_json_credit.json", path_output
#     )
#     df_from_csv, used_params_csv = df_to_csv(
#         df_credit, "df_to_csv_credit.csv", path_output
#     )
#     df_from_excel, used_params_excel = df_to_excel(
#         df_credit, "credit.xlsx", path_output
#     ) 
