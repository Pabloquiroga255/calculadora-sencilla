from pyscript import document, when

SIMBOLOS = {"sumar": "+", "restar": "−", "multiplicar": "×", "dividir": "÷"}


def calcular(operacion, numero1, numero2):
    if operacion == "sumar":
        return numero1 + numero2
    elif operacion == "restar":
        return numero1 - numero2
    elif operacion == "multiplicar":
        return numero1 * numero2
    elif operacion == "dividir":
        if numero2 == 0:
            raise ZeroDivisionError
        return numero1 / numero2


def formatear(numero):
    # Muestra 5 en vez de 5.0 y 0.3 en vez de 0.30000000000000004
    numero = round(numero, 10)
    if numero == int(numero):
        return str(int(numero))
    return str(numero)


def mostrar(operacion_texto, resultado, error=False):
    document.querySelector("#operacion").innerText = operacion_texto
    pantalla = document.querySelector("#resultado")
    pantalla.innerText = resultado
    pantalla.className = "error" if error else "resultado"


def ejecutar(operacion):
    texto1 = document.querySelector("#numero1").value.replace(",", ".")
    texto2 = document.querySelector("#numero2").value.replace(",", ".")

    try:
        n1 = float(texto1)
        n2 = float(texto2)
    except ValueError:
        mostrar("", "Ingresa dos números válidos", error=True)
        return

    operacion_texto = formatear(n1) + " " + SIMBOLOS[operacion] + " " + formatear(n2)

    try:
        resultado = calcular(operacion, n1, n2)
        mostrar(operacion_texto, formatear(resultado))
    except ZeroDivisionError:
        mostrar(operacion_texto, "Error: No se puede dividir por cero", error=True)


# Conecta cada botón con su operación
@when("click", "#sumar")
def sumar(evento):
    ejecutar("sumar")


@when("click", "#restar")
def restar(evento):
    ejecutar("restar")


@when("click", "#multiplicar")
def multiplicar(evento):
    ejecutar("multiplicar")


@when("click", "#dividir")
def dividir(evento):
    ejecutar("dividir")


# Python ya cargó: se activan los botones
for boton in document.querySelectorAll("button"):
    boton.disabled = False
mostrar("Ingresa dos números y elige una operación", "0")
