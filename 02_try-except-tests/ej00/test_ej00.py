from ej00 import calcular_promedio

def test_lista_valida():
    assert calcular_promedio([10, 20, 30]) == 20
    assert calcular_promedio([4, 8, 12]) == 8
    assert calcular_promedio([5, 10]) == 7.5

def test_lista_vacia():
    # test: debe lanzar ValueError con lista vacía
    se_lanzo_error = False
    try:
        calcular_promedio([])
    except ValueError:
        se_lanzo_error = True
    assert se_lanzo_error, "calcular_promedio([]) debería lanzar ValueError"
    print("OK: ValueError lanzado correctamente")

def test_lista_errores_invalidos():
    # test: debe lanzar TypeError si el valor no es numérico
    lista: list[int | float] = [10, "hola", 30]
    se_lanzo_error = False
    try:
        calcular_promedio(lista)
    except TypeError:
        se_lanzo_error = True
    assert se_lanzo_error, "calcular_promedio([]) debería lanzar TypeError"
    print("OK: TypeError lanzado correctamente")

# Una mejora común cuando acumulas muchos tests en un solo archivo:
# agruparlos en funciones y llamarlas en una lista, 
# para que un fallo no impida ejecutar el resto:

tests = [test_lista_valida, test_lista_vacia, test_lista_errores_invalidos]

for t in tests:
    try:
        t()
        print(f"OK     {t.__name__}")
    except (AssertionError, TypeError) as e:
        print(f"FALLO  {t.__name__}: {e}")