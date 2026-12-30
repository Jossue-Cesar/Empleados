def calculo_pago(horas, sueldo):
    try:
        if horas < 0 or sueldo < 0:
            raise ValueError("No se permite valores negaticos")
        resultado = horas*sueldo
        return resultado
    except TypeError:
        print("ERROR: Ingresar valores numericos")
    except ValueError as error:
        print(error)
def calculo_bono(sueldo):
    try:
        n_sueldo = sueldo + 113
        return n_sueldo
    except TypeError:
        print("Ingresa datos correctos")
    except ValueError as error:
        print(error)