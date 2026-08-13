import os


def exportar_excel(df, CONSOLIDADO):

    ruta_salida = os.path.join(
        os.path.dirname(__file__),
        "Datos",
        "Salida",
        CONSOLIDADO
    )

    df_exportar = df.copy()

    columnas_fecha = [
        "FECHA CONTABILIZACION",
        "FECHA VENCIMIENTO",
        "FECHA_REFERENCIA",
        "MES"
    ]

    for columna in columnas_fecha:

        if columna in df_exportar.columns:

            df_exportar[columna] = (
                df_exportar[columna]
                .dt.strftime("%d/%m/%Y")
            )

    df_exportar.to_excel(
        ruta_salida,
        index=False
    )

    print(
        f"Archivo exportado: {ruta_salida}"
    )