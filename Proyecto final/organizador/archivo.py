import os
import hashlib
from datetime import datetime


class Archivo:
    """Representa un archivo individual dentro del sistema."""

    CATEGORIAS = {
        "Imagenes": [".jpg", ".png", ".jpeg"],
        "Documentos": [".pdf", ".docx", ".txt"],
        "Hojas_de_calculo": [".xlsx", ".csv"],
        "Comprimidos": [".zip", ".rar"],
    }

    def __init__(self, ruta_completa):
        self.ruta = ruta_completa
        self.nombre = os.path.basename(ruta_completa)
        self.nombre_base, self.extension = os.path.splitext(self.nombre)
        self.extension = self.extension.lower()
        self.tamano = 0
        self.fecha_modificacion = "Desconocida"
        self.categoria = self._clasificar()
        self._obtener_metadatos()

    def _clasificar(self):
        """Determina la categoría del archivo según su extensión."""
        if not self.extension:
            return "Otros"
        for categoria, extensiones in self.CATEGORIAS.items():
            if self.extension in extensiones:
                return categoria
        return "Otros"

    def _obtener_metadatos(self):
        """Extrae tamaño y fecha de modificación manejando posibles bloqueos."""
        try:
            stats = os.stat(self.ruta)
            self.tamano = stats.st_size
            fecha_dt = datetime.fromtimestamp(stats.st_mtime)
            self.fecha_modificacion = fecha_dt.strftime("%Y-%m-%d %H:%M:%S")
        except (PermissionError, FileNotFoundError, OSError):
            self.tamano = 0

    def calcular_hash(self):
        """Calcula el hash MD5 del contenido para detectar duplicados."""
        hash_md5 = hashlib.md5()
        try:
            with open(self.ruta, "rb") as f:
                for bloque in iter(lambda: f.read(4096), b""):
                    hash_md5.update(bloque)
            return hash_md5.hexdigest()
        except (PermissionError, OSError):
            return None

    def tamano_legible(self):
        """Convierte bytes a un formato fácil de leer (KB, MB)."""
        if self.tamano < 1024:
            return f"{self.tamano} B"
        elif self.tamano < 1024**2:
            return f"{self.tamano / 1024:.2f} KB"
        return f"{self.tamano / (1024 ** 2):.2f} MB"
