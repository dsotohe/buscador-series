"""
Motor de búsqueda de archivos y números de serie.
"""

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
            self.pattern = self.obtener_patron_por_defecto()

    def buscar_txt(self, directorio: str) -> List[str]:
        """
        Busca archivos .txt en un directorio y sus subcarpetas.

        Args:
            directorio: Ruta del directorio donde buscar.

        Returns:
            Lista con rutas relativas de archivos .txt encontrados.
        """
        try:
            directorio_path = Path(directorio)
            if not directorio_path.exists():
                raise FileNotFoundError(f"La ruta '{directorio}' no existe")

            archivos = [
                f.relative_to(directorio_path).as_posix()
                for f in directorio_path.rglob('*')
                if f.is_file() and f.suffix.lower() == '.txt'
            ]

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

    def buscar(self, ruta: str) -> Tuple[List[Tuple[str, str]], float]:
        """
        Ejecuta la búsqueda completa en una ruta.

        Args:
            ruta: Ruta donde buscar archivos .txt.

        Returns:
            Tupla con (lista de tuplas (archivo, numero_serie), duración en segundos).
        """
        if not ruta or not ruta.strip():
            raise ValueError("La ruta no puede estar vacía")

        ruta = ruta.strip()
        inicio = time.time()
        try:
            archivos = self.buscar_txt(ruta)
            resultados = []

            for archivo_relativo in archivos:
                archivo_path = Path(ruta) / archivo_relativo
                try:
                    with open(archivo_path, 'r', encoding='utf-8') as f:
                        contenido = f.read()
                    series = self.buscar_series(contenido)
                    for serie in series:
                        resultados.append((archivo_relativo, serie))
                except UnicodeDecodeError:
                    print(f"⚠ Archivo '{archivo_relativo}' no es UTF-8, se salta")
                except Exception as e:
                    print(f"⚠ Error leyendo '{archivo_relativo}': {e}")

            fin = time.time()
            duracion = round(fin - inicio, 3)
            print(f"✓ Búsqueda completada en {duracion} segundos")
            return resultados, duracion

        except FileNotFoundError:
            raise
        except Exception as e:
            print(f"✗ Error en la búsqueda: {e}")
            return [], 0.0

    @classmethod
    def obtener_patron_por_defecto(cls) -> str:
        """
        Obtiene el patrón de búsqueda por defecto.

        Returns:
            Patrón regex como string.
        """
        import json
        from pathlib import Path

        config_path = (
            Path(__file__).resolve().parent.parent.parent / "config" / "patterns.json"
        )
        if config_path.exists():
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    config = json.load(f)
                return config["series_pattern"]["pattern"]
            except (json.JSONDecodeError, KeyError, OSError):
                pass

        # Patrón por defecto: N + 3 letras + guion + 5 dígitos (ej: NABC-12345)
        return r"\bN[a-zA-Z]{3}-\d{5}\b"