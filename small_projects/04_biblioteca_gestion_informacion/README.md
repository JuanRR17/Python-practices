# 📦 Proyecto 4. Biblioteca de gestión de información

**Objetivo:** transformar el proyecto anterior en una aplicación organizada mediante módulos y paquetes.  
Hasta ahora habrás creado aplicaciones relativamente pequeñas. Ahora vamos a empezar a trabajar con una estructura de proyecto más profesional.

---

## 🗂️ Estructura que tendrás que conseguir

    information_manager/
    │
    ├── main.py
    │
    ├── services/
    │   ├── __init__.py
    │   ├── api_client.py
    │   └── data_processor.py
    │
    ├── utils/
    │   ├── __init__.py
    │   ├── validators.py
    │   └── helpers.py
    │
    ├── models/
    │   ├── __init__.py
    │   └── information.py
    │
    └── data/
        └── information.json

---

## ⚙️ Funcionalidades

La aplicación deberá conservar las funcionalidades del proyecto anterior, pero distribuiremos las responsabilidades entre diferentes módulos.

Por ejemplo:

* `api_client.py`: comunicación con las APIs.
* `data_processor.py`: procesamiento de información.
* `validators.py`: validación de datos.
* `helpers.py`: funciones auxiliares.
* `information.py`: representación de la información.

---

## 🚀 Retos adicionales

1. Aprender a importar funciones y clases desde otros módulos.
2. Comprender qué sucede cuando ejecutamos un módulo directamente.
3. Comprender la utilidad de `if __name__ == "__main__":`.
4. Evitar las importaciones circulares.
5. Mantener una estructura coherente.

---

## 🎯 Qué debes conseguir

Dejar de pensar en Python como archivos individuales y empezar a entender cómo se construyen aplicaciones compuestas por múltiples módulos.
