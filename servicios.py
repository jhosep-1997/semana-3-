# servicios.py
# Módulo con las funciones principales del inventario (CRUD y estadísticas)


def agregar_producto(inventario, nombre, precio, cantidad):
    """
    Agrega un nuevo producto al inventario.
    Si el producto ya existe, avisa al usuario y no lo duplica.

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.
        nombre (str): Nombre del producto.
        precio (float): Precio del producto.
        cantidad (int): Cantidad en stock.

    Retorna:
        bool: True si se agregó, False si ya existía.
    """
    # Verificamos si ya existe un producto con ese nombre
    if buscar_producto(inventario, nombre) is not None:
        print(f"  [!] El producto '{nombre}' ya existe. Usa 'Actualizar' para modificarlo.")
        return False

    # Creamos el diccionario del producto y lo añadimos a la lista
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto)
    print(f"  [OK] Producto '{nombre}' agregado correctamente.")
    return True


def mostrar_inventario(inventario):
    """
    Muestra todos los productos del inventario en formato de tabla.

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.

    Retorna:
        None
    """
    if len(inventario) == 0:
        print("  [!] El inventario está vacío.")
        return

    # Encabezado de la tabla
    print()
    print(f"  {'#':<5} {'Nombre':<25} {'Precio':>10} {'Cantidad':>10}")
    print("  " + "-" * 55)

    # Mostramos cada producto numerado
    for i, producto in enumerate(inventario, start=1):
        print(f"  {i:<5} {producto['nombre']:<25} ${producto['precio']:>9.2f} {producto['cantidad']:>10}")

    print("  " + "-" * 55)
    print(f"  Total de productos: {len(inventario)}")


def buscar_producto(inventario, nombre):
    """
    Busca un producto en el inventario por su nombre (sin distinguir mayúsculas).

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.
        nombre (str): Nombre del producto a buscar.

    Retorna:
        dict o None: El diccionario del producto si se encuentra, None si no.
    """
    nombre_buscado = nombre.strip().lower()

    for producto in inventario:
        if producto["nombre"].lower() == nombre_buscado:
            return producto

    return None


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """
    Actualiza el precio y/o la cantidad de un producto existente.

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.
        nombre (str): Nombre del producto a actualizar.
        nuevo_precio (float, opcional): Nuevo precio. Si es None, no cambia.
        nueva_cantidad (int, opcional): Nueva cantidad. Si es None, no cambia.

    Retorna:
        bool: True si se actualizó, False si no se encontró el producto.
    """
    producto = buscar_producto(inventario, nombre)

    if producto is None:
        print(f"  [!] Producto '{nombre}' no encontrado.")
        return False

    # Solo actualizamos los campos que el usuario indicó
    if nuevo_precio is not None:
        producto["precio"] = nuevo_precio
        print(f"  [OK] Precio actualizado a ${nuevo_precio:.2f}")

    if nueva_cantidad is not None:
        producto["cantidad"] = nueva_cantidad
        print(f"  [OK] Cantidad actualizada a {nueva_cantidad}")

    if nuevo_precio is None and nueva_cantidad is None:
        print("  [!] No se indicó ningún cambio.")
        return False

    return True


def eliminar_producto(inventario, nombre):
    """
    Elimina un producto del inventario por su nombre.

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.
        nombre (str): Nombre del producto a eliminar.

    Retorna:
        bool: True si se eliminó, False si no se encontró.
    """
    producto = buscar_producto(inventario, nombre)

    if producto is None:
        print(f"  [!] Producto '{nombre}' no encontrado.")
        return False

    inventario.remove(producto)
    print(f"  [OK] Producto '{nombre}' eliminado correctamente.")
    return True


def calcular_estadisticas(inventario):
    """
    Calcula estadísticas generales del inventario.

    Parámetros:
        inventario (list): Lista de diccionarios con los productos.

    Retorna:
        dict: Diccionario con las métricas calculadas, o None si el inventario está vacío.
            - unidades_totales (int)
            - valor_total (float)
            - producto_mas_caro (dict con nombre y precio)
            - producto_mayor_stock (dict con nombre y cantidad)
    """
    if len(inventario) == 0:
        print("  [!] El inventario está vacío, no hay estadísticas que mostrar.")
        return None

    # Lambda para calcular el subtotal de cada producto
    subtotal = lambda p: p["precio"] * p["cantidad"]

    # Suma de todas las unidades
    unidades_totales = sum(p["cantidad"] for p in inventario)

    # Valor total del inventario
    valor_total = sum(subtotal(p) for p in inventario)

    # Producto con mayor precio
    producto_mas_caro = max(inventario, key=lambda p: p["precio"])

    # Producto con mayor cantidad en stock
    producto_mayor_stock = max(inventario, key=lambda p: p["cantidad"])

    estadisticas = {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": {
            "nombre": producto_mas_caro["nombre"],
            "precio": producto_mas_caro["precio"]
        },
        "producto_mayor_stock": {
            "nombre": producto_mayor_stock["nombre"],
            "cantidad": producto_mayor_stock["cantidad"]
        }
    }

    # Mostramos las estadísticas con formato legible
    print()
    print("  ====== ESTADÍSTICAS DEL INVENTARIO ======")
    print(f"  Unidades totales en stock : {unidades_totales}")
    print(f"  Valor total del inventario: ${valor_total:.2f}")
    print(f"  Producto más caro         : {producto_mas_caro['nombre']} (${producto_mas_caro['precio']:.2f})")
    print(f"  Mayor stock               : {producto_mayor_stock['nombre']} ({producto_mayor_stock['cantidad']} unidades)")
    print("  =========================================")

    return estadisticas
