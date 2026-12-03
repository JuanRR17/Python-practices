# 🐍 Ruta de aprendizaje: 8 proyectos progresivos de Python

Te propongo hacer algo diferente a los ejercicios tradicionales de Python: vamos a construir una **ruta de proyectos progresivos**, en la que cada proyecto sea una pequeña aplicación real.

Mi objetivo es que, cuando termines, no solamente sepas utilizar individualmente `yield`, las comprensiones, las clases o las excepciones, sino que seas capaz de combinarlos para desarrollar aplicaciones completas.

Además, quiero que esta ruta te prepare para los contenidos del curso avanzado que estás siguiendo: creación de módulos y paquetes, programación orientada a objetos, manipulación de datos, APIs, programación de sistemas, etc.

---

## 🗺️ Contenido de la ruta

### 01. Gestor inteligente de tareas
* **Nivel 1 · Fundamentos**
* **Conceptos clave:** Strings, funciones, bucles, condicionales, listas, diccionarios y excepciones.

### 02. Analizador de datos
* **Nivel 2 · Estructuras avanzadas**
* **Conceptos clave:** Comprehensions, sets, `sorted`, `yield`, generadores y funciones.

### 03. Cliente de APIs: explorador de información
* **Nivel 3 · Internet y datos**
* **Conceptos clave:** `requests`, APIs, JSON, `random`, `sys` y excepciones.

### 04. Biblioteca de gestión de información
* **Nivel 4 · Modularización**
* **Conceptos clave:** Módulos, paquetes, imports, separación de responsabilidades y PEP8.

### 05. Sistema de inventario orientado a objetos
* **Nivel 5 · OOP**
* **Conceptos clave:** Clases, objetos, `classmethods`, variables de clase, herencia y encapsulación.

### 06. Servidor HTTP de información
* **Nivel 6 · Sistemas y redes**
* **Conceptos clave:** `http.server`, JSON, `sys`, APIs, módulos, excepciones y OOP.

### 07. Aplicación de gestión meteorológica
* **Nivel 7 · Integración**
* **Conceptos clave:** APIs, `requests`, JSON, OOP, generadores, paquetes y servidor HTTP.

### 08. Proyecto final: plataforma de información
* **Nivel 8 · Proyecto integrador**
* **Conceptos clave:** Todos los conceptos combinados en una aplicación modular y orientada a objetos.

---

## 🛠️ Cómo vamos a trabajar en cada proyecto

Esta parte es importante. No quiero que te limites a copiar código que yo te proporcione. Te propongo utilizar el siguiente método:

1. **Primero: planteamiento del proyecto**
   * Te proporcionaré los requisitos y las funcionalidades que debe tener la aplicación.
   * No te daré la solución.
2. **Segundo: desarrollo por etapas**
   * Dividiremos el proyecto en pequeños objetivos. Intentarás resolver cada uno por tu cuenta.
3. **Tercero: revisión de tu código**
   * Me pasarás tu código y lo revisaré.
   * Comprobaremos:
     * Si funciona correctamente.
     * Si has utilizado bien los conceptos.
     * Si existen errores o situaciones no contempladas.
     * Si hay formas más limpias de resolverlo.
     * Si cumple PEP8.
4. **Cuarto: mejora y refactorización**
   * Una vez que funcione, buscaremos mejorar el código.
   * Introduciremos conceptos nuevos cuando realmente aporten algo.
5. **Quinto: ampliación**
   * Te propondré nuevos requisitos para que tengas que modificar tu aplicación sin romper lo que ya funciona.
6. **Sexto: evaluación**
   * Antes de pasar al siguiente proyecto, comprobaremos que has entendido los conceptos y que puedes aplicarlos sin ayuda.

---

## 🧰 Herramientas y buenas prácticas que utilizaremos

Quiero que desde el principio te acostumbres a trabajar como se hace en proyectos reales:

| Herramienta | Cuándo la introduciremos |
| :--- | :--- |
| Entornos virtuales (`venv`) | Proyecto 1 |
| PEP8 | Desde el proyecto 1 |
| Black | Desde el proyecto 1 |
| Git | Proyecto 2 |
| `requests` | Proyecto 3 |
| JSON | Proyecto 3 |
| Módulos y paquetes | Proyecto 4 |
| OOP | Proyecto 5 |
| HTTP | Proyecto 6 |
| Arquitectura de aplicaciones | Proyectos 7 y 8 |

> También quiero introducir progresivamente los tests con `pytest`, aunque no estuvieran en tu lista original. Es una habilidad muy importante para desarrollar aplicaciones fiables.

---

## 📊 Tabla de seguimiento de los conceptos

Esta tabla recoge los conceptos que vamos a practicar en la ruta y el proyecto en el que los trabajaremos de forma más significativa:

| Concepto | Proyecto principal |
| :--- | :---: |
| Strings | 1 |
| Functions | 1 |
| Loops | 1 |
| Conditionals | 1 |
| Exceptions | 1 |
| List comprehension | 2 |
| Dictionary comprehension | 2 |
| Set | 2 |
| Sorted | 2 |
| Yield | 2 |
| Requests | 3 |
| Random | 3 |
| JSON | 3 |
| Sys | 3 |
| API | 3 |
| Create modules | 4 |
| Create packages | 4 |
| OOP | 5 |
| Classmethods | 5 |
| Class variables | 5 |
| Inheritance | 5 |
| HTTP server | 6 |
| PEP8 | Todos |
| Black | Todos |
| Pytest | Desde 2, progresivamente |

---

## 💡 Mi recomendación: cómo empezar

No intentaría hacer todos estos proyectos rápidamente. Prefiero que dediques tiempo a cada uno y que realmente entiendas lo que estás haciendo.

Hay algo que quiero evitar especialmente: que llegues a los temas avanzados del curso sabiendo escribir código que funciona, pero sin entender por qué está organizado de esa manera.

Por eso, vamos a aplicar **tres reglas**:

1. **No avanzaremos por haber terminado el código, sino por haber entendido el código.**
2. **No utilizaremos conceptos avanzados sin explicar previamente los fundamentos que necesites.**
3. **No te daré soluciones completas antes de que hayas tenido la oportunidad de resolver los problemas por tu cuenta.**
