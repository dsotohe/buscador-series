.PHONY: help test clean install

help:
	@echo "Buscador de Números de Serie - Comandos disponibles:"
	@echo ""
	@echo "  make run        - Ejecutar el buscador"
	@echo "  make test       - Ejecutar tests unitarios"
	@echo "  make clean      - Limpiar archivos temporales"
	@echo "  make install    - Instalar dependencias"
	@echo "  make help       - Muestra esta ayuda"

run:
	python src/main.py

test:
	python -m pytest tests/ -v || python -m unittest tests/core/test_searcher.py

install:
	pip install -r requirements.txt

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
	find . -type f -name "*.pyc" -delete 2>/dev/null
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null
	@echo "Limpieza completada"