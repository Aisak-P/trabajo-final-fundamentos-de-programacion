"""Problema 2: promoción del menú de un restaurante.

Fundamentos de Programación - Fase 5 - Grupo 213022_609.
Entrega de Isaac Palomino Angulo, preparada con apoyo de IA.
Ejecutar con Python 3; no requiere instalar paquetes.
"""

import math


CATEGORIA_OBJETIVO = 'Platos fuertes'
UMBRAL = 30000
DESCUENTO = 0.15

# Cada fila contiene: [nombre del producto, categoría, precio base en COP].
MENU = [
    ['Bandeja paisa', 'Platos fuertes', 38000],
    ['Pasta napolitana', 'Platos fuertes', 40000],
    ['Menu del dia', 'Platos fuertes', 25000],
    ['Ensalada especial', 'Entradas', 32000],
    ['Torta de chocolate', 'Postres', 8000],
    ['Jugo de mango', 'Bebidas', 6000],
]


def calcular_precio_final(categoria, precio_base):
    """Aplica 15 % solo a la categoría objetivo con precio mayor al umbral."""
    if not isinstance(categoria, str) or not categoria.strip():
        raise ValueError('La categoria debe ser un texto no vacio.')
    if isinstance(precio_base, bool) or not isinstance(precio_base, (int, float)):
        raise ValueError('El precio debe ser numerico.')
    if not math.isfinite(precio_base) or precio_base < 0:
        raise ValueError('El precio debe ser finito y no negativo.')

    coincide_categoria = categoria.strip().casefold() == CATEGORIA_OBJETIVO.casefold()
    if coincide_categoria and precio_base > UMBRAL:
        return round(precio_base * (1 - DESCUENTO), 2)
    return round(precio_base, 2)


def validar_menu(menu):
    """Revisa la matriz completa antes de mostrar el informe."""
    if not isinstance(menu, list) or len(menu) < 6:
        raise ValueError('El menu debe contener al menos seis productos.')
    categorias = set()
    for fila in menu:
        if not isinstance(fila, (list, tuple)) or len(fila) != 3:
            raise ValueError('Cada fila debe tener nombre, categoria y precio base.')
        nombre, categoria, precio_base = fila
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError('El nombre del producto no puede estar vacio.')
        calcular_precio_final(categoria, precio_base)
        categorias.add(categoria.strip().casefold())
    if len(categorias) < 2:
        raise ValueError('El menu debe incluir productos de diferentes categorias.')


def formatear_pesos(valor):
    """Presenta pesos colombianos con dos decimales."""
    numero = f'{valor:,.2f}'
    return '$' + numero.replace(',', '_').replace('.', ',').replace('_', '.')


def mostrar_informe(menu):
    """Recorre todos los productos y muestra el precio base y el final."""
    validar_menu(menu)
    print('PROMOCION DEL MENU DEL RESTAURANTE')
    print(f'Categoria objetivo: {CATEGORIA_OBJETIVO}')
    print(f'Precio base mayor que {formatear_pesos(UMBRAL)} COP: descuento del 15 %.')
    print()
    print(f'{"Producto":<23} {"Categoria":<15} {"Precio base":>15} {"Precio final":>15}')
    print('-' * 71)
    productos_con_descuento = 0
    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        if precio_final < precio_base:
            productos_con_descuento += 1
        print(f'{nombre:<23} {categoria:<15} '
              f'{formatear_pesos(precio_base):>15} {formatear_pesos(precio_final):>15}')
    print('-' * 71)
    print(f'Productos con descuento: {productos_con_descuento} de {len(menu)}')


def main():
    mostrar_informe(MENU)


if __name__ == '__main__':
    try:
        main()
    except ValueError as error:
        print(f'Error en los datos: {error}')
        raise SystemExit(1)
