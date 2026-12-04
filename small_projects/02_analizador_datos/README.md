# 📊 Proyecto 2. Analizador de datos

**Objetivo:** crear una herramienta que analice grandes cantidades de información.  
Trabajaremos con un conjunto de datos ficticio que contenga ventas de una tienda.

---

## ⚙️ Funcionalidades

1. Calcular el importe total de las ventas.
2. Obtener las ventas superiores a una cantidad determinada.
3. Encontrar los productos más vendidos.
4. Identificar clientes únicos.
5. Ordenar las ventas por importe.
6. Calcular estadísticas generales.
7. Mostrar los resultados progresivamente, sin tener que generar todas las operaciones de golpe.

---

## 🛠️ Requisitos técnicos

| Concepto                 | Aplicación                          |
| :----------------------- | :---------------------------------- |
| List comprehension       | Filtrar ventas                      |
| Dictionary comprehension | Construir estadísticas por producto |
| Set                      | Obtener clientes únicos             |
| `sorted()`               | Ordenar ventas                      |
| `yield`                  | Generar resultados progresivamente  |
| Funciones                | Separar los cálculos                |

---

## 🧪 Ejercicio importante: `yield`

Imagina que tenemos un millón de ventas.  
No siempre interesa construir una lista con todos los resultados en memoria.  
Queremos crear una función generadora que vaya proporcionando las ventas superiores a una cantidad determinada.

La idea será:

    def get_expensive_sales(sales, minimum):
        for sale in sales:
            if sale["amount"] > minimum:
                yield sale

Tendrás que entender qué diferencia existe entre devolver una lista con `return` y producir resultados progresivamente con `yield`.

---

## 🎯 Qué debes conseguir

Aprender a transformar, filtrar, ordenar y analizar información utilizando las estructuras de datos de Python.
