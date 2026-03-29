# app.py
# Archivo principal del sistema de inventario
# Ejecuta este archivo para iniciar el programa


from servicios import (
    agregar_producto,
    mostrar_inventario,
    buscar_producto,
    actualizar_producto,
    eliminar_producto,
    calcular_estadisticas
)
from archivos import guardar_csv, cargar_csv, fusionar_inventario


# ──────────────────────────────────────────────
# Inventario en memoria: lista de diccionarios
# ──────────────────────────────────────────────
inventario = []


def leer_numero_positivo(mensaje, tipo="float"):
    """
    Pide al usuario un número no negativo y valida la entrada.

    Parámetros:
        mensaje (str): Texto que se muestra al usuario.
        tipo (str): 'float' para precio, 'int' para cantidad.

    Retorna:
        float o int: El número ingresado.
    """
    while True:
        entrada = input(mensaje).strip()
        try:
            if tipo == "float":
                valor = float(entrada)
            else:
                valor = int(entrada)

            if valor < 0:
                print("  [!] El valor no puede ser negativo. Intenta de nuevo.")
            else:
                return valor

        except ValueError:
            print(f"  [!] Entrada inválida. Debes ingresar un número {'decimal' if tipo == 'float' else 'entero'}.")


def mostrar_menu():
    """Imprime el menú principal en pantalla."""
    print()
    print("  ╔══════════════════════════════════╗")
    print("  ║      SISTEMA DE INVENTARIO       ║")
    print("  ╠══════════════════════════════════╣")
    print("  ║  1. Agregar producto             ║")
    print("  ║  2. Mostrar inventario           ║")
    print("  ║  3. Buscar producto              ║")
    print("  ║  4. Actualizar producto          ║")
    print("  ║  5. Eliminar producto            ║")
    print("  ║  6. Estadísticas                 ║")
    print("  ║  7. Guardar CSV                  ║")
    print("  ║  8. Cargar CSV                   ║")
    print("  ║  9. Salir                        ║")
    print("  ╚══════════════════════════════════╝")
    print()


# ──────────────────────────────────────────────
# Funciones para cada opción del menú
# ──────────────────────────────────────────────

def opcion_agregar():
    """Solicita los datos del nuevo producto y lo agrega al inventario."""
    print("\n  -- AGREGAR PRODUCTO --")
    nombre = input("  Nombre del producto: ").strip()

    if nombre == "":
        print("  [!] El nombre no puede estar vacío.")
        return

    precio = leer_numero_positivo("  Precio: $", tipo="float")
    cantidad = leer_numero_positivo("  Cantidad: ", tipo="int")

    agregar_producto(inventario, nombre, precio, cantidad)


def opcion_mostrar():
    """Muestra todos los productos del inventario."""
    print("\n  -- INVENTARIO ACTUAL --")
    mostrar_inventario(inventario)


def opcion_buscar():
    """Busca un producto por nombre y muestra su información."""
    print("\n  -- BUSCAR PRODUCTO --")
    nombre = input("  Nombre a buscar: ").strip()

    if nombre == "":
        print("  [!] Debes ingresar un nombre para buscar.")
        return

    producto = buscar_producto(inventario, nombre)

    if producto is not None:
        print(f"\n  Producto encontrado:")
        print(f"    Nombre   : {producto['nombre']}")
        print(f"    Precio   : ${producto['precio']:.2f}")
        print(f"    Cantidad : {producto['cantidad']}")
    else:
        print(f"  [!] No se encontró ningún producto con el nombre '{nombre}'.")


def opcion_actualizar():
    """Actualiza el precio y/o cantidad de un producto existente."""
    print("\n  -- ACTUALIZAR PRODUCTO --")
    nombre = input("  Nombre del producto a actualizar: ").strip()

    if nombre == "":
        print("  [!] El nombre no puede estar vacío.")
        return

    # Verificamos que el producto exista antes de pedir los nuevos datos
    if buscar_producto(inventario, nombre) is None:
        print(f"  [!] Producto '{nombre}' no encontrado.")
        return

    print("  (Presiona Enter sin escribir nada para dejar el valor sin cambios)")

    # Precio: solo actualizamos si el usuario escribe algo
    nuevo_precio = None
    entrada_precio = input("  Nuevo precio (Enter para omitir): $").strip()
    if entrada_precio != "":
        try:
            nuevo_precio = float(entrada_precio)
            if nuevo_precio < 0:
                print("  [!] El precio no puede ser negativo. No se actualizará el precio.")
                nuevo_precio = None
        except ValueError:
            print("  [!] Precio inválido. No se actualizará el precio.")

    # Cantidad: igual que el precio
    nueva_cantidad = None
    entrada_cantidad = input("  Nueva cantidad (Enter para omitir): ").strip()
    if entrada_cantidad != "":
        try:
            nueva_cantidad = int(entrada_cantidad)
            if nueva_cantidad < 0:
                print("  [!] La cantidad no puede ser negativa. No se actualizará la cantidad.")
                nueva_cantidad = None
        except ValueError:
            print("  [!] Cantidad inválida. No se actualizará la cantidad.")

    actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)


