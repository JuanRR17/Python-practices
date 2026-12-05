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

| Biblioteca o concepto | Aplicación                                             |
| :-------------------- | :----------------------------------------------------- |
| `requests`            | Realizar peticiones HTTP                               |
| `json`                | Leer y guardar información JSON                        |
| `random`              | Seleccionar elementos aleatorios                       |
| `sys`                 | Recibir argumentos desde la terminal                   |
| Excepciones           | Gestionar errores de conexión y respuestas incorrectas |
| Funciones             | Separar las operaciones                                |

---

## 💻 Ejemplo de funcionamiento

El usuario ejecutará:

    python main.py pokemon pikachu

La aplicación consultará la API y mostrará información sobre Pikachu.

También deberá poder ejecutarse de esta forma:

    python main.py pokemon random

En este caso seleccionará un Pokémon aleatorio.

---

## 🎯 Qué debes conseguir

Comprender cómo se comunican las aplicaciones Python con servicios externos y cómo procesar la información que reciben.
