import sqlite3


conexion = sqlite3.connect("fruteria.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        cantidad INTEGER NOT NULL
    )
""")
conexion.commit()


def agregar_producto():
    print("\n--- AGREGAR PRODUCTO ---")

    nombre = input("Nombre: ").strip()
    if not nombre:
        print("El nombre no puede estar vacio.")
        return

    try:
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return
        if cantidad < 0:
            print("La cantidad no puede ser negativa.")
            return

        cursor.execute(
            "INSERT INTO productos (nombre, precio, cantidad) VALUES (?, ?, ?)",
            (nombre, precio, cantidad)
        )
        conexion.commit()
        print("Producto agregado correctamente.")

    except ValueError:
        print("Ingresa numeros validos para precio y cantidad.")


def mostrar_productos():
    print("\n--- INVENTARIO ---")
    cursor.execute("SELECT * FROM productos ORDER BY id ASC")
    productos = cursor.fetchall()

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print("-------------------------")
        print("ID:", producto[0])
        print("Nombre:", producto[1])
        print("Precio: $", format(producto[2], ".2f"))
        print("Cantidad:", producto[3])


def buscar_producto():
    print("\n--- BUSCAR PRODUCTO ---")

    nombre = input("Nombre a buscar: ").strip()
    cursor.execute(
        "SELECT * FROM productos WHERE nombre LIKE ? ORDER BY nombre ASC",
        ("%" + nombre + "%",)
    )
    productos = cursor.fetchall()

    if not productos:
        print("Producto no encontrado.")
        return

    for producto in productos:
        print("-------------------------")
        print("ID:", producto[0])
        print("Nombre:", producto[1])
        print("Precio: $", format(producto[2], ".2f"))
        print("Cantidad:", producto[3])


def eliminar_producto():
    print("\n--- ELIMINAR PRODUCTO ---")

    try:
        producto_id = int(input("ID del producto: "))
        cursor.execute("DELETE FROM productos WHERE id = ?", (producto_id,))
        conexion.commit()

        if cursor.rowcount > 0:
            print("Producto eliminado correctamente.")
        else:
            print("Producto no encontrado.")

    except ValueError:
        print("Ingresa un ID valido.")


def actualizar_precio():
    print("\n--- ACTUALIZAR PRECIO ---")

    try:
        producto_id = int(input("ID del producto: "))
        nuevo_precio = float(input("Nuevo precio: "))

        if nuevo_precio < 0:
            print("El precio no puede ser negativo.")
            return

        cursor.execute(
            "UPDATE productos SET precio = ? WHERE id = ?",
            (nuevo_precio, producto_id)
        )
        conexion.commit()

        if cursor.rowcount > 0:
            print("Precio actualizado correctamente.")
        else:
            print("Producto no encontrado.")

    except ValueError:
        print("Ingresa valores numericos validos.")


def actualizar_cantidad():
    print("\n--- ACTUALIZAR CANTIDAD ---")

    try:
        producto_id = int(input("ID del producto: "))
        nueva_cantidad = int(input("Nueva cantidad: "))

        if nueva_cantidad < 0:
            print("La cantidad no puede ser negativa.")
            return

        cursor.execute(
            "UPDATE productos SET cantidad = ? WHERE id = ?",
            (nueva_cantidad, producto_id)
        )
        conexion.commit()

        if cursor.rowcount > 0:
            print("Cantidad actualizada correctamente.")
        else:
            print("Producto no encontrado.")

    except ValueError:
        print("Ingresa numeros enteros validos.")


def productos_por_agotarse():
    print("\n--- PRODUCTOS CON POCA EXISTENCIA ---")

    try:
        limite = int(input("Cantidad limite: "))

        if limite < 0:
            print("El limite no puede ser negativo.")
            return

        cursor.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad ASC
        """, (limite,))

        productos = cursor.fetchall()

        if not productos:
            print("No hay productos con poca existencia.")
            return

        for producto in productos:
            print("-------------------------")
            print("ID:", producto[0])
            print("Nombre:", producto[1])
            print("Precio: $", format(producto[2], ".2f"))
            print("Cantidad:", producto[3])

    except ValueError:
        print("Debes ingresar un numero entero.")


def mostrar_menu():
    print("\n==========================")
    print("       MI FRUTERIA")
    print("==========================")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Actualizar precio")
    print("6. Actualizar cantidad")
    print("7. Productos con poca existencia")
    print("8. Salir")
    print("==========================")


while True:
    mostrar_menu()
    opcion = input("Selecciona una opcion: ").strip()

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        mostrar_productos()
    elif opcion == "3":
        buscar_producto()
    elif opcion == "4":
        eliminar_producto()
    elif opcion == "5":
        actualizar_precio()
    elif opcion == "6":
        actualizar_cantidad()
    elif opcion == "7":
        productos_por_agotarse()
    elif opcion == "8":
        print("Gracias por utilizar MI FRUTERIA.")
        break
    else:
        print("Opcion incorrecta. Intenta nuevamente.")


conexion.close()
print("Conexion cerrada.")