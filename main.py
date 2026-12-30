from models.empleado import Empleado
from repositories.empleado_repository import registrar_empleado,listar_empleado

"""nombre = input("Nombre[>]")
sueldo = input("Sueldo[>]")
e1 = Empleado(nombre,sueldo)
registrar_empleado(e1.nombre,e1.sueldo)"""
for nombre,sueldo in listar_empleado():
    print(nombre,sueldo)
