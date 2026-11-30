print("=== NIVEL 5 ===")

print("**** EJERCICIO 7: Simular una base de datos de planos ****")

planos = [
    {
        "codigo": "DWG001",
        "revision": 3,
        "autor": "Juan",
        "estado": "aprobado"
    },
    {
        "codigo": "DWG002",
        "revision": 1,
        "autor": "Ana",
        "estado": "pendiente"
    },
    {
        "codigo": "DWG003",
        "revision": 2,
        "autor": "Carlos",
        "estado": "rechazado"
    },
    {
        "codigo": "DWG004",
        "revision": 5,
        "autor": "Juan",
        "estado": "aprobado"
    },
    {
        "codigo": "DWG005",
        "revision": 4,
        "autor": "Ana",
        "estado": "aprobado"
    }
]

def main():
    while True:
        try:
            option = int(input("MENU:\n1. Buscar plano por código\n2. Mostrar todas las revisiones\n3. Filtrar aprobados\n4. Filtrar por autor\n5. Obtener la última revisión\n6. Salir\n"))
            if option in range(1,7):
                print(f"Opción elegida: {option}. ", end="")
                match option:
                    case 1:
                        print("Buscar plano por código")
                        show_drawing()
                    case 2:
                        print("Mostrar todas las revisiones")
                        show_all()
                    case 3:
                        print("Filtrar aprobados")
                        filter_approved()
                    case 4:
                        print("Filtrar por autor")
                        filter_author()
                    case 5:
                        print("Obtener la última revisión")
                        get_last_rev()
                    case 6:
                        print("Salir")
                        print("¡Hasta la próxima!")
                        return            
            else:
                print("Elige una opción entre 1 y 6.")
        except ValueError:
            print("Elige una opción entre 1 y 6.")

def display_drawing(drw):
    print(f"Code: {drw["codigo"]} | Revision: {drw["revision"]} | Author: {drw["autor"]} | Status: {drw["estado"]}")


def show_drawing():
#Check that the drawing exists
    while True:
        code = input("Introduce el Código del plano que quiere ver: ")
        if any(d["codigo"] == code for d in planos):
            break
        else:
            print("El código introducido no existe.")
            exit = input("Para salir, pulse Enter. Pulse cualquier otra tecla para introducir otro Código.\n")
            if exit == "":
                return
#Search the drawing (only one)
    drawing = next((d for d in planos if d["codigo"] == code), None)
    display_drawing(drawing)
    

def show_all():
    print(*(f'Revision: {d["revision"]}' for d in planos), sep="\n")

def filter_approved():
#Filter and show
    approved =[d for d in planos if d["estado"] == "aprobado"]

    if not approved:
        print("No hay planos aprobados.")
    else:
        for a in approved:
            display_drawing(a)

def filter_author():
#Check that the author exists
    while True:
        author = input("Introduce el Autor de los planos que quiere ver: ")
        if any(d["autor"] == author for d in planos):
            break
        else:
            print("El Autor introducido no existe.")
            exit = input("Para salir, pulse Enter. Pulse cualquier otra tecla para introducir otro Código.\n")
            if exit == "":
                return
#Filter and show
    from_author =[d for d in planos if d["autor"] == author]

    if not from_author:
        print("Este autor no tiene planos.")
    else:
        for a in from_author:
            display_drawing(a)

def get_last_rev():
#Get list of rev
    revs = [r["revision"] for r in planos]
    revs.sort()
    revs.reverse()
    print(f"Última revisión: {revs[0]}")

main()
