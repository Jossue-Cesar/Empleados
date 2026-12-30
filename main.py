from models.empleado import Empleado
from repositories.empleado_repository import registrar_empleado,listar_empleado

while True:
    print("[1] Registro Empleado\n")
    print("[2] Modificar Empleado\n")
    print("[3] Eliminar Empleado\n")
    print("[4] Salir\n")
    option = int(input(">"))

    if option == 1:
        nombre = input("Ingresa el nombre del empleado->")
        sueldo = float(input("Ingresa el sueldo del empleado->"))
        e1 = Empleado(nombre,sueldo)
        registrar_empleado(e1.nombre,e1.sueldo)
        print(f"{e1.nombre} registrado correctamente")
    elif option == 2:
        
    else:
        print("Ingresa un numero valido")
