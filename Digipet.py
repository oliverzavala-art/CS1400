"""INICIO"""

"""Crear una clase DigiPet"""

class DigiPet:
    def __init__(self, nombre):
        self.nombre = nombre
        self.felicidad = 100
        self.comida = 100
        self.salud = 100
        self.edad = 0
        self.vivo = True

    def alimentar(self):
        """Aumentar la comida hasta un máximo de 100."""
        print(f"\nLe das comida a {self.nombre}.")
        self.comida = min(self.comida + 20, 100)

"""
#Método jugar:
    aumentar felicidad
    disminuir comida"""
def jugar(self):
        print(f"\nJuegas con {self.nombre}.")
        self.felicidad = min(self.felicidad + 15, 100)
        self.comida -= 10
"""Método pasear:
    aumentar salud
    disminuir comida"""
def pasear(self):
        print(f"\nSales a pasear con {self.nombre}.")
        self.salud = min(self.salud + 10, 100)
        self.comida -= 5
"""Método pasar_tiempo:
    aumentar edad
    disminuir felicidad
    disminuir comida
    disminuir salud"""

def pasar_tiempo(self):
        self.edad += 1
        self.comida -= 5
        self.felicidad -= 3
        self.salud -= 2

"""Método verificar_estado:
    verificar si la mascota está viva
    mostrar mensaje de muerte si es necesario"""

def verificar_estado(self):
        if self.comida <= 0:
            print(f"\n{self.nombre} murió de hambre.")
            self.vivo = False
        elif self.felicidad <= 0:
         print(f"\n{self.nombre} murió de soledad.")
         self.vivo = False

        elif self.salud <= 0:
         print(f"\n{self.nombre} murió por enfermedad.")
        self.vivo = False

#si comida <= 0
        #mascota muere de hambre

   # si felicidad <= 0
        #mascota muere de soledad

    # si salud <= 0
        #mascota muere por enfermedad
        def mostrar_estado(self):
         print("\n" + "=" * 40)
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Felicidad: {self.felicidad}")
        print(f"Comida: {self.comida}")
        print(f"Salud: {self.salud}")
        print("=" * 40)


"""Mientras la mascota esté viva:

    mostrar menú:
        1. Jugar
        2. Alimentar
        3. Pasear
        4. Salir """
 #Programa principal
nombre = input("¿Cómo se llama tu DigiPet? ")

mascota = DigiPet(nombre)
while mascota.vivo:
    mascota.mostrar_estado()

    print("\n1. Jugar")
    print("2. Alimentar")
    print("3. Pasear")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mascota.jugar()
    elif opcion == "2":
        mascota.alimentar()
    elif opcion == "3":
        mascota.pasear()
    elif opcion == "4":
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida.")

    mascota.pasar_tiempo()

    mascota.verificar_estado()

"""FIN
"""