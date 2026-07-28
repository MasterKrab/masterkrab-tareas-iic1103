# La siguiente solución utiliza los contenidos mínimos del curso. Busca ser fácil y ordenada de implementar, evitando trucos y atajos para que sea más amigable para el estudiante.


def rendimiento(angulos, k):
    aviones_totales = len(angulos)

    # Se duplica la lista para simular el comportamiento circular
    for i in range(aviones_totales):
        angulos.append(360 + angulos[i])

    respuesta = 1

    # Fijamos un avión al inicio e intentamos extendernos "a la derecha" todo lo posible respetando el límite de k
    for i in range(len(angulos)):
        j = i

        # Mientras el siguiente avión esté dentro del límite de k, avanzamos
        while j + 1 < len(angulos) and angulos[j + 1] - angulos[i] <= k:
            j += 1

        # Podemos calcular la cantidad de aviones usando la diferencia de los índices
        aviones = j - i + 1

        # Como se duplicó la lista, evitamos contar más aviones de los que realmente existen
        aviones = min(aviones, aviones_totales)

        # Actualizamos la respuesta global con el máximo encontrado
        respuesta = max(respuesta, aviones)

    return respuesta
