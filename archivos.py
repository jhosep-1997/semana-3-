# archivos.py
# Módulo encargado de guardar y cargar el inventario desde archivos CSV


def guardar_csv(inventario, ruta, incluir_header=True):
    """
    Guarda el inventario en un archivo CSV con separador coma.

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.
        ruta (str): Ruta del archivo donde se guardará el CSV.
        incluir_header (bool): Si True, escribe la línea de encabezado al inicio.

    Retorna:
        bool: True si se guardó correctamente, False si hubo algún error.
    """
    # Verificamos que el inventario no esté vacío antes de guardar
    if len(inventario) == 0:
        print("  [!] El inventario está vacío. No hay nada que guardar.")
        return False

    try:
        # Abrimos el archivo en modo escritura con codificación UTF-8
        archivo = open(ruta, "w", encoding="utf-8")

        # Escribimos el encabezado si se indicó
        if incluir_header:
            archivo.write("nombre,precio,cantidad\n")

        # Escribimos cada producto como una línea CSV
        for producto in inventario:
            linea = f"{producto['nombre']},{producto['precio']},{producto['cantidad']}\n"
            archivo.write(linea)

        archivo.close()
        print(f"  [OK] Inventario guardado en: {ruta}")
        return True

    except PermissionError:
        # El sistema no permite escribir en esa ruta
        print(f"  [ERROR] Sin permisos para escribir en '{ruta}'. Elige otra ubicación.")
        return False

    except OSError as e:
        # Otros errores de disco o ruta inválida
        print(f"  [ERROR] No se pudo guardar el archivo: {e}")
        return False


def cargar_csv(ruta):
    """
    Lee un archivo CSV y retorna una lista de productos válidos.

    El archivo debe tener encabezado: nombre,precio,cantidad
    Las filas inválidas se omiten y se reportan al final.

    Parámetros:
        ruta (str): Ruta del archivo CSV a leer.

    Retorna:
        list o None: Lista de diccionarios con los productos cargados,
                     o None si ocurrió un error que impide leer el archivo.
    """
    productos_cargados = []
    filas_invalidas = 0

    try:
        archivo = open(ruta, "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()

    except FileNotFoundError:
        print(f"  [ERROR] No se encontró el archivo '{ruta}'.")
        return None

    except UnicodeDecodeError:
        print(f"  [ERROR] El archivo '{ruta}' tiene caracteres que no se pueden leer. Verifica la codificación.")
        return None

    except OSError as e:
        print(f"  [ERROR] No se pudo abrir el archivo: {e}")
        return None

    # Verificamos que haya al menos el encabezado y una fila de datos
    if len(lineas) == 0:
        print("  [ERROR] El archivo está completamente vacío.")
        return None

    # Validamos el encabezado esperado
    encabezado = lineas[0].strip().lower()
    if encabezado != "nombre,precio,cantidad":
        print("  [ERROR] El encabezado del archivo no es válido.")
        print(f"          Se esperaba: nombre,precio,cantidad")
        print(f"          Se encontró: {lineas[0].strip()}")
        return None

    # Procesamos cada fila de datos (saltamos la fila 0 que es el encabezado)
    for numero_fila, linea in enumerate(lineas[1:], start=2):
        linea = linea.strip()

        # Saltamos líneas vacías
        if linea == "":
            continue

        columnas = linea.split(",")

        # Verificamos que tenga exactamente 3 columnas
        if len(columnas) != 3:
            print(f"  [!] Fila {numero_fila} inválida (columnas incorrectas): {linea}")
            filas_invalidas += 1
            continue

        nombre = columnas[0].strip()
        precio_texto = columnas[1].strip()
        cantidad_texto = columnas[2].strip()

        # Validamos que el nombre no esté vacío
        if nombre == "":
            print(f"  [!] Fila {numero_fila} inválida (nombre vacío).")
            filas_invalidas += 1
            continue

        # Intentamos convertir precio y cantidad a sus tipos correctos
        try:
            precio = float(precio_texto)
            cantidad = int(cantidad_texto)
        except ValueError:
            print(f"  [!] Fila {numero_fila} inválida (precio o cantidad no numéricos): {linea}")
            filas_invalidas += 1
            continue

        # Validamos que no sean negativos
        if precio < 0 or cantidad < 0:
            print(f"  [!] Fila {numero_fila} inválida (valores negativos): {linea}")
            filas_invalidas += 1
            continue

        # Si llegamos aquí, la fila es válida
        productos_cargados.append({
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        })

    # Informamos el resumen de la carga
    print(f"  Filas válidas cargadas : {len(productos_cargados)}")
    if filas_invalidas > 0:
        print(f"  Filas inválidas omitidas: {filas_invalidas}")

    return productos_cargados


def fusionar_inventario(inventario_actual, productos_nuevos):
    """
    Fusiona los productos nuevos con el inventario actual.

    Política de fusión:
    - Si el nombre ya existe: se suma la cantidad y se actualiza el precio al nuevo.
    - Si el nombre no existe: se agrega el producto nuevo.

    Parámetros:
        inventario_actual (list): Lista de diccionarios del inventario en memoria.
        productos_nuevos (list): Lista de diccionarios cargados desde el CSV.

    Retorna:
        int: Cantidad de productos nuevos que se agregaron (no fusionados).
    """
    print()
    print("  Política de fusión: si el producto ya existe,")
    print("  se suma la cantidad y se actualiza el precio al nuevo valor.")
    print()

    productos_agregados = 0
    productos_fusionados = 0

    for nuevo in productos_nuevos:
        # Buscamos si ya existe en el inventario actual
        encontrado = None
        for actual in inventario_actual:
            if actual["nombre"].lower() == nuevo["nombre"].lower():
                encontrado = actual
                break

        if encontrado is not None:
            # Actualizamos precio y sumamos cantidad
            encontrado["precio"] = nuevo["precio"]
            encontrado["cantidad"] += nuevo["cantidad"]
            productos_fusionados += 1
        else:
            # Agregamos el producto nuevo
            inventario_actual.append(nuevo)
            productos_agregados += 1

    print(f"  Productos fusionados (actualizados): {productos_fusionados}")
    print(f"  Productos nuevos agregados          : {productos_agregados}")

    return productos_agregados
