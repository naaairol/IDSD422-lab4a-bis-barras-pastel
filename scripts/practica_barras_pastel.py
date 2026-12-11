# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------

    ventas = pd.read_csv("data/ventas_diarias.csv")

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    
    dias_region = ventas["region"].value_counts()
    dias_region_rel = ventas["region"].value_counts(normalize=True)

    dias_suc = ventas["sucursal"].value_counts()
    dias_suc_rel = ventas["sucursal"].value_counts(normalize=True)

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    
    # Creación del gráfico vacío
    fig, ax = plt.subplots(figsize=(6,3.8))
    dias_region.plot(kind = "bar", color = AZUL, edgecolor = ORO,ax = ax)

    # Propiedades del ax
    ax.set_title("Días de venta por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)
    ax.tick_params(axis = "x", rotation = 45)

    # Guardo el grafico
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------

    # Barras por sucursal (horizontales)
    fig, ax = plt.subplots(figsize=(6, 3.8))
    dias_suc.plot(kind = "barh", color = AZUL, edgecolor = ORO,ax = ax)
    ax.set_title("Dias de venta por sucursal")
    ax.set_xlabel("Días registrados")
    ax.set_xlim(0, 60)
    ax.set_ylabel("")

    # Guardo el grafico
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------

    ventas_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    media_region = ventas_region / dias_region

    ventas_suc = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=True)
    media_suc = ventas_suc / dias_suc

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------

    # Creación del gráfico vacío región
    fig, ax = plt.subplots(figsize=(6,3.8))
    ventas_region.plot(kind = "bar", color = AZUL, edgecolor = ORO,ax = ax)

    # Propiedades del ax
    ax.set_title("Ventas por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter("{x:,.0f}")
    ax.tick_params(axis = "x", rotation = 45)

    # Guardo el grafico
    guardar(fig, "barras_volumen_region")   

    # Creación del gráfico vacío sucursal
    fig, ax = plt.subplots(figsize=(6,3.8))
    ventas_suc.plot(kind = "barh", color = AZUL, edgecolor = ORO,ax = ax)

    # Propiedades del ax
    ax.set_title("Ventas por sucursal")
    ax.set_ylabel("")
    ax.set_xlabel("Ventas (USD)")
    ax.xaxis.set_major_formatter("{x:,.0f}")
    ax.tick_params(axis = "x", rotation = 45)

    # Guardo el grafico
    guardar(fig, "barras_volumen_sucursal")   

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------

    # Pastel para regiones
    fig, ax = plt.subplots(figsize=(5, 4))
    dias_region.plot(kind = "pie", autopct="%.1f%%", startangle = 90, colors=[AZUL, ORO], ax = ax)
    ax.set_title("Proporción de días por región")
    ax.set_ylabel("")

    # Guardo el grafico
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------

    # Pastel para sucursales
    fig, ax = plt.subplots(figsize=(5, 4))
    ventas_suc.plot(kind = "pie", autopct = "%.1f%%", startangle = 90, colors=[AZUL, ORO, "green", "brown", "orange"], ax = ax)
    ax.set_title("Proporción de ventas por sucursal")
    ax.set_ylabel("")

    # Guardo el grafico
    guardar(fig, "pastel_volumen_sucursal")
    
    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------

    print("Tabla de referencia por región:")
    print(pd.DataFrame({
        "Dias": dias_region,
        "Volumen": ventas_region,
        "Media diaria": media_region,
    }).round(2))

    print("\nTabla de referencia por sucursal:")
    print(pd.DataFrame({
        "Dias": dias_suc,
        "Volumen": ventas_suc,
        "Media diaria": media_suc,
    }).round(2))

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