def opcion_eliminar():
    """Elimina un producto del inventario tras confirmación del usuario."""
    print("\n  -- ELIMINAR PRODUCTO --")
    nombre = input("  Nombre del producto a eliminar: ").strip()

    if nombre == "":
        print("  [!] El nombre no puede estar vacío.")
        return

    # Pedimos confirmación antes de eliminar
    confirmacion = input(f"  ¿Seguro que deseas eliminar '{nombre}'? (S/N): ").strip().upper()

    if confirmacion == "S":
        eliminar_producto(inventario, nombre)
    else:
        print("  Eliminación cancelada.")


def opcion_estadisticas():
    """Calcula y muestra las estadísticas del inventario."""
    print("\n  -- ESTADÍSTICAS --")
    calcular_estadisticas(inventario)


def opcion_guardar_csv():
    """Solicita la ruta y guarda el inventario en un archivo CSV."""
    print("\n  -- GUARDAR CSV --")
    ruta = input("  Ruta del archivo (ej: inventario.csv): ").strip()

    if ruta == "":
        print("  [!] Debes ingresar una ruta válida.")
        return

    # Nos aseguramos de que tenga extensión .csv
    if not ruta.endswith(".csv"):
        ruta = ruta + ".csv"

    guardar_csv(inventario, ruta)


def opcion_cargar_csv():
    """Carga un CSV y pregunta al usuario si desea sobrescribir o fusionar."""
    global inventario

    print("\n  -- CARGAR CSV --")
    ruta = input("  Ruta del archivo CSV a cargar: ").strip()

    if ruta == "":
        print("  [!] Debes ingresar una ruta válida.")
        return

    # Intentamos cargar los productos del CSV
    productos_nuevos = cargar_csv(ruta)

    # Si retornó None, hubo un error que ya fue reportado
    if productos_nuevos is None:
        return

    if len(productos_nuevos) == 0:
        print("  [!] El archivo no contiene productos válidos. No se realizaron cambios.")
        return

    # Preguntamos qué hacer con el inventario actual
    print()
    print(f"  Se cargaron {len(productos_nuevos)} producto(s) del archivo.")
    decision = input("  ¿Sobrescribir inventario actual? (S/N): ").strip().upper()

    if decision == "S":
        # Reemplazamos todo el inventario
        inventario = productos_nuevos
        print(f"  [OK] Inventario reemplazado con {len(inventario)} producto(s).")

    elif decision == "N":
        # Fusionamos los productos nuevos con los existentes
        fusionar_inventario(inventario, productos_nuevos)
        print("  [OK] Fusión completada.")

    else:
        print("  [!] Opción no válida. No se realizaron cambios.")
        return

    # Mostramos el inventario actualizado
    print("\n  Inventario actualizado:")
    mostrar_inventario(inventario)


# ──────────────────────────────────────────────
# Bucle principal del programa
# ──────────────────────────────────────────────

def main():
    """Función principal que ejecuta el menú en bucle hasta que el usuario elija Salir."""
    print("\n  Bienvenido al Sistema de Inventario")

    while True:
        mostrar_menu()

        opcion = input("  Elige una opción (1-9): ").strip()

        # Validamos que sea un número del 1 al 9
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 9:
            print("  [!] Opción inválida. Por favor elige un número entre 1 y 9.")
            continue

        opcion = int(opcion)

        try:
            if opcion == 1:
                opcion_agregar()
            elif opcion == 2:
                opcion_mostrar()
            elif opcion == 3:
                opcion_buscar()
            elif opcion == 4:
                opcion_actualizar()
            elif opcion == 5:
                opcion_eliminar()
            elif opcion == 6:
                opcion_estadisticas()
            elif opcion == 7:
                opcion_guardar_csv()
            elif opcion == 8:
                opcion_cargar_csv()
            elif opcion == 9:
                print("\n  Hasta luego. ¡Que tengas un buen día!")
                break

        except Exception as e:
            # Captura cualquier error inesperado para que el programa no se cierre
            print(f"\n  [ERROR INESPERADO] {e}")
            print("  El programa sigue en ejecución. Volviendo al menú...")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
