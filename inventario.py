from producto import Producto

class Inventario:
    def __init__(self):
        # Lista para almacenar los objetos de tipo Producto
        self.productos = []

    def añadir_producto(self, p):
        if any(prod.id == p.id for prod in self.productos):
            print("⚠️ Error: El ID ya existe.")
        else:
            self.productos.append(p)
            print("✅ Producto registrado.")

    def eliminar_producto(self, id_p):
        for p in self.productos:
            if p.id == id_p:
                self.productos.remove(p)
                print("🗑️ Producto eliminado.")
                return
        print("❌ No se encontró el ID.")

    def actualizar_producto(self, id_p, cant=None, prec=None):
        for p in self.productos:
            if p.id == id_p:
                if cant is not None: p.cantidad = cant
                if prec is not None: p.precio = prec
                print("🔄 Actualización exitosa.")
                return
        print("❌ ID no encontrado.")

    def buscar_por_nombre(self, nombre):
        resultados = [p for p in self.productos if nombre.lower() in p.nombre.lower()]
        if resultados:
            for r in resultados: print(r)
        else:
            print("🔍 Sin coincidencias.")

    def mostrar_todo(self):
        if not self.productos:
            print("📭 Inventario vacío.")
        for p in self.productos:
            print(p)

def menu_interactivo():
    mi_inv = Inventario()
    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Ver todo | 6. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                id_p = int(input("ID único: "))
                nom = input("Nombre: ")
                cant = int(input("Cantidad: "))
                prec = float(input("Precio: "))
                mi_inv.añadir_producto(Producto(id_p, nom, cant, prec))
            except ValueError:
                print("⚠️ Error: Ingrese números válidos para ID, cantidad y precio.")
        elif opcion == "2":
            mi_inv.eliminar_producto(int(input("ID a eliminar: ")))
        elif opcion == "3":
            id_p = int(input("ID a actualizar: "))
            c = input("Nueva cantidad (vacío para omitir): ")
            p = input("Nuevo precio (vacío para omitir): ")
            mi_inv.actualizar_producto(id_p, int(c) if c else None, float(p) if p else None)
        elif opcion == "4":
            mi_inv.buscar_por_nombre(input("Nombre a buscar: "))
        elif opcion == "5":
            mi_inv.mostrar_todo()
        elif opcion == "6":
            print("Saliendo...")
            break

if __name__ == "__main__":
    menu_interactivo()