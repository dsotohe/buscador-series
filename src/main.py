#!/usr/bin/env python3
"""
Entrada principal del Buscador de Números de Serie.

Usage:
    python src/main.py
"""

from core.searcher import SeriesSearcher
from ui.presenter import ResultsPresenter


def main():
    """Función principal de ejecución."""
    print("=" * 60)
    print("      BUSCADOR DE NÚMEROS DE SERIE")
    print("=" * 60)
    print()

    searcher = SeriesSearcher()
    presenter = ResultsPresenter()

    # Obtener ruta del usuario
    ruta = input("Ingrese la ruta donde buscar archivos .txt: ").strip()

    # Validar ruta no vacía
    if not ruta:
        print("\n⚠ La ruta no puede estar vacía.")
        return

    # Ejecutar búsqueda
    print("\n🔍 Buscando archivos y números de serie...")
    try:
        resultados, duracion = searcher.buscar(ruta)
    except FileNotFoundError as e:
        print(f"\n✗ {e}")
        return

    if resultados:
        presenter.mostrar(resultados, duracion=duracion)
    else:
        print("\n⚠ No se encontraron archivos de texto o números de serie.")


if __name__ == "__main__":
    main()
