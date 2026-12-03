"""
Tests unitarios para el modulo SeriesSearcher.
"""

import unittest
from pathlib import Path
import sys
import tempfile

# Añadir src al path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / "src"))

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

    def test_buscar_series_cero(self):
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

        resultados, _ = self.buscador.buscar(str(self.test_dir))

        self.assertEqual(len(resultados), 3)
        archivos_series = [f"({r[0]})" for r in resultados]
        self.assertIn("(orden.txt)", archivos_series)
        self.assertIn("(factura.txt)", archivos_series)

    def test_buscar_txt_subcarpetas(self):
        """Prueba buscar archivos txt en subcarpetas dentro del directorio."""
        # Crear estructura con subcarpetas
        subcarpeta1 = self.test_dir / "facturas"
        subcarpeta2 = self.test_dir / "ordenes" / "2024"
        subcarpeta1.mkdir()
        subcarpeta2.mkdir(parents=True)

        (self.test_dir / "documento.txt").write_text("NABC-10001 sin subcarpeta")
        (subcarpeta1 / "factura001.txt").write_text("NXYZ-10002 con subcarpeta")
        (subcarpeta2 / "orden_2024.txt").write_text("NABC-10003 profunda")

        archivos = self.buscador.buscar_txt(str(self.test_dir))

        # Deben encontrarse 3 archivos en total
        self.assertEqual(len(archivos), 3)
        archivos_lower = [f.lower() for f in archivos]
        self.assertIn("documento.txt", archivos_lower)
        self.assertIn("facturas/factura001.txt", archivos_lower)
        self.assertIn("ordenes/2024/orden_2024.txt", archivos_lower)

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


    def test_buscar_completo_subcarpetas(self):
        """Prueba que buscar() lee archivos dentro de subcarpetas."""
        sub = self.test_dir / "facturas"
        sub.mkdir()
        (sub / "interno.txt").write_text("NABC-11111")

        resultados, _ = self.buscador.buscar(str(self.test_dir))

        self.assertEqual(resultados, [("facturas/interno.txt", "NABC-11111")])

    def test_patron_limites_de_palabra(self):
        """Prueba que el patrón no coincide dentro de textos más largos."""
        contenido = "XNABC-12345 NABC-123456"
        self.assertEqual(self.buscador.buscar_series(contenido), [])

    def test_usar_patron_desde_json(self):
        """Prueba que el patrón se lee de config/patterns.json."""
        import json
        from pathlib import Path

        project_root = Path(__file__).resolve().parent.parent.parent
        config_path = project_root / "config" / "patterns.json"

        self.assertTrue(config_path.exists())

        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
        patron_esperado = config["series_pattern"]["pattern"]

        buscador = SeriesSearcher()
        self.assertEqual(buscador.pattern, patron_esperado)

        # Debe coincidir con el patrón del JSON
        resultado = buscador.buscar_series("NABC-12345 válido")
        self.assertEqual(resultado, ["NABC-12345"])


if __name__ == '__main__':
    unittest.main()