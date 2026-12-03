"""
Presentador de resultados de búsqueda.
"""

from datetime import datetime
from typing import List, Tuple


class ResultsPresenter:
    """Clase responsable de mostrar los resultados de búsqueda."""

    def __init__(self):
        """Inicializa el presentador."""
        self.fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    def mostrar(self, resultados: List[Tuple[str, str]], duracion: float = 0.0):
        """
        Muestra los resultados de búsqueda en formato de tabla.

        Args:
            resultados: Lista de tuplas (archivo, numero_serie).
            duracion: Tiempo transcurrido en segundos.
        """
        if not resultados:
            print("\n😕 No se encontraron números de serie.")
            return

        columna_archivo = "ARCHIVO"
        columna_serie = "NRO. SERIE"
        separador = "-------"

        print("\n" + "=" * 70)
        print(f"FECHA DE BÚSQUEDA: {self.fecha_actual}")
        print("=" * 70)
        print()
        print(f"{columna_archivo:<40} {columna_serie}")
        print(f"{separador:<40} {len(columna_serie) * '-'}")

        for archivo, serie in resultados:
            print(f"{archivo:<40} {serie}")

        print()
        print(f"📊 Resumen:")
        print(f"   • Números de serie encontrados: {len(resultados)}")
        print(f"   • Duración: {duracion} segundos")
        print("=" * 70)