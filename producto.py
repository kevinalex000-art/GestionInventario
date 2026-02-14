class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        # Inicializamos los atributos básicos del producto
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Getters y Setters para permitir la modificación segura de los datos
    @property
    def id(self): return self._id

    @property
    def nombre(self): return self._nombre
    @nombre.setter
    def nombre(self, valor): self._nombre = valor

    @property
    def cantidad(self): return self._cantidad
    @cantidad.setter
    def cantidad(self, valor): self._cantidad = valor

    @property
    def precio(self): return self._precio
    @precio.setter
    def precio(self, valor): self._precio = valor

    def __str__(self):
        return f"ID: {self._id} | Producto: {self._nombre} | Stock: {self._cantidad} | Precio: ${self._precio:.2f}"