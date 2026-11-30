def check_existing():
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