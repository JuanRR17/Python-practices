# 🏭 Proyecto 5. Sistema de inventario orientado a objetos

> **OPERA · ERP MiPyme para LATAM | Inventario, facturación, contabilidad** (`operasuiteapp.com`)

**Objetivo:** desarrollar una aplicación de inventario utilizando programación orientada a objetos.  
Este proyecto será especialmente importante porque nos permitirá trabajar con clases en un contexto práctico.

---

## ⚙️ Funcionalidades

1. Crear productos.
2. Registrar entradas de mercancía.
3. Registrar salidas de mercancía.
4. Consultar el stock.
5. Buscar productos.
6. Calcular el valor total del inventario.
7. Crear diferentes categorías de productos.

---

## 🛠️ Requisitos técnicos

| Concepto | Aplicación |
| :--- | :--- |
| Clases | Representar productos e inventario |
| Variables de instancia | Nombre, precio y stock |
| Variables de clase | Contador global de productos |
| `classmethod` | Crear productos mediante métodos alternativos |
| Herencia | Crear diferentes tipos de productos |
| Encapsulación | Proteger y validar determinados atributos |
| Excepciones | Evitar operaciones inválidas |

---

## 🧩 Ejemplo de diseño

Podríamos tener una clase base:

    class Product:
        total_products = 0

        def __init__(self, name, price, stock):
            self.name = name
            self.price = price
            self.stock = stock
            Product.total_products += 1

Y posteriormente crear diferentes tipos de productos:

    class ElectronicProduct(Product):
        def __init__(self, name, price, stock, warranty_years):
            super().__init__(name, price, stock)
            self.warranty_years = warranty_years

No quiero que simplemente reproduzcas este código. Tendrás que decidir qué clases necesitas, qué responsabilidades tiene cada una y cómo deben relacionarse.

---

## 🎯 Qué debes conseguir

Comprender cuándo tiene sentido utilizar clases, cómo se relacionan entre ellas y cómo aplicar la herencia.
