"""
extractor.py
Módulo para extracción de datos desde APIs o bases de datos.
"""

import requests
import pandas as pd

def obtener_datos_api(url: str) -> pd.DataFrame:
    """Obtiene datos desde una API REST y los convierte en DataFrame."""
    response = requests.get(url)
    response.raise_for_status()  # lanza error si la petición falla
    
    data = response.json()
    
    # Validar que haya datos en la segunda parte
    if len(data) > 1 and data[1] is not None:
        return pd.DataFrame(data[1])
    else:
        print("⚠️ No se encontraron registros en la API.")
        return pd.DataFrame()
