# Clase padre
class Cuenta:
    def __init__(self, titular, cantidad):
        self.titular = titular
        self.cantidad = cantidad

    def imprimir(self):
        print("Titular:", self.titular)
        print("Cantidad:", self.cantidad)


# Subclase CajaAhorro
class CajaAhorro(Cuenta):
    def mostrar(self):
        print("---- Caja de Ahorro ----")
        self.imprimir()


# Subclase PlazoFijo
class PlazoFijo(Cuenta):
    def __init__(self, titular, cantidad, plazo, interes):
        super().__init__(titular, cantidad)
        self.plazo = plazo
        self.interes = interes

    def calcular_interes(self):
        total = self.cantidad * self.interes / 100
        return total

    def mostrar(self):
        print("---- Plazo Fijo ----")
        self.imprimir()
        print("Plazo:", self.plazo)
        print("Interés:", self.interes)
        print("Interés ganado:", self.calcular_interes())


# Crear objetos
caja1 = CajaAhorro("Franco", 1000)
plazo1 = PlazoFijo("Milenka", 2000, 30, 5)

# Mostrar datos
caja1.mostrar()
print()
plazo1.mostrar()