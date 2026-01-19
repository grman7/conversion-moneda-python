# paso1: Definir el valor actual del Euro y Dolar con respecto al Peso Mexicano.

tipo_cambio_eur_a_mxn = 23.70 # En un caso más realista habría que consumir información de un BDD o API (BDD= BASE DE DATOS)
tipo_cambio_usd_a_mxn = 20.75 # En un caso más realista habría que consumir información de un BDD o API (BDD= BASE DE DATOS)

# paso2: Solicitar al usuario el tipo de conversión (Euro o Dólar a Mex).

tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ")

# paso3: Solicitar al usuario monto a convertir.

monto_a_convertir = float (input("Ingrese el monto a convertir: ")) #es un casteo para convetir formato a string a float para manejar decimales

# paso4: Realizar la conversión utilizando el tipo de cambio correspondiente.
# paso5: Mostrar el resultado de la conversión al usuario.

if tipo_conversion.upper() == "EUR": #upper devuelve string en mayuscula
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print ("El resultado de la conversión de EUR a MXN es:",resultado)
elif tipo_conversion.upper () == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print ("El resultado de la conversión de USD a MXN es:",resultado)
else:
    print("No está disponible este tipo de conversión actualmente.")