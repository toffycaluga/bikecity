# 🚲 BIKECITY - Sistema de Reservas de Bicicletas

## 🧩 Módulo 4 - Actividad Evaluada M4_AE5_ABPRO

**Nombre del proyecto:** BIKECITY  
**Objetivo:** Automatizar la gestión de bicicletas urbanas en un sistema sencillo, usando manejo de excepciones en Python.

---

## 👥 Integrantes del equipo

- Abraham Lillo 

---

## 📝 Contexto

Los fundadores de BIKECITY enfrentaban diversos problemas al manejar las reservas de bicicletas de forma manual:

- Doble reserva por falta de sincronización.
- Clientes que no retiraban las bicicletas.
- Errores en los cobros.
- Falta de control sobre la disponibilidad de las bicicletas.

---


## 🧠 Parte 1: Análisis y Conceptualización

Se elaboró un documento con respuestas a las siguientes preguntas:

- ¿Qué es una excepción en programación?
- Tipos comunes de excepciones.
- Uso de `try/except`, `raise`, `finally`.
- Definición de excepciones personalizadas.
- Limpieza y cierre de procesos críticos.

📄 Ver archivo: [`analisis_excepciones.ipynb` ]

---

## 🛠️ Parte 2: Implementación Técnica

El sistema está implementado en el archivo:

📂 `bikecity_reservas.py`

### Características técnicas:

- `class Bicicleta`: representa una bicicleta, con estado de disponibilidad.
- `class Reserva`: gestiona la reserva, validando errores con excepciones.
- `ReservaInvalidaError`: excepción personalizada para reservas no válidas.
- `try/except`: captura errores como reservas duplicadas o duración inválida.
- `finally`: muestra mensaje de cierre tras cada proceso.

---

## 💻 Ejecución del código

```bash
python bikecity_reservas.py
```

⌨️ con ❤️ por [Abraham Lillo](https://github.com/toffycaluga)