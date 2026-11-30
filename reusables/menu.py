def menu():    
    while True:
        try:
            option = int(input("MENU:\n1. Ver pedidos\n2. Añadir pedido\n3. Buscar pedido\n4. Eliminar pedido\n5. Salir\n"))
            if option in range(1,6):
                print(f"Opción elegida: {option}. ", end="")
                match option:
                    case 1:
                        print("Ver pedidos")
                        #show()
                    case 2:
                        print("Añadir pedido")
                        #add_order()
                    case 3:
                        print("Buscar pedido")
                        #search_order()
                    case 4:
                        print("Eliminar pedido")
                        #delete_order()
                    case 5:
                        print("Salir")
                        print("¡Hasta la próxima!")
                        return            
            else:
                print("Elige una opción entre 1 y 5.")
        except ValueError:
            print("Elige una opción entre 1 y 5.")