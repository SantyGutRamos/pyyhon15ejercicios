inventario = {}
def agregar_o_actualizar_producto(nombre_producto, cantidad):
    nombre_producto = nombre_producto.capitalize()
    
    if nombre_producto in inventario:
        inventario[nombre_producto] += cantidad
        print(f" Cantidad de '{nombre_producto}' . Nuevo stock: {inventario[nombre_producto]}")
    else:
        inventario[nombre_producto] = cantidad
        print(f" Producto '{nombre_producto}' agregado al inventario con stock: {cantidad}")
def mostrar_inventario():
    if not inventario:
        print("El inventario está vacío.")
        return
    print("\n--- Inventario Actual ---")
    for producto, cantidad in inventario.items():
        print(f"  - {producto}: {cantidad} unidades")
def buscar_producto(nombre_producto):
    """Busca un producto por nombre y muestra su cantidad."""
    nombre_producto = nombre_producto.capitalize()
    cantidad = inventario.get(nombre_producto, "No encontrado")
    print(f"\n--- Búsqueda ---")
    if cantidad != "No encontrado":
        print(f"El stock de '{nombre_producto}' es: {cantidad} unidades.")
    else:
        print(f"El producto '{nombre_producto}' no se encuentra en el inventario.")
agregar_o_actualizar_producto("teclado", 10)
agregar_o_actualizar_producto("monitor", 5)
agregar_o_actualizar_producto("teclado", 3) 
mostrar_inventario()
producto_buscado = input("\nIngrese el nombre del producto que desea buscar: ")
buscar_producto(producto_buscado)