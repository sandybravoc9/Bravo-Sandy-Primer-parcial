def calcular_promedio(numeros):
    """Calcula la media aritmética de una lista de números.

    Args:
        numeros (list[int | float]): Valores que se desean promediar.

    Returns:
        float: Suma de los valores dividida por su cantidad.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista debe contener al menos un número.")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    print(calcular_promedio([8, 9, 10]))