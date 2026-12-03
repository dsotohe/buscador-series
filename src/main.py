#!/usr/bin/env python3
"""
Entrada principal del Buscador de Números de Serie.

Usage:
    python src/main.py
"""

import sys
from pathlib import Path

# Añadir src al path para importar los módulos
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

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

    # Ejecutar búsqueda
    print("\n🔍 Buscando archivos y números de serie...")
    resultados = searcher.buscar(ruta)

    if resultados:
        # Calcular duración aproximada desde la búsqueda
        presentador_resultados = [(a, s) for a, s in resultados]
        presenter.mostrar(presentador_resultados, duracion=1)
    else:
        print("\n⚠ No se encontraron archivos de texto o números de serie.")


if __name__ == "__main__":
    main()
