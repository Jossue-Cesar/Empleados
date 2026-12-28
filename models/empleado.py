class Empleado:
    def __init__(self, nombre, sueldo, horas_trabajadas):
        self.nombre = nombre
        self.sueldo = sueldo
        self.horas_trabajadas = horas_trabajadas
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}\n Sueldo: {self.sueldo}\n Horas:{self.horas_trabajadas}")
    