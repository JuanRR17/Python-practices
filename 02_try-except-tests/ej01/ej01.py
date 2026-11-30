"""
Enunciado
Crea una función llamada obtener_edad que reciba:
- Un diccionario con información de un usuario.
- Una clave que indique qué dato queremos consultar.
Por ejemplo:
usuario = {    "nombre": "Ana",    "edad": 28,    "ciudad": "Madrid"}

La función debe devolver la edad del usuario.
Requisitos
1. La función recibe un diccionario y una clave.
2. Si la clave no existe, debe producirse un KeyError.
3. Si el valor asociado a la clave no es un número entero, debe producirse un TypeError.
4. Si la edad es negativa, debe producirse un ValueError.
5. Utiliza try-except para gestionar las excepciones.
6. No ocultes excepciones ni utilices except genéricos sin justificación.
Casos que debes contemplar
Entrada	Resultado esperado
{"edad": 28}, "edad"	Devuelve 28
{"nombre": "Ana"}, "edad"	KeyError
{"edad": "veinte"}, "edad"	TypeError
{"edad": -5}, "edad"	ValueError
{"edad": 0}, "edad"	Devuelve 0

3. Restricciones
- No utilices librerías externas.
- No utilices pytest todavía.
- Utiliza una función.
- Respeta PEP 8.
- No utilices assert dentro de la función.
- No utilices print() para sustituir el lanzamiento de excepciones.
"""

def obtener_edad(usuario: dict, clave: str) -> int:
    try:
        edad = usuario[clave]
    except KeyError:
        raise KeyError("La clave no existe")
    else:
        if not isinstance(edad, bool):
            raise TypeError("El valor asociado a la clave no es un número entero")
        if edad < 0:
            raise ValueError("La edad es negativa.")
    return edad