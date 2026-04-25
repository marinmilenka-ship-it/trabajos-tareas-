class Calculadora:
    def __init__(self):
        self.numero1 = int(input("Ingrese un numero: "))
        self.numero2 = int(input("Ingrese un numero: "))

    def suma(self):
        resultado = self.numero1 + self.numero2
        print("Suma:", resultado)

    def resta(self):
        resultado = self.numero1 - self.numero2
        print("Resta:", resultado)

    def multiplicacion(self):
        resultado = self.numero1 * self.numero2
        print("Multiplicación:", resultado)

    def division(self):
        if self.numero2 != 0:
            resultado = self.numero1 / self.numero2
            print("División:", resultado)
        else:
            print("No se puede dividir por cero")

Calculadora1 = Calculadora()
Calculadora1.suma()
Calculadora1.resta()
Calculadora1.multiplicacion()
Calculadora1.division()