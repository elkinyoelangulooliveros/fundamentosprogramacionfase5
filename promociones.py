from decimal import Decimal

CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL = 25000
DESCUENTO = Decimal("0.15")

MENU = [
    ["Pollo a la plancha", "Plato fuerte", 30000],
    ["Pasta al pesto", "Plato fuerte", 25000],
    ["Arroz con verduras", "Plato fuerte", 22000],
    ["Tabla de quesos", "Entrada", 28000],
    ["Limonada", "Bebida", 8000],
    ["Torta de chocolate", "Postre", 14000],
]


def precio_final(categoria, precio_base):
    precio = Decimal(precio_base)
    if categoria == CATEGORIA_OBJETIVO and precio > UMBRAL:
        return precio * (1 - DESCUENTO)
    else:
        return precio


def verificar():
    casos = [
        ("Plato fuerte", 30000, 25500),
        ("Plato fuerte", 25000, 25000),
        ("Plato fuerte", 22000, 22000),
        ("Entrada", 28000, 28000),
        ("Bebida", 8000, 8000),
    ]
    for categoria, base, esperado in casos:
        assert precio_final(categoria, base) == esperado, (categoria, base)
    print(f"{len(casos)} casos aprobados.")


def main():
    verificar()
    print(f'{"Producto":24} {"Base COP":>10} {"Final COP":>10}')
    for nombre, categoria, base in MENU:
        final = precio_final(categoria, base)
        print(f"{nombre:24} {base:10,d} {final:10,.2f}")


if __name__ == "__main__":
    main()

