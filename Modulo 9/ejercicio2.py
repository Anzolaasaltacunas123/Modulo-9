
"""Paquete simplificado para análisis de datos en un solo archivo."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
from collections import Counter



def media(datos):
    """Calcula la media aritmética de una lista de datos."""
    return np.mean(datos)

def mediana(datos):
    """Calcula la mediana de una lista de datos."""
    return np.median(datos)

def desviacion_estandar(datos):
    """Calcula la desviación estándar de una lista de datos."""
    return np.std(datos)

def rango(datos):
    """Calcula el rango (máx - mín) de una lista de datos."""
    return np.max(datos) - np.min(datos)




def grafico_barras(categorias, valores, titulo=None):
    """Crea un gráfico de barras."""
    plt.figure(figsize=(10, 6))
    plt.bar(categorias, valores)
    if titulo:
        plt.title(titulo)
    plt.tight_layout()
    plt.show()

def grafico_lineas(x, y, titulo=None):
    """Crea un gráfico de líneas."""
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, marker="o")
    if titulo:
        plt.title(titulo)
    plt.tight_layout()
    plt.show()




def exportar_csv(datos, archivo, index=False):
    """Exporta datos a un archivo CSV."""
    if not isinstance(datos, pd.DataFrame):
        datos = pd.DataFrame(datos)
    directorio = os.path.dirname(archivo)
    if directorio and not os.path.exists(directorio):
        os.makedirs(directorio)
    datos.to_csv(archivo, index=index)
    print(f"Datos exportados a {archivo}")

def exportar_excel(datos, archivo, hoja="Datos", index=False):
    """Exporta datos a un archivo Excel."""
    if not isinstance(datos, pd.DataFrame):
        datos = pd.DataFrame(datos)
    directorio = os.path.dirname(archivo)
    if directorio and not os.path.exists(directorio):
        os.makedirs(directorio)
    datos.to_excel(archivo, sheet_name=hoja, index=index)
    print(f"Datos exportados a {archivo}")




if __name__ == "__main__":

    np.random.seed(42)  
    ventas_mensuales = np.random.randint(1000, 5000, size=12)
    meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
             'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']


    print(f"Media de ventas: {media(ventas_mensuales):.2f}")
    print(f"Mediana de ventas: {mediana(ventas_mensuales):.2f}")
    print(f"Desviación estándar: {desviacion_estandar(ventas_mensuales):.2f}")
    print(f"Rango: {rango(ventas_mensuales):.2f}")


    grafico_barras(meses, ventas_mensuales, "Ventas Mensuales")
    grafico_lineas(meses, ventas_mensuales, "Ventas Mensuales")

    df_ventas = pd.DataFrame({
        'Mes': meses,
        'Ventas': ventas_mensuales
    })

    exportar_csv(df_ventas, "reportes/ventas_mensuales.csv")
    exportar_excel(df_ventas, "reportes/ventas_mensuales.xlsx")
