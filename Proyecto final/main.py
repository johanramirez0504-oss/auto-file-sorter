from organizador.gestor import OrganizadorArchivos


def main():
    print("=== ANALIZADOR Y ORGANIZADOR AUTOMÁTICO DE ARCHIVOS ===\n")
    ruta = input("Ingresa la ruta de la carpeta a organizar: ").strip()
    # Limpiar comillas si el usuario arrastró la carpeta a la terminal
    ruta = ruta.strip('"').strip("'")

    print("\n¿Qué acción deseas realizar con los archivos?")
    print("1. Mover archivos a sus carpetas")
    print("2. Copiar archivos a sus carpetas")
    opcion = input("Elige una opción (1 o 2): ").strip()

    modo = "copiar" if opcion == "2" else "mover"
    organizador = OrganizadorArchivos(ruta)

    try:
        print("\nAnalizando directorio...")
        organizador.analizar()

        if not organizador.archivos_detectados:
            print("La carpeta está vacía o no contiene archivos sueltos.")
            return

        print(
            f"Se encontraron {len(organizador.archivos_detectados)} archivos. Organizando ({modo})..."
        )
        organizador.organizar(modo=modo)
        ruta_reporte = organizador.generar_reporte()

    except FileNotFoundError as e:
        print(f"\n[ERROR DE RUTA]: {e}")
    except NotADirectoryError as e:
        print(f"\n[ERROR DE TIPO]: {e}")
    except PermissionError as e:
        print(f"\n[ERROR DE PERMISOS]: {e}")
    except Exception as e:
        print(f"\n[ERROR INESPERADO]: Ocurrió un fallo general -> {e}")
    else:
        print("\n[ÉXITO]: Proceso completado sin fallos críticos.")
        print(f"Reporte generado en: {ruta_reporte}")
        if organizador.duplicados:
            print(
                f"Aviso: Se detectaron {len(organizador.duplicados)} archivo(s) duplicado(s). Revisa el reporte."
            )
    finally:
        print("\nEjecución finalizada. Cerrando programa...")


if __name__ == "__main__":
    main()
