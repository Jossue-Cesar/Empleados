class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo
class Jefe_Area(Empleado):
    def __init__(self, nombre, sueldo, area_cargo):
        super().__init__(nombre,sueldo)
        self.area_cargo = area_cargo
    def retorno_data(self):
        print(f"Nombre: {self.nombre}\n Area Cargo: {self.area_cargo}")