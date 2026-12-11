# 🌐 Proyecto 3. Cliente de APIs: explorador de información

**Objetivo:** desarrollar una aplicación que consulte servicios externos y trabaje con información procedente de Internet.  
Utilizaremos APIs públicas para obtener información real.

Puedes utilizar, por ejemplo:

- **JSONPlaceholder:** datos ficticios de usuarios, publicaciones y comentarios.
- **Open-Meteo:** información meteorológica.
- **PokéAPI:** información sobre Pokémon.

---

## ⚙️ Funcionalidades

1. Consultar información de una API.
2. Buscar elementos por identificador.
3. Mostrar los resultados de manera organizada.
4. Guardar respuestas en formato JSON.
5. Recuperar información guardada anteriormente.
6. Seleccionar elementos aleatoriamente.
7. Permitir que el usuario elija qué información quiere consultar.

---

## 🛠️ Requisitos técnicos

| Biblioteca |
o concepto | Aplicación |
| :------------ | :---------------------------------------------------- |
| `requests` | Realizar peticiones HTTP |
| `json` | Leer y guardar información JSON |
| `random` | Seleccionar elementos aleatorios |
| `sys` | Recibir argumentos desde la terminal |
| Excepciones | Gestionar errores de conexión y respuestas incorrectas |
| Funciones | Separar las operaciones |

---

## 💻 Ejemplo de funcionamiento

Mi recomendación es que **la aplicación funcione exclusivamente mediante comandos CLI, sin menú interactivo**.

Es una buena oportunidad para aprender a utilizar `sys.argv` y diseñar programas que se ejecutan directamente desde la terminal, algo que te vendrá muy bien para el curso avanzado.

# **Proyecto 3: API Explorer**

## **1. Cómo debe funcionar**

La aplicación tendrá un único punto de entrada: `main.py`.

El usuario siempre ejecutará el programa desde la terminal indicando qué quiere consultar.

Por ejemplo:

```
python main.py pokemon pikachu
```

O:

```
python main.py starwars character luke
```

La aplicación interpretará los argumentos, consultará la API correspondiente y mostrará los resultados.

**No habrá menús, preguntas interactivas ni solicitudes de datos mediante&#x20;**`input()`**.**

## **2. Comandos que deberá admitir**

Vamos a definir una interfaz de comandos coherente.

### **A. Consultas de Pokémon**

| Comando                                            | Comportamiento                  |
| -------------------------------------------------- | ------------------------------- |
| `python main.py pokemon pikachu`                   | Consulta Pikachu                |
| `python main.py pokemon charizard`                 | Consulta Charizard              |
| `python main.py pokemon 25`                        | Consulta el Pokémon con ID 25   |
| `python main.py pokemon random`                    | Selecciona un Pokémon aleatorio |
| `python main.py pokemon compare pikachu charizard` | Compara dos Pokémon             |

Cuando consultes un Pokémon, mostrarás:

- Nombre.
- Identificador.
- Altura.
- Peso.
- Tipos.
- Habilidades.
- Estadísticas principales.

En las comparaciones mostrarás las estadísticas de ambos Pokémon en una tabla.

### **B. Consultas de Star Wars**

| Comando                                   | Comportamiento                    |
| ----------------------------------------- | --------------------------------- |
| `python main.py starwars character luke`  | Busca personajes por nombre       |
| `python main.py starwars character 1`     | Consulta el personaje con ID 1    |
| `python main.py starwars planet tatooine` | Busca planetas                    |
| `python main.py starwars film 1`          | Consulta una película             |
| `python main.py starwars starship 9`      | Consulta una nave espacial        |
| `python main.py starwars random`          | Selecciona un personaje aleatorio |

Cuando consultes un personaje, mostrarás:

- Nombre.
- Altura.
- Peso.
- Género.
- Planeta de origen.
- Películas en las que aparece.

Cuando consultes un planeta, mostrarás:

- Nombre.
- Periodo de rotación.
- Periodo orbital.
- Diámetro.
- Clima.
- Terreno.
- Población.

## **3. Qué ocurre internamente cuando ejecutas un comando**

Veamos un ejemplo:

```
python main.py pokemon pikachu
```

El funcionamiento será el siguiente:

**1. Usuario**

Ejecuta el comando en la terminal.

**2. main.py**

Lee los argumentos mediante `sys.argv`.

**3. Interpretación del comando**

Identifica que se solicita un Pokémon llamado Pikachu.

**4. Petición HTTP**

Utiliza `requests` para consultar PokéAPI.

**5. Procesamiento**

Interpreta el JSON y extrae la información necesaria.

**6. Resultado**

Muestra la información en la terminal.

## **4. Qué sucede cuando el comando es incorrecto**

También tendrás que implementar un sistema de ayuda.

Por ejemplo, si el usuario ejecuta:

```
python main.py
```

La aplicación mostrará:

```
API EXPLORER

Usage:
    python main.py pokemon <name|id|random|all>
    python main.py pokemon compare <name1|id1> <name2|id2>
    python main.py pokemon <name|id|random> --save

    python main.py starwars <character|planet|film|starship> <name|random|all>

    python main.py starwars <character|planet|film|starship> <name|random>

    python main.py load <pokemon|starwars> <name|id>

Example:
    python main.py pokemon pikachu
```

También tendrás que controlar:

- Comandos desconocidos.
- Argumentos insuficientes.
- Identificadores incorrectos.
- Elementos inexistentes.
- Errores de conexión.
- Respuestas HTTP incorrectas.

## **5. Qué conceptos aprenderás realmente**

Este diseño permite practicar todos los conceptos previstos para el proyecto:

| Concepto       | Aplicación práctica              |
| -------------- | -------------------------------- |
| Strings        | Interpretar y validar argumentos |
| Functions      | Separar las operaciones          |
| Conditionals   | Decidir qué comando ejecutar     |
| Loops          | Recorrer resultados              |
| Exceptions     | Controlar errores                |
| `requests`     | Consultar las APIs               |
| `json`         | Guardar y recuperar resultados   |
| `random`       | Elegir elementos aleatorios      |
| `sys`          | Leer argumentos CLI              |
| `sorted()`     | Ordenar resultados               |
| Sets           | Obtener elementos únicos         |
| Comprehensions | Transformar y filtrar datos      |

También practicaremos las peticiones encadenadas: por ejemplo, consultar un personaje de Star Wars y después consultar su planeta de origen utilizando la URL que devuelve SWAPI.

# **6. Una decisión adicional: ¿dónde guardamos los datos?**

Quiero que la aplicación tenga dos posibilidades:

- Consultar directamente la API cuando ejecutas un comando.
- Guardar determinados resultados en archivos JSON y poder recuperarlos posteriormente.

No implementaremos todavía una caché automática compleja. Primero aprenderás a guardar y recuperar información de forma explícita.

**En resumen:** el Proyecto 3 será una aplicación CLI pura. No tendrá menú, no utilizará `input()` y cada operación se realizará mediante un comando. El usuario decide qué quiere hacer antes de ejecutar el programa.

Así tendremos una arquitectura clara y, además, el Proyecto 4 podrá centrarse en convertir este `main.py` en una aplicación organizada mediante módulos y paquetes.

## 🎯 Qué debes conseguir

Comprender cómo se comunican las aplicaciones Python con servicios externos y cómo procesar la información que reciben.
