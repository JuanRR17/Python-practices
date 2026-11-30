"""
Enunciado
Crea una función llamada calcular_promedio que reciba una lista de números y devuelva su promedio.

Pero hay una condición: debes gestionar correctamente los posibles errores.
Requisitos
1. La función recibe una lista de números.
2. Calcula y devuelve el promedio.
3. Si la lista está vacía, debe producirse un ValueError.
4. Si alguno de los elementos no es numérico, debe producirse un TypeError.
5. Utiliza try-except para gestionar las excepciones.
6. No debes ocultar errores utilizando un except genérico sin justificación.
Casos que debes contemplar
Entrada	Comportamiento esperado
[10, 20, 30]	Devuelve 20
[5, 10]	Devuelve 7.5
[]	Gestiona ValueError
[10, "hola", 30]	Gestiona TypeError
[4, 8, 12]	Devuelve 8

Restricciones
- Utiliza una función.
- No utilices librerías externas.
- No utilices numpy.
- No utilices statistics.
- No utilices pytest todavía.
- Respeta PEP 8.
"""

def calcular_promedio(lista: list[int | float]) -> float:
    suma: float = 0

    if not lista:
        raise ValueError("La lista está vacía y se requiere contenido.")

    try:
        for elemento in lista:
            suma += elemento
        return suma / len(lista)
    except TypeError:
        raise TypeError("El elemento no es numérico")
        # or 
        # raise