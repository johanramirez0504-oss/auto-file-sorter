import os
import shutil
import platform
from datetime import datetime
from .archivo import Archivo


class OrganizadorArchivos:
    """Gestiona el análisis, organización y reporte de una carpeta."""

    def __init__(self, ruta_directorio):
        self.ruta_directorio = ruta_directorio
        self.archivos_detectados = []
        self.duplicados = []
        self.errores = []

    def analizar(self):
        """Recorre el directorio usando os y recolecta objetos Archivo."""
        if not os.path.exists(self.ruta_directorio):
            raise FileNotFoundError(
                f"La carpeta '{self.ruta_directorio}' no existe."
            )
        if not os.path.isdir(self.ruta_directorio):
            raise NotADirectoryError(
                f"La ruta '{self.ruta_directorio}' no es un directorio válido."
            )

        hashes_vistos = {}

        for elemento in os.listdir(self.ruta_directorio):
            ruta_completa = os.path.join(self.ruta_directorio, elemento)

            # Ignorar subcarpetas y reportes previos
            if os.path.isfile(ruta_completa) and not elemento.startswith(
                "reporte_organizacion_"
            ):
                archivo_obj = Archivo(ruta_completa)
                self.archivos_detectados.append(archivo_obj)

                # Extra: Detección de duplicados por contenido (Hash MD5)
                file_hash = archivo_obj.calcular_hash()
                if file_hash:
                    if file_hash in hashes_vistos:
                        self.duplicados.append(
                            (archivo_obj.nombre, hashes_vistos[file_hash])
                        )
                    else:
                        hashes_vistos[file_hash] = archivo_obj.nombre

    def organizar(self, modo="mover"):
        """Crea carpetas por categoría y mueve o copia los archivos."""
        for archivo in self.archivos_detectados:
            carpeta_destino = os.path.join(
                self.ruta_directorio, archivo.categoria
            )

            try:
                os.makedirs(carpeta_destino, exist_ok=True)
                ruta_final = os.path.join(carpeta_destino, archivo.nombre)

                # Evitar sobrescribir si ya existe un archivo con el mismo nombre en destino
                contador = 1
                while os.path.exists(ruta_final):
                    nuevo_nombre = (
                        f"{archivo.nombre_base}_{contador}{archivo.extension}"
                    )
                    ruta_final = os.path.join(carpeta_destino, nuevo_nombre)
                    contador += 1

                if modo == "mover":
                    shutil.move(archivo.ruta, ruta_final)
                elif modo == "copiar":
                    shutil.copy2(archivo.ruta, ruta_final)

            except PermissionError:
                self.errores.append(
                    f"Permiso denegado o archivo en uso: {archivo.nombre}"
                )
            except Exception as e:
                self.errores.append(f"Error con {archivo.nombre}: {str(e)}")

    def generar_reporte(self):
        """Genera un archivo .txt detallado con estadísticas y datos del sistema."""
        ahora = datetime.now()
        marca_tiempo = ahora.strftime("%Y%m%d_%H%M%S")
        nombre_reporte = f"reporte_organizacion_{marca_tiempo}.txt"
        ruta_reporte = os.path.join(self.ruta_directorio, nombre_reporte)

        conteo_categorias = {
            "Imagenes": 0,
            "Documentos": 0,
            "Hojas_de_calculo": 0,
            "Comprimidos": 0,
            "Otros": 0,
        }
        sin_extension = []

        for arch in self.archivos_detectados:
            conteo_categorias[arch.categoria] += 1
            if not arch.extension:
                sin_extension.append(arch.nombre)

        try:
            with open(ruta_reporte, "w", encoding="utf-8") as f:
                f.write("=" * 60 + "\n")
                f.write("REPORTE DE ANÁLISIS Y ORGANIZACIÓN DE ARCHIVOS\n")
                f.write("=" * 60 + "\n\n")

                # Uso de datetime y platform
                f.write(
                    f"Fecha y hora del reporte : {ahora.strftime('%Y-%m-%d %H:%M:%S')}\n"
                )
                f.write(f"Directorio analizado     : {self.ruta_directorio}\n")
                f.write(
                    f"Sistema Operativo        : {platform.system()} {platform.release()} ({platform.machine()})\n"
                )
                f.write(
                    f"Versión de Python        : {platform.python_version()}\n\n"
                )

                f.write("-" * 60 + "\n")
                f.write("1. CANTIDAD DE ARCHIVOS POR CATEGORÍA\n")
                f.write("-" * 60 + "\n")
                for cat, cantidad in conteo_categorias.items():
                    f.write(f"  - {cat:<20}: {cantidad} archivo(s)\n")
                f.write(
                    f"  TOTAL PROCESADOS      : {len(self.archivos_detectados)} archivo(s)\n\n"
                )

                f.write("-" * 60 + "\n")
                f.write("2. DETALLE DE ARCHIVOS (TAMAÑO Y MODIFICACIÓN)\n")
                f.write("-" * 60 + "\n")
                for arch in self.archivos_detectados:
                    f.write(
                        f"  * {arch.nombre} | Categoría: {arch.categoria} | Tamaño: {arch.tamano_legible()} | Modificado: {arch.fecha_modificacion}\n"
                    )
                f.write("\n")

                f.write("-" * 60 + "\n")
                f.write("3. ARCHIVOS SIN EXTENSIÓN\n")
                f.write("-" * 60 + "\n")
                if sin_extension:
                    for nombre in sin_extension:
                        f.write(f"  - {nombre}\n")
                else:
                    f.write("  Ningún archivo sin extensión detectado.\n")
                f.write("\n")

                f.write("-" * 60 + "\n")
                f.write(
                    "4. EXTRA: ARCHIVOS DUPLICADOS DETECTADOS (POR CONTENIDO)\n"
                )
                f.write("-" * 60 + "\n")
                if self.duplicados:
                    for dup, original in self.duplicados:
                        f.write(f"  - '{dup}' es idéntico a '{original}'\n")
                else:
                    f.write("  No se encontraron archivos duplicados.\n")
                f.write("\n")

                if self.errores:
                    f.write("-" * 60 + "\n")
                    f.write("5. ERRORES / ARCHIVOS BLOQUEADOS\n")
                    f.write("-" * 60 + "\n")
                    for err in self.errores:
                        f.write(f"  ! {err}\n")

            return ruta_reporte
        except PermissionError:
            raise PermissionError(
                "No tienes permisos de escritura para guardar el reporte en esta carpeta."
            )
