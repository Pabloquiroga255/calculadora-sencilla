from flask import Flask, render_template, request

app = Flask(__name__)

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
    return str(int(numero)) if numero == int(numero) else str(numero)


@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    error = None
    operacion_texto = None
    numero1 = request.form.get("numero1", "")
    numero2 = request.form.get("numero2", "")

    if request.method == "POST":
        operacion = request.form.get("operacion")
        try:
            n1 = float(numero1.replace(",", "."))
            n2 = float(numero2.replace(",", "."))
            operacion_texto = f"{formatear(n1)} {SIMBOLOS[operacion]} {formatear(n2)}"
            resultado = formatear(calcular(operacion, n1, n2))
        except (ValueError, KeyError):
            error = "Ingresa dos números válidos"
        except ZeroDivisionError:
            error = "Error: No se puede dividir por cero"

    return render_template(
        "index.html",
        numero1=numero1,
        numero2=numero2,
        resultado=resultado,
        error=error,
        operacion_texto=operacion_texto,
    )


if __name__ == "__main__":
    app.run(debug=True)
