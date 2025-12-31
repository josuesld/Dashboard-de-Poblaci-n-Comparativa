import pandas as pd

def procesar_datos(lista_dfs):
    """Une y procesa datos de varios países."""
    frames = []
    for df in lista_dfs:
        if "country" in df.columns:
            pais = df["country"].iloc[0]["value"]
        else:
            pais = "Desconocido"
        temp = df[["date", "value"]].dropna()
        temp["date"] = temp["date"].astype(int)
        temp["value"] = temp["value"].astype(int)
        temp["country"] = pais
        frames.append(temp)

    # Unir todos los países
    df_final = pd.concat(frames)
    df_final = df_final.sort_values(["country", "date"])
    return df_final
