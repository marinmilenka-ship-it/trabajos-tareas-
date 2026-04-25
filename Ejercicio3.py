class Triangulo:
    def inicializar(self):
        self.lado1=int(input("Ingrese un lado: "))
        self.lado2=int(input("Ingrese un lado: "))
        self.lado3=int(input("Ingrese un lado: "))
        
    def lado_mayor(self):
        if self.lado1 > self.lado2 and self.lado1 > self.lado3:
            print("El lado mayor es:", self.lado1)
        elif self.lado2 > self.lado3:
            print("El lado mayor es:", self.lado2)
        else:
            print("El lado mayor es:", self.lado3)

    def tipo_triangulo(self):
        if self.lado1 == self.lado2 and self.lado1 == self.lado3:
            print("Es un triángulo equilátero")
        elif self.lado1 == self.lado2 or self.lado1 == self.lado3 or self.lado2 == self.lado3:
            print("Es un triángulo isósceles")
        else:
            print("Es un triángulo escaleno")


# programa principal
Triangulo1 = Triangulo()
Triangulo1.inicializar()
Triangulo1.lado_mayor()
Triangulo1.tipo_triangulo()