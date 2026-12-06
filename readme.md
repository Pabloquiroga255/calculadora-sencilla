# Calculadora Sencilla

Calculadora web que suma, resta, multiplica y divide dos números. La lógica está hecha en **Python** y se ejecuta directamente en el navegador con **PyScript**. La interfaz está hecha con **HTML** y **CSS**.

🔗 **Ver en línea:** https://pabloquiroga255.github.io/calculadora-sencilla/

## ¿Cómo funciona?

1. Al abrir la página, PyScript carga Python en el navegador. Los botones se activan cuando termina de cargar.
2. El usuario escribe dos números y presiona un botón: **+**, **−**, **×** o **÷**.
3. Python lee los números, hace la operación y muestra el resultado en la pantalla.
4. Si se divide por cero o falta un número, se muestra un mensaje de error.

## ¿Cómo está hecha?

```
calculadora-sencilla/
├── index.html                    # Estructura de la página
├── style.css                     # Diseño de la página
└── main.py                       # Lógica en Python
```

- **`index.html`**: tiene los dos campos, los cuatro botones y la pantalla del resultado. También carga PyScript y el archivo `main.py`.
- **`main.py`**: la función `calcular()` hace las operaciones, `try / except` maneja los errores y `@when("click", ...)` conecta cada botón con su operación.
- **`style.css`**: le da el diseño oscuro a la calculadora.

La página se publica con **GitHub Pages**: cada vez que se sube un cambio a `main`, GitHub Actions la actualiza automáticamente.

## Autor

**Pablo Quiroga** — Aprendiz ADSO, SENA.
