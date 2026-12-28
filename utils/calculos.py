def calculo_pago(sueldo,horas):
    try:
        total = horas * sueldo
        return total
    except TypeError:
        print("Error: debes ingresar valores numericos")

def calculo_pago2(horas, sueldo):
    try:
        if horas < 0 or sueldo < 0:
            raise ValueError("No se permite valores negaticos")
        resultado = horas*sueldo
        return resultado
    except TypeError:
        print("ERROR: Ingresar valores numericos")
    except ValueError as error:
        print(error)