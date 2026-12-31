from models.empleado import Empleado
from repositories.empleado_repository import *

while True:
    print("[1] Registro Empleado\n")
    print("[2] Modificar Empleado\n")
    print("[3] Ver Empleado\n")
    print("[4] Eliminar Empleado\n")
    print("[5] Salir")
    option = int(input(">"))

    if option == 1:
        nombre = input("Ingresa el nombre del empleado->")
        sueldo = float(input("Ingresa el sueldo del empleado->"))
        e1 = Empleado(nombre,sueldo)
        registrar_empleado(e1.nombre,e1.sueldo)
        print(f"{e1.nombre} registrado correctamente")
    elif option == 2:
        id = int(input("Ingresa el id -> "))
        actualizar_empleado(e1.nombre,e1.sueldo,id)
    elif option == 3:
        listar_empleado()
    elif option == 4:
        id = int(input("ID -> "))
        eliminar_empleado(id, e1.nombre)
    elif option == 5:
        print("Saliendo......")
        break
    else:
        print("Ingresa un numero valido")
