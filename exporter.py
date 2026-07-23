import pandas as pd


def pasar_lista_excel(lista):
    datos = [p.__dict__ for p in lista]
    df = pd.DataFrame(datos)
    df.to_excel("./output/empresas_excel.xlsx", index=False, sheet_name="Empresas")
    return df


def pasar_lista_csv(lista):
    datos = [p.__dict__ for p in lista]
    df = pd.DataFrame(datos)
    df.to_csv("./output/empresas_csv.csv", index=False, encoding="utf-8-sig")
    return df
