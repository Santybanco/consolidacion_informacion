import pandas as pd


def filtrar_gerencia(df, gerencias):

    if not gerencias:
        return df

    return df[
        df["gerencia_responsable"].isin(gerencias)
    ]


def filtrar_clasificacion(df, clasificaciones):

    if not clasificaciones:
        return df

    return df[
        df["clasificacion_por_proceso_y"].isin(
            clasificaciones
        )
    ]


def filtrar_cuenta_contable(df, cuentas):

    if not cuentas:
        return df

    cuentas = [int(cuenta) for cuenta in cuentas]

    return df[
        df["CUENTA CONTABLE"].isin(cuentas)
    ]


def filtrar_fecha_contabilizacion(
        df,
        fecha
):

    if not fecha:
        return df

    fecha = pd.to_datetime(
        fecha,
        dayfirst=True
    )

    return df[
        df["FECHA CONTABILIZACION"] >= fecha
    ]

def filtrar_fecha_vencimiento(
        df,
        fecha
):

    if not fecha:
        return df

    fecha = pd.to_datetime(
        fecha,
        dayfirst=True
    )

    return df[
        df["FECHA VENCIMIENTO"] >= fecha
    ]




