"""
Tests unitarios para el modulo SeriesSearcher.
"""

import unittest
from pathlib import Path
from io import StringIO
import sys
import tempfile

# Añadir src al path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from core.searcher import SeriesSearcher


class TestSeriesSearcher(unittest.TestCase):
    """Tests para la clase SeriesSearcher."""

    def setUp(self):
        """Crea archivos temporales de prueba."""
        self.test_dir = Path(tempfile.mkdtemp())
        self.buscador = SeriesSearcher()

    def tearDown(self):
        """Elimina los archivos temporales."""
        import shutil
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)

    def test_buscar_txt_archivo_valido(self):
        """Prueba buscar archivos txt en un directorio válido."""
        # Crear archivos de prueba
        (self.test_dir / "archivo1.txt").write_text("Contenido prueba")
        (self.test_dir / "archivo2.txt").write_text("Otro contenido")
        (self.test_dir / "documento.py").write_text("Code")

        archivos = self.buscador.buscar_txt(str(self.test_dir))

        self.assertEqual(len(archivos), 2)
        self.assertIn("archivo1.txt", archivos)
        self.assertIn("archivo2.txt", archivos)

    def test_buscar_txt_directorio_invalido(self):
        """Prueba buscar en un directorio que no existe."""
        with self.assertRaises(FileNotFoundError):
            self.buscador.buscar_txt("/ruta/que/no/existe")

    def test_buscar_series_buen_formato(self):
        """Prueba extraer números de serie con formato correcto."""
        contenido = "Número de serie NABC-12345 encontrado"
        resultado = self.buscador.buscar_series(contenido)

        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0], "NABC-12345")

    def test_buscar_series_varios(self):
        """Prueba extraer múltiples números de serie."""
        contenido = "NABC-12345 NXYZ-98765 NMNO-54321"
        resultado = self.buscador.buscar_series(contenido)

        self.assertEqual(len(resultado), 3)

    def test_buscar_series_cero'](self):
        """Prueba cuando no hay números de serie."""
        contenido = "Sin números de serie aquí"
        resultado = self.buscador.buscar_series(contenido)

        self.assertEqual(len(resultado), 0)

    def test_buscar_completo(self):
        """Prueba la búsqueda completa en un directorio."""
        # Crear archivos con números de serie
        (self.test_dir / "orden.txt").write_text(
            "NABC-10001, NXYZ-20002"
        )
        (self.test_dir / "factura.txt").write_text("NABC-10003 aquí")

        resultados = self.buscador.buscar(str(self.test_dir))

        self.assertEqual(len(resultados), 3)
        archivos_series = [f"({r[0]})" for r in resultados]
        self.assertIn("(orden.txt)", archivos_series)
        self.assertIn("(factura.txt)", archivos_series)

    def test_obtener_patron_por_defecto(self):
        """Prueba obtener el patrón por defecto."""
        patron = SeriesSearcher.obtener_patron_por_defecto()
        self.assertIsNotNone(patron)

    def test_patron_incorrecto(self):
        """Prueba que el patrón por defecto es correcto."""
        patron = SeriesSearcher.obtener_patron_por_defecto()
        contenido = "NTRA-12345 correcto"

        resultado = self.buscador.buscar_series(contenido)
        self.assertEqual(len(resultado), 1)

        contenido_invalido = "ABC-123"  # Sin la letra inicial N
        resultado_invalido = self.buscador.buscar_series(contenido_invalido)
        self.assertEqual(len(resultado_invalido), 0)


if __name__ == '__main__':
    unittest.main()
EOF