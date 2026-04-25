class Alumno:
    def inicializar(self,nom,nota): 
        self.nombre=nom 
        self.noti=int(input("Ingrese una nota: "))
    def mostrar(self): 
        print("nombre: ",self.nombre) 
        print("nota: ",self.noti)
Alumno1=Alumno()        
Alumno1.inicializar("Agusto","Nota") 
Alumno1.mostrar()
if Alumno1.noti > 7:
    print("Aprobaste")
else:
    print("No aprobaste")