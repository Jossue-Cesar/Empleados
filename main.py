from models.empleado import Empleado
from utils.calculos import calculo_pago
e1 = Empleado('Roberto', 2600, 5)
e1.mostrar_info()
resultado = calculo_pago(e1.horas_trabajadas,e1.sueldo)
print(resultado)
