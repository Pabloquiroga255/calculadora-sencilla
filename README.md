# Calculadora Sencilla

Calculadora web que suma, resta, multiplica y divide dos números. La lógica está hecha en **Python** con **Flask**, y la interfaz con **HTML** y **CSS**.

## ¿Cómo funciona?

1. El usuario escribe dos números en la página.
2. Presiona un botón: **+**, **−**, **×** o **÷**.
3. El formulario envía los números a Python.
4. Python hace la operación y devuelve la página con el resultado.
5. Si se divide por cero o falta un número, se muestra un mensaje de error.

## ¿Cómo está hecha?

```
calculadora-sencilla/
├── app.py               # Lógica en Python (Flask)
├── templates/
│   └── index.html       # Estructura de la página
└── static/
    └── style.css        # Diseño de la página
```

- **`app.py`**: recibe los números del formulario, los convierte con `float()`, hace la operación con la función `calcular()` y maneja los errores con `try / except`.
- **`index.html`**: tiene el formulario con los dos campos y los cuatro botones, y muestra el resultado que envía Python.
- **`style.css`**: le da el diseño oscuro a la calculadora.

## Cómo ejecutarla

```bash
pip install flask
python app.py
```

Luego abre en el navegador: `http://127.0.0.1:5000`

## Autor

**Pablo Quiroga** — Aprendiz ADSO, SENA.
