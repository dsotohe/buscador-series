# Buscador de Números de Serie

Busca archivos `.txt` en una carpeta específica y extrae números de serie que coincidan con el formato N-XXXXX.

## Instalación

```bash
# Crear un entorno virtual (recomendado)
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

```bash
python src/main.py
```

Sigue las instrucciones en pantalla para ingresar la ruta donde desea buscar los archivos.

## Descripción técnica

- **Motor de búsqueda**: Explora directorios buscando archivos `.txt`
- **Patrón de búsqueda**: `N[a-zA-Z]{3}-\d{5}` (ej: NABC-12345)
- **Codificación**: UTF-8
- **Output**: Tabla formateada con resultados
EOF