from extractor import obtener_datos_api
from procesador import procesar_datos
from exportador import exportar_excel
from visualizador import iniciar_dashboard

# Lista de países (Colombia, México, Argentina)
URLS = [
    "http://api.worldbank.org/v2/country/CO/indicator/SP.POP.TOTL?format=json",
    "http://api.worldbank.org/v2/country/MX/indicator/SP.POP.TOTL?format=json",
    "http://api.worldbank.org/v2/country/AR/indicator/SP.POP.TOTL?format=json"
]

def main():
    # Extraer datos de todos los países
    dfs = [obtener_datos_api(url) for url in URLS]

    # Procesar datos
    df_final = procesar_datos(dfs)

    # Exportar resultados
    exportar_excel(df_final, "poblacion_paises.xlsx")

    # Visualizar resultados
    iniciar_dashboard(df_final)

if __name__ == "__main__":
    main()
