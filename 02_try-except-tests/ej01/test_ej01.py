from ej01 import obtener_edad

def test_edad_valida():
    assert obtener_edad({"edad": 28}, "edad") == 28
    assert obtener_edad({"edad": 0}, "edad") == 0

def test_sin_edad():
    error_raised = False
    try:
        obtener_edad({"nombre": "Ana"}, "edad")
    except KeyError:
        error_raised = True
        print("OK: KeyError lanzado correctamente")

    assert error_raised, 'obtener_edad({"nombre": "Ana"}, "edad") deberia dar error'
     
def test_no_numerico():
    error_raised = False
    try:
        obtener_edad({"edad": "veinte"}, "edad")
    except TypeError:
        error_raised = True
        print("OK: TypeError lanzado correctamente")

    assert error_raised, 'obtener_edad({"edad": "veinte"}, "edad") deberia dar error'


def test_edad_negativa():
    error_raised = False
    try:
        obtener_edad({"edad": -5}, "edad")
    except ValueError:
        error_raised = True
        print("OK: ValueError lanzado correctamente")        
    
    assert error_raised, 'obtener_edad({"edad": -5}, "edad") deberia dar error'

test_edad_valida()
test_sin_edad()
test_no_numerico()
test_edad_negativa()