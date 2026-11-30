print("=== NIVEL 4 ===")

print("**** EJERCICIO 6: Generador de informe semanal ****")

trabajos = [
    {"proyecto": "A320", "horas": 12},
    {"proyecto": "A350", "horas": 8},
    {"proyecto": "A320", "horas": 5}
]

def main():
    generate_report(trabajos)

def generate_report(jobs):
    # 1. Crear un diccionario para sumar las horas por proyecto
    report = {}
    total_general = 0
    for job in jobs:
        project = job["proyecto"]
        hours = job["horas"]
    
    # Sumar horas al proyecto correspondiente
        report[project] = report.get(project, 0) + hours
        total_general += hours
    # 2. Generar el informe
    #for proyecto, horas in informe.items():
    for project, hours in report.items():
        print(f"Proyecto {project}: {hours} horas")

    print(f"\nTotal general: {total_general} horas")

main()

"""
Generar un informe que muestre:

Plain Text
Proyecto A320: 17 horas
Proyecto A350: 8 horas
 
Total general: 25 horas

Este ejercicio es excelente porque enseña:

Acumuladores
Diccionarios dinámicos
Agrupación de datos
"""