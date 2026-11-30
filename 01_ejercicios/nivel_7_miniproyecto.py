print("=== NIVEL 7 ===")

print("**** MINIPROYECTO: Gestor de horas de trabajo ****")

registros = [ {"fecha": "2026-11-18", "proyecto": "A350", "horas": 4}, {"fecha": "2026-11-18", "proyecto": "A320", "horas": 14}, {"fecha": "2026-11-19", "proyecto": "A350", "horas": 7}, {"fecha": "2026-11-19", "proyecto": "Boeing 787", "horas": 5}, {"fecha": "2026-11-20", "proyecto": "A320", "horas": 3}, {"fecha": "2026-11-20", "proyecto": "A350", "horas": 8}, {"fecha": "2026-11-21", "proyecto": "Boeing 787", "horas": 4}, {"fecha": "2026-11-21", "proyecto": "A320", "horas": 2}, {"fecha": "2026-11-22", "proyecto": "A350", "horas": 6}, {"fecha": "2026-11-22", "proyecto": "Boeing 787", "horas": 7}, {"fecha": "2026-11-23", "proyecto": "A320", "horas": 5}, {"fecha": "2026-11-23", "proyecto": "A350", "horas": 3}, {"fecha": "2026-11-24", "proyecto": "Boeing 787", "horas": 9}, {"fecha": "2026-11-24", "proyecto": "A320", "horas": 4}, ]
#registros = []

def main():
    menu()

def menu():
    options = ["",
        "1. Añadir registro",
        "2. Ver registros",
        "3. Buscar proyecto",
        "4. Informe horas",
        "5. Salir"
               ] 

    while True:
        try:
            option = int(input(f"\nEscoge una opción:\n{options[1]}\n{options[2]}\n{options[3]}\n{options[4]}\n{options[5]}\n"))
            if option in range(1,len(options)):
                match option:
                    case 1:
                        add_reg()
                    case 2:
                        show_regs()
                    case 3:
                        search_proj()
                    case 4:
                        report()
                    case 5:
                        print("Hasta la próxima!")
                        return
            else:
                print("Escoge una opción entre el 1 y el 5")
                
        except ValueError:
            print("Escoge una opción entre el 1 y el 5")

def add_reg():
#Enter and validate date
    DAYS_IN_MONTH = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    while True:
        try:
            date = input("Introduzca una fecha con el formato AAAA-MM-DD: ").strip().split("-")
            if len(date) != 3:
                raise ValueError
            year = int(date[0])
            month = int(date[1])
            day = int(date[2])
            if 2000 <= year <= 2026 and 1 <= month <= 12 and 1 <= day <= DAYS_IN_MONTH[month]:
                break
            else:
                print("Fecha no válida.")
        except ValueError:
            print("Introduce un formato de fecha válido con el formato AAAA-MM-DD:")
    valid_date = f"{year:04d}-{month:02d}-{day:02d}"

#Enter project
    project = input("Introduzca el proyecto: ").strip().upper()

#Enter hours
    while True:
        try:
            hours = int(input("Introduzca las horas del proyecto en formato digital: "))
            break
        except ValueError:
            print("Formato no válido.")

#Add registration

    registros.append({
        "fecha" : valid_date,
        "proyecto" : project,
        "horas" : hours 
    })
    print(registros)

def show_regs():
    if registros:
        print(*(f"Fecha: {reg["fecha"]} | Proyecto: {reg["proyecto"]} | Horas: {reg["horas"]}" for reg in registros), sep="\n")
    else:
        print("NO HAY REGISTROS")

def search_proj():
    if registros:
    #Enter and validate proj
        while True:
            proj = input("Introduzca el proyecto: ").strip().upper()
            if any(reg["proyecto"] == proj for reg in registros):
                break
            else:
                print("El proyecto no existe.")
                exit = input("Para salir, pulse Enter. Para introducir otro proyecto, pulsa cualquier otra tecla.\n")
                if exit == "":
                    return
        print(f"Project selected: {proj}")

    #REPORT
        print("="*5, f"INFORME PROYECTO {proj}", "="*5, end="\n")

    #Show quantity of regs
        regs = 0
        for reg in registros:
            if reg["proyecto"] == proj:
                regs += 1
        print(f"Número de registros: {regs}")

    #Show project hours
        hours = 0
        for reg in registros:
            if reg["proyecto"] == proj:
                hours += reg["horas"]
        print(f"Total horas proyecto {proj}: {hours}")

    #Show average hours
        print(f"Horas medias por registro: {hours/regs}")

    #Show project regs
        print("\nDetalle:")
        for reg in registros:
            if reg["proyecto"] == proj:
                print(f"{reg["fecha"]} -> {reg["horas"]} h")
    else:
        print("NO HAY REGISTROS")

def report():
    if registros:
        print("="*5, "INFORME DE HORAS", "="*5)
    #Show hours per project
        report = {}
        total_hours = 0
        #Create new object "hours per project"
        for proj in registros:
            name = proj["proyecto"]
            hours = proj["horas"]
            report[name] = report.get(name,0) + hours
            total_hours += hours
        print(report)
        #Show hours per project
        print("\n")
        for proj , hours in report.items():
            print(f"{proj}: {hours} h")
    #Show total hours
        print("-"*12)
        print(f"TOTAL GENERAL: {total_hours} h")
    #Show project with most hours
        all_hours = list(report.values())
        all_hours.sort()
        most_hours = all_hours[-1]
        most_hours_projects = [(p,h)for p, h in report.items() if h == most_hours]

        if len(most_hours_projects) == 1:
            print(f"PROYECTO CON MÁS HORAS: {most_hours_projects[0][0]} ({most_hours_projects[0][1]} h)")
        elif len(most_hours_projects) > 1:
            print("PROYECTOS CON MÁS HORAS:")
            for p in most_hours_projects:
                print(f"{p[0]} ({p[1]} h)")
    else:
        print("NO HAY REGISTROS")
main()