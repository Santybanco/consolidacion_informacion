import tkinter as tk
from tkinter import ttk
from Lector_csv import cargar_datos
from filtrador import filtrar_gerencia
from exportador import exportar_excel
from filtrador import filtrar_clasificacion
from filtrador import filtrar_cuenta_contable
from tkinter import messagebox
from tkcalendar import DateEntry
from datetime import datetime
from filtrador import filtrar_fecha_contabilizacion
from filtrador import filtrar_fecha_vencimiento
from datetime import timedelta


def procesar(
    tipo_archivo,
    gerencia,
    clasificacion,
    cuenta_contable,
    fecha_contabilizacion,
    fecha_vencimiento
):

    df_cxc, df_cxp, df_temporales = cargar_datos()

    if tipo_archivo == "CXC":
        df_trabajo = df_cxc

    elif tipo_archivo == "CXP":
        df_trabajo = df_cxp

    elif tipo_archivo == "TEMPORALES":
        df_trabajo = df_temporales

    else:
        return

    if gerencia:

        df_trabajo = filtrar_gerencia(
            df_trabajo,
            [gerencia]
        )

    if clasificacion:

        df_trabajo = filtrar_clasificacion(
            df_trabajo,
            [clasificacion]
        )

    if cuenta_contable:

        df_trabajo = filtrar_cuenta_contable(
            df_trabajo,
            [int(cuenta_contable)]
        )

    if fecha_contabilizacion:

        df_trabajo = filtrar_fecha_contabilizacion(
            df_trabajo,
            fecha_contabilizacion
        )

    if (
        fecha_vencimiento
        and tipo_archivo != "TEMPORALES"
    ):

        df_trabajo = filtrar_fecha_vencimiento(
            df_trabajo,
            fecha_vencimiento
        )

    exportar_excel(
        df_trabajo,
        "Resultado.xlsx"
    )

    messagebox.showinfo(
        "Proceso finalizado",
        f"Se exportaron {len(df_trabajo)} registros."
    )

    

    print(df_trabajo.shape)

def iniciar_interfaz():

    ventana = tk.Tk()

    ventana.title(
        "Consolidación de Información"
    )

    ventana.geometry(
        "600x400"
    )

    fecha_maxima = datetime.today()

    fecha_minima = fecha_maxima - timedelta(days=365)

    # Tipo archivo

    tk.Label(
        ventana,
        text="Tipo de archivo"
    ).pack()

    combo_archivo = ttk.Combobox(
        ventana,
        values=[
            "CXC",
            "CXP",
            "TEMPORALES"
        ]
    )

    combo_archivo.pack()

    combo_archivo.current(0)

    # Gerencia

    tk.Label(
        ventana,
        text="Gerencia"
    ).pack()

    entry_gerencia = tk.Entry(
        ventana,
        width=50
    )

    entry_gerencia.pack()

    # Clasificación

    tk.Label(
        ventana,
        text="Clasificación"
    ).pack()

    entry_clasificacion = tk.Entry(
        ventana,
        width=50
    )

    entry_clasificacion.pack()

    # Cuenta contable

    tk.Label(
        ventana,
        text="Cuenta contable"
    ).pack()

    entry_cuenta = tk.Entry(
        ventana,
        width=30
    )

    entry_cuenta.pack()

    tk.Label(
        ventana,
        text="Fecha contabilización"
    ).pack()

    fecha_contabilizacion = DateEntry(
        ventana,
        date_pattern="dd/mm/yyyy",
        mindate=fecha_minima,
        maxdate=fecha_maxima
    )
    fecha_contabilizacion.pack()


    tk.Label(
        ventana,
        text="Fecha vencimiento"
    ).pack()

    fecha_vencimiento = DateEntry(
        ventana,
        date_pattern="dd/mm/yyyy",
        mindate=fecha_minima,
        maxdate=fecha_maxima
    )
    fecha_vencimiento.pack()


    boton_procesar = tk.Button(
        ventana,
        text="Procesar",
        command=lambda: procesar(
        combo_archivo.get(),
        entry_gerencia.get(),
        entry_clasificacion.get(),
        entry_cuenta.get(),
        fecha_contabilizacion.get(),
        fecha_vencimiento.get()
    )
    )

    boton_procesar.pack(pady=20)

    ventana.mainloop()

