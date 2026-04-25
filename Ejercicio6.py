class Cliente:
    def __init__(self):
        self.nombre = input("Ingrese un nombre: ")
        self.cantidad = 0

    def depositar(self, monto):
        self.cantidad = self.cantidad + monto

    def extraer(self, monto):
        self.cantidad = self.cantidad - monto

    def mostrar_total(self):
        print("Cliente:", self.nombre)
        print("Dinero en la cuenta:", self.cantidad)

class Banco:
    def __init__(self):
        self.cliente1 = Cliente()
        self.cliente2 = Cliente()
        self.cliente3 = Cliente()

    def operar(self):
        # Cliente 1
        monto = int(input("Depósito cliente 1: "))
        self.cliente1.depositar(monto)
        monto = int(input("Extracción cliente 1: "))
        self.cliente1.extraer(monto)

        # Cliente 2
        monto = int(input("Depósito cliente 2: "))
        self.cliente2.depositar(monto)
        monto = int(input("Extracción cliente 2: "))
        self.cliente2.extraer(monto)

        # Cliente 3
        monto = int(input("Depósito cliente 3: "))
        self.cliente3.depositar(monto)
        monto = int(input("Extracción cliente 3: "))
        self.cliente3.extraer(monto)
        
    def mostrar_clientes(self):
        print("\n--- CLIENTES ---")
        self.cliente1.mostrar_total()
        self.cliente2.mostrar_total()
        self.cliente3.mostrar_total()

    def deposito_total(self):
        total = self.cliente1.cantidad + self.cliente2.cantidad + self.cliente3.cantidad
        print("\nDinero total en el banco:", total)

banco1=Banco()
banco1.operar()
banco1.mostrar_clientes()
banco1.deposito_total()