# Analizador y Organizador Automático de Archivos

Programa desarrollado en Python bajo el paradigma de Programación Orientada a Objetos (POO) que analiza el contenido de un directorio, clasifica los archivos según su extensión, detecta duplicados por contenido y genera un reporte detallado.

## Características
- **Clasificación automática:** Imágenes, Documentos, Hojas de cálculo, Comprimidos y Otros.
- **Modos de operación:** Permite mover o copiar los archivos sin sobrescribir existentes.
- **Detección de duplicados:** Compara el hash MD5 de cada archivo para identificar copias exactas aunque tengan distinto nombre.
- **Reporte detallado:** Genera un archivo `.txt` con métricas del sistema operativo (`platform`), fecha/hora (`datetime`), tamaños, fechas de modificación y archivos sin extensión.

## Requisitos
- Python 3.8 o superior.
- No requiere librerías externas (utiliza `os`, `shutil`, `datetime`, `platform`, `hashlib`).

## Uso
1. Abre una terminal en la carpeta raíz del proyecto.
2. Ejecuta el comando:
   ```bash
   python main.py
   ```
3. Ingresa la ruta de la carpeta de prueba y selecciona si deseas mover o copiar los archivos.
