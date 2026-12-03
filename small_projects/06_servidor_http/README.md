# 🌐 Proyecto 6. Servidor HTTP de información

**Objetivo:** construir tu propio servidor HTTP utilizando las herramientas incluidas en Python.  
Este proyecto nos acercará a la programación de sistemas y redes. Utilizaremos `http.server`.

---

## ⚙️ Funcionalidades

El servidor deberá permitir:

* Consultar todos los productos del inventario.
* Consultar un producto concreto.
* Añadir nuevos productos.
* Modificar el stock.
* Eliminar productos.
* Devolver respuestas en formato JSON.

Por ejemplo, cuando alguien consulte:

    http://localhost:8000/products

El servidor devolverá los productos registrados.

Y cuando consulte:

    http://localhost:8000/products/1

Devolverá el producto cuyo identificador sea 1.

---

## 🛠️ Requisitos técnicos

* Utilizar `http.server`.
* Crear una clase que gestione las peticiones HTTP.
* Trabajar con métodos HTTP como `GET` y `POST`.
* Procesar datos JSON.
* Gestionar errores y códigos de respuesta.
* Utilizar `sys` para recibir parámetros de ejecución.
* Separar el servidor en un módulo independiente.

---

## 🎯 Qué debes conseguir

Entender cómo funciona un servidor HTTP básico y cómo se pueden comunicar dos aplicaciones mediante peticiones y respuestas.
