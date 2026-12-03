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

    def mostrar_formato_json(self, resultados: List[Tuple[str, str]]):
        """
        Muestra los resultados en formato JSON.

        Args:
            resultados: Lista de tuplas (archivo, numero_serie).
        """
        import json

        print("\n" + "=" * 70)
        print("FORMATO JSON")
        print("=" * 70)
        datos = [{"archivo": f, "numero_serie": s} for f, s in resultados]
        print(json.dumps(datos, indent=2, ensure_ascii=False))
        print("=" * 70)

    @staticmethod
    def buscar_linea_contiene(ruta: str, texto: str) -> List[Tuple[str, int]]:
        """
        Busca líneas que contienen un texto específico.

        Args:
            ruta: Ruta del archivo.
            texto: Texto a buscar.

        Returns:
            Lista de tuplas (linea_numero, contenido_linea).
        """
        resultados = []

        with open(ruta, 'r', encoding='utf-8') as f:
            for numero_linea, linea in enumerate(f, 1):
                if texto.lower() in linea.lower():
                    resultados.append((numero_linea, linea.strip()))

        return resultados