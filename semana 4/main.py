from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

producto1 = Producto(
    "Parrillada cuarto de pollo",
    "Plato a la carta",
    "$25.00"
)

producto2 = Producto(
    "Mora",
    "Bebida",
    "$3.00"
)

cliente1 = Cliente(
    "Mario santi",
    "johnmena@correo.com"
)

restaurante = Restaurante()

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_cliente(cliente1)

print("=== PRODUCTOS REGISTRADOS ===")
restaurante.mostrar_productos()

print("=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()
