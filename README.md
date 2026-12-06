# 🧮 Calculadora Sencilla

Calculadora básica hecha en **Python** que realiza las cuatro operaciones aritméticas: **suma, resta, multiplicación y división**.

El proyecto tiene dos versiones, ambas 100 % en Python:

- **Consola:** `calculadora.py`, un menú interactivo en la terminal.
- **Interfaz gráfica:** `calculadora_gui.py`, una ventana con botones hecha con **Tkinter**.

Proyecto pequeño para practicar lógica de programación y Python.

---

## ✨ Funcionalidades

| Funcionalidad | Consola | Interfaz gráfica |
|---|:---:|:---:|
| Sumar, restar, multiplicar y dividir | ✅ | ✅ |
| Validación de división por cero | ✅ | ✅ |
| Validación de opciones / campos vacíos | ✅ | ✅ |
| Números decimales y negativos | ✅ | ✅ |
| Acepta coma o punto decimal (`3,5` o `3.5`) | — | ✅ |
| Historial de operaciones | — | ✅ |
| Atajos de teclado | — | ✅ |

---

## 📁 Estructura del proyecto

```
calculadora-sencilla/
├── calculadora.py       # Versión de consola
├── calculadora_gui.py   # Versión con interfaz gráfica (Tkinter)
└── README.md            # Documentación del proyecto
```

---

## ⚙️ Requisitos

- [Python 3](https://www.python.org/downloads/) instalado.
- **Tkinter** (solo para la interfaz gráfica). Ya viene incluido con Python en Windows y macOS.
  En Linux, si no lo tienes: `sudo apt install python3-tk`

No se necesita instalar ninguna librería externa.

---

## 🚀 Cómo usarla

Primero clona el repositorio:

```bash
git clone https://github.com/Pabloquiroga255/calculadora-sencilla.git
cd calculadora-sencilla
```

### Opción 1: Versión de consola

```bash
python calculadora.py
```

Ejemplo de uso:

```
--- Calculadora ---
1. Sumar
2. Restar
3. Multiplicar
4. Dividir
5. Salir
Ingrese una opción (1-5): 4
Ingrese el primer número: 10
Ingrese el segundo número: 4
Resultado: 2.5
```

### Opción 2: Interfaz gráfica

```bash
python calculadora_gui.py
```

1. Escribe el **primer número** y el **segundo número**.
2. Presiona el botón de la operación: **Sumar**, **Restar**, **Multiplicar** o **Dividir**.
3. El resultado aparece en la pantalla y se guarda en el **historial**.

**Atajos de teclado:**

| Tecla | Acción |
|---|---|
| `+` | Sumar |
| `-` | Restar (si el campo está vacío, escribe un número negativo) |
| `*` | Multiplicar |
| `/` | Dividir |
| `Enter` | Pasar al segundo número / sumar |
| `Esc` | Limpiar todo |

> 💡 En Windows también puedes abrirla con doble clic sobre `calculadora_gui.py`.

---

## 🧩 Cómo está organizado el código de la interfaz

`calculadora_gui.py` separa la **lógica** de la **ventana**:

- `calcular(operacion, numero1, numero2)`: hace la operación y lanza `ZeroDivisionError` si se divide por cero.
- `convertir(texto)`: convierte lo que escribe el usuario a `float` (o `None` si no es un número).
- `formatear(numero)`: muestra `5` en vez de `5.0` y `0.3` en vez de `0.30000000000000004`.
- Clase `Calculadora`: crea la ventana, los campos, los botones, la pantalla de resultado y el historial.

---

## 🛠️ Tecnologías

- **Python 3**
- **Tkinter** (librería estándar de Python para interfaces gráficas)

---

## 🧠 Lo que se practicó

- Ciclos (`while True`) y condicionales (`if / elif / else`).
- Conversión de datos con `float()` y validación de entradas.
- Manejo de errores con `try / except` (división por cero).
- Funciones y programación orientada a objetos (clases).
- Interfaces gráficas con Tkinter: widgets, eventos y atajos de teclado.

---

## 👤 Autor

**Pablo Quiroga** — Aprendiz de Análisis y Desarrollo de Software (ADSO), SENA.
GitHub: [@Pabloquiroga255](https://github.com/Pabloquiroga255)
