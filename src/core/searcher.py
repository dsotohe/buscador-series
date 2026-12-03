"""
Motor de búsqueda de archivos y números de serie.
"""

import os
import time
from pathlib import Path
from typing import List, Tuple, Optional
import re


class SeriesSearcher:
    """Clase responsable de buscar archivos y extraer números de serie."""

    def __init__(self, pattern: Optional[str] = None):
        """
        Inicializa el buscador.

        Args:
            pattern: Patrón de regex para buscar números de serie.
                     Si es None, usa el patrón por defecto.
        """
        if pattern:
            self.pattern = pattern
        else:
            # Patrón por defecto: N-XXXXX con límites de palabra (ej: NABC-12345)
            self.pattern = r"\bN[a-zA-Z]{3}-\d{5}\b"

    def buscar_txt(self, directorio: str) -> List[str]:
        """
        Busca archivos .txt en un directorio.

        Args:
            directorio: Ruta del directorio donde buscar.

        Returns:
            Lista con nombres de archivos .txt encontrados.
        """
        try:
            directorio_path = Path(directorio)
            if not directorio_path.exists():
                raise FileNotFoundError(f"La ruta '{directorio}' no existe")

            archivos = [f.name for f in directorio_path.rglob('*')
                       if f.is_file() and f.suffix.lower() == '.txt']

            return archivos
        except PermissionError as e:
            raise PermissionError(f"Error de permisos: {e}")

    def buscar_series(self, contenido: str) -> List[str]:
        """
        Extrae números de serie de un string.

        Args:
            contenido: Texto donde buscar números de serie.

        Returns:
            Lista con números de serie encontrados.
        """
        try:
            return re.findall(self.pattern, contenido)
        except re.error as e:
            raise ValueError(f"Error en el patrón de regex: {e}")

    def buscar(self, ruta: str) -> List[Tuple[str, str]]:
        """
        Ejecuta la búsqueda completa en una ruta.

        Args:
            ruta: Ruta donde buscar archivos .txt.

        Returns:
            Lista de tuplas (archivo, numero_serie).
        """
        if not ruta or not ruta.strip():
            raise ValueError("La ruta no puede estar vacía")

        ruta = ruta.strip()
        inicio = time.time()
        try:
            archivos = self.buscar_txt(ruta)
            resultados = []

            for archivo in archivos:
                archivo_path = Path(ruta) / archivo
                try:
                    with open(archivo_path, 'r', encoding='utf-8') as f:
                        contenido = f.read()
                    series = self.buscar_series(contenido)
                    for serie in series:
                        resultados.append((archivo, serie))
                except UnicodeDecodeError:
                    print(f"⚠ Archivo '{archivo}' no es UTF-8, se salta")
                except Exception as e:
                    print(f"⚠ Error leyendo '{archivo}': {e}")

            fin = time.time()
            duracion = self._calcular_duracion(inicio, fin)
            print(f"✓ Búsqueda completada en {duracion} segundos")
            return resultados, duracion

        except Exception as e:
            print(f"✗ Error en la búsqueda: {e}")
            return [], 0.0

    @staticmethod
    def _calcular_duracion(inicio: float, fin: float) -> int:
        """
        Calcula la duración en segundos (redondeada hacia arriba).

        Args:
            inicio: Tiempo de inicio.
            fin: Tiempo de finalización.

        Returns:
            Duración en segundos.
        """
        duracion = fin - inicio
        return int(__import__('math').ceil(duracion))

    @classmethod
    def obtener_patron_por_defecto(cls) -> str:
        """
        Obtiene el patrón de búsqueda por defecto.

        Returns:
            Patrón regex como string.
        """
        return cls(pattern=None).pattern