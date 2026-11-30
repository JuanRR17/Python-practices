print("=== NIVEL 6 ===")

print("**** EJERCICIO 8: Analizador de texto ****")

texto = input("Introduce un texto:\n")

texto = texto.lower().split()

print(texto)

palabras = {}

for palabra in texto:
    if palabra in palabras:
        palabras[palabra] += 1
    else:
        palabras[palabra] = 1

print(*(f"{palabra}: {palabras[palabra]}" for palabra in palabras), sep="\n")
