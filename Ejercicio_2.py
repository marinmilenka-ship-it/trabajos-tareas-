class Persona:
    def inicializar(self): 
        self.nombre=input("Ingrese un nombre: ")
        self.edad=int(input("Ingrese una edad: "))
    def mostrar(self): 
        print("nombre: ",self.nombre) 
        print("edad: ",self.edad)
Persona1=Persona()        
Persona1.inicializar() 
Persona1.mostrar()
if Persona1.edad>=18:
    print("Es mayor de edad")
else:
    print("No es menor de edad")
        