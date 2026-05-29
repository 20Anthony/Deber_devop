def calcular_iva(precio):
    if precio < 0:
        return 0
    return precio * 0.15

def calcular_total(precio):
    return precio + calcular_iva(precio)

if __name__ == "__main__":
    precio_producto = 100
    print(f"Precio: ${precio_producto}")
    print(f"IVA: ${calcular_iva(precio_producto)}")
    print(f"Total: ${calcular_total(precio_producto)}")