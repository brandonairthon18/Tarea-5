catalogo = [
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Batman", 1989, 7.6, "Acción"],
    ["El viaje de Chihiro", 2019, 7.8, "Ciencia ficción"],
    ["Parásitos", 2019, 8.6, "Suspenso"],
    ["Alien", 1979, 8.5, "Terror"],
    ["El gran hotel Budapest", 2014, 8.1, "Comedia"],
    ["Diario de una pasión", 2004, 7.8, "Romance"],
    ["Película reciente mala", 2020, 5.5, "Drama"],
    ["Película reciente buena", 2022, 8.9, "Acción"],
]

umbral_calificacion = 7.0
anio_limite = 2018


def contar_titulos_populares(matriz, umbral, anio):
    contador = 0
    for fila in matriz:
        if fila[2] >= umbral and fila[1] >= anio:
            contador += 1
    return contador


cantidad_titulos_populares = contar_titulos_populares(
    catalogo, umbral_calificacion, anio_limite
)
print("Cantidad de títulos populares:", cantidad_titulos_populares)