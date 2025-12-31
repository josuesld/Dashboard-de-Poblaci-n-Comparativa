"""
exportador.py
Módulo para exportar datos a Excel o CSV.
"""

def exportar_excel(df, nombre_archivo="datos.xlsx"):
    """Exporta un DataFrame a Excel."""
    df.to_excel(nombre_archivo, index=False)
    print(f"✅ Archivo exportado: {nombre_archivo}")
