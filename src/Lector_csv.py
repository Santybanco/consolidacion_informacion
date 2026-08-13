import os
import pandas as pd

RUTA_ENTRADA = os.path.join(
    os.path.dirname(__file__),
    "datos",
    "Entrada"
)

def convertir_valor(valor):

    if pd.isna(valor):
        return None

    valor = str(valor).strip()

    valor = valor.replace(".", "")
    valor = valor.replace(",", ".")

    try:
        return float(valor)
    except:
        return None


def cargar_datos():

    path_cxc = os.path.join(
        RUTA_ENTRADA,
        "Detalle_CXC.csv"
    )

    path_cxp = os.path.join(
        RUTA_ENTRADA,
        "Detalle_CXP.csv"
    )

    path_temporales = os.path.join(
        RUTA_ENTRADA,
        "Detalle_Temporales.csv"
    )

    df_cxc = pd.read_excel(
    path_cxc,
    engine="openpyxl"
)

    df_cxp = pd.read_csv(
        path_cxp,
        sep=";",
        encoding="utf-8-sig",
        low_memory=False
    )

    df_temporales = pd.read_excel(
        path_temporales,
        engine="openpyxl"
    )

    df_cxc.columns = df_cxc.columns.str.strip()
    df_cxp.columns = df_cxp.columns.str.strip()
    df_temporales.columns = df_temporales.columns.str.strip()

    # Conversión de fechas CXC
    df_cxc["FECHA CONTABILIZACION"] = pd.to_datetime(
        df_cxc["FECHA CONTABILIZACION"],
        dayfirst=True,
        errors="coerce"
    )

    df_cxc["FECHA VENCIMIENTO"] = pd.to_datetime(
        df_cxc["FECHA VENCIMIENTO"],
        dayfirst=True,
        errors="coerce"
    )

    # Conversión de fechas CXP
    df_cxp["FECHA CONTABILIZACION"] = pd.to_datetime(
        df_cxp["FECHA CONTABILIZACION"],
        dayfirst=True,
        errors="coerce"
    )

    df_cxp["FECHA VENCIMIENTO"] = pd.to_datetime(
        df_cxp["FECHA VENCIMIENTO"],
        dayfirst=True,
        errors="coerce"
    )

    # Conversión de fechas Temporales
    df_temporales["FECHA PARTIDA"] = pd.to_datetime(
        df_temporales["FECHA PARTIDA"],
        dayfirst=True,
        errors="coerce"
    )

    # Homologación de fecha

    df_cxc["FECHA_REFERENCIA"] = (
        df_cxc["FECHA CONTABILIZACION"]
    )

    df_cxp["FECHA_REFERENCIA"] = (
        df_cxp["FECHA CONTABILIZACION"]
    )

    df_temporales["FECHA_REFERENCIA"] = (
        df_temporales["FECHA PARTIDA"]
    )

    df_cxp["VALOR PARTIDA"] = df_cxp["VALOR PARTIDA"].apply(
        convertir_valor
    )

    df_cxp["VALOR PARTIDA PESOS"] = df_cxp[
        "VALOR PARTIDA PESOS"
    ].apply(
        convertir_valor
    )

    df_cxp["TRM"] = df_cxp["TRM"].apply(
        convertir_valor
    )

    return (
        df_cxc,
        df_cxp,
        df_temporales
    )