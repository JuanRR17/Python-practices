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

### 1. Funcionalidades con SWAPI

Tu aplicación deberá permitir:

1. Consultar todos los personajes disponibles.
2. Buscar un personaje por nombre.
3. Consultar sus características: altura, peso, género, planeta de origen y películas.
4. Consultar películas.
5. Buscar planetas.
6. Consultar naves espaciales.
7. Mostrar los resultados ordenados por diferentes criterios.
   Ejemplo de búsqueda:
   API EXPLORER - STAR WARS

Introduce un personaje: Luke Skywalker

Nombre: Luke Skywalker
Altura: 172 cm
Peso: 77 kg
Género: Male
Planeta: Tatooine
Películas: 6, 5, 3, 1, 2, 4

Un detalle interesante: SWAPI devuelve relaciones mediante URLs. Por ejemplo, el personaje puede contener la dirección de su planeta de origen. Tendrás que realizar una segunda petición para obtener el nombre del planeta.

Esto te permitirá practicar peticiones encadenadas.

### 2. Funcionalidades con PokéAPI

Tu aplicación deberá permitir:

1. Buscar un Pokémon por nombre.
2. Buscarlo por número de Pokédex.
3. Obtener un Pokémon aleatorio.
4. Consultar sus tipos.
5. Consultar sus habilidades.
6. Consultar sus estadísticas.
7. Consultar sus movimientos.
8. Comparar dos Pokémon.
   Ejemplo:
   API EXPLORER - POKEMON

Introduce un Pokémon: pikachu

Nombre: Pikachu
ID: 25
Altura: 0.4 m
Peso: 6.0 kg
Tipos: Electric

Estadísticas:
HP: 35
Attack: 55
Defense: 40
Special Attack: 50
Special Defense: 50
Speed: 90

### 3. Funcionalidades comunes

Las dos APIs compartirán algunas funcionalidades:
Funcionalidad SWAPI PokéAPI
Buscar por nombre Sí Sí
Consultar por identificador Sí Sí
Mostrar información detallada Sí Sí
Seleccionar elemento aleatorio Sí Sí
Ordenar resultados Sí Sí
Guardar resultados en JSON Sí Sí
Recuperar información guardada Sí Sí
Gestionar errores HTTP Sí Sí

### 4. Conceptos Python que practicarás

Mantendremos los objetivos técnicos originales:

- requests: peticiones HTTP.
- json: almacenamiento y recuperación de información.
- random: selección aleatoria.
- sys: argumentos desde la terminal.
- Excepciones: gestión de errores.
- Funciones: separación de responsabilidades.
- Listas y diccionarios: procesamiento de respuestas.
- sorted(): ordenación.
- Sets y comprensiones: análisis de resultados.

### 5. Organización inicial

Quiero que inicialmente desarrolles el proyecto en un único archivo main.py. Todavía no vamos a introducir módulos y paquetes porque eso será precisamente el objetivo del proyecto 4.

Cuando terminemos, tendremos una aplicación que se ejecutará de formas parecidas a estas:

python main.py starwars character luke

python main.py starwars planet tatooine

python main.py pokemon pikachu

python main.py pokemon random

python main.py pokemon compare pikachu charizard

Estos comandos son ejemplos de la interfaz que tendrás que diseñar; no son código que debas copiar literalmente.

Una recomendación: no te limites a hacer consultas sencillas. Lo más interesante de este proyecto será aprender a trabajar con respuestas que contienen otras URLs, realizar varias peticiones relacionadas, procesar los resultados y construir información nueva a partir de ellos.

## 🎯 Qué debes conseguir

Comprender cómo se comunican las aplicaciones Python con servicios externos y cómo procesar la información que reciben.
