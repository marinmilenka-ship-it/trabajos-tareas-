class Agenda:
    def __init__(self):
        self.contactos = []

    def añadir_contacto(self):
        nombre = input("Ingrese un nombre: ")
        telefono = input("Ingrese un telefono: ")
        email = input("Ingrese un email: ")
        self.contactos.append([nombre, telefono, email])
        print("Contacto agregado")

    def lista_contactos(self):
        if len(self.contactos) == 0:
            print("No hay contactos")
        else:
            for i in range(len(self.contactos)):
                print("Nombre:", self.contactos[i][0])
                print("Telefono:", self.contactos[i][1])
                print("Email:", self.contactos[i][2])
                
    def buscar_contacto(self):
        buscar = input("Ingrese nombre a buscar: ")
        encontrado = 0
        for i in range(len(self.contactos)):
            if self.contactos[i][0] == buscar:
                print("Nombre:", self.contactos[i][0])
                print("Telefono:", self.contactos[i][1])
                print("Email:", self.contactos[i][2])
                encontrado = 1

        if encontrado == 0:
            print("Contacto no encontrado")

    def editar_contacto(self):
        buscar = input("Ingrese nombre a editar: ")
        encontrado = 0

        for i in range(len(self.contactos)):
            if self.contactos[i][0] == buscar:
                self.contactos[i][0] = input("Nuevo nombre: ")
                self.contactos[i][1] = input("Nuevo telefono: ")
                self.contactos[i][2] = input("Nuevo email: ")
                print("Contacto actualizado")
                encontrado = 1

        if encontrado == 0:
            print("Contacto no encontrado")

    def menu(self):
        opcion = 0

        while opcion != 5:
            print("\n1. Añadir contacto")
            print("2. Lista de contactos")
            print("3. Buscar contacto")
            print("4. Editar contacto")
            print("5. Cerrar agenda")

            opcion = int(input("Ingrese opcion: "))

            if opcion == 1:
                self.añadir_contacto()
            elif opcion == 2:
                self.lista_contactos()
            elif opcion == 3:
                self.buscar_contacto()
            elif opcion == 4:
                self.editar_contacto()
            elif opcion == 5:
                print("Agenda cerrada")
            else:
                print("Opcion incorrecta")

Agenda1 = Agenda()
Agenda1.menu()