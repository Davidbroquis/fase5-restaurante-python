# Nombre del estudiante: Luis David Broquis Barahona
# Grupo: 213022_642
# Programa: FUNDAMENTOS DE PROGRAMACIÓN - (213022A_2204)
# Código Fuente: autoría propia



# R1: Crear la matriz con los productos del restaurante

menu = [
    ["Hamburguesa", "Comidas rápidas", 25000],
    ["Pizza", "Comidas rápidas", 20000],
    ["Empanada", "Comidas rápidas", 3000],
    ["Coca-Cola personal", "Bebidas", 3000],
    ["Agua", "Bebidas", 2000],
    ["Jugo natural", "Bebidas", 3000],
]

# Variables de la promoción

categoria_objetivo = "Comidas rápidas"
umbral_precio = 10000
descuento = 0.15


# R2 y R3: Evaluar las condiciones y calcular el precio final

def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        valor_descuento = precio_base * descuento
        precio_final = precio_base - valor_descuento
    else:
        precio_final = precio_base

    return precio_final


# R4: Recorrer la matriz y mostrar los resultados

print("===== MENÚ DEL RESTAURANTE =====")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("------------------------------")