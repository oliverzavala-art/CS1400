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
    disminuir salud

Método verificar_estado:
    si comida <= 0
        mascota muere de hambre

    si felicidad <= 0
        mascota muere de soledad

    si salud <= 0
        mascota muere por enfermedad

Programa principal:

Crear objeto DigiPet

Mientras la mascota esté viva:
    mostrar estadísticas

    mostrar menú:
        1. Jugar
        2. Alimentar
        3. Pasear
        4. Salir

    pedir opción al usuario

    ejecutar acción elegida

    llamar pasar_tiempo()

    llamar verificar_estado()

FIN
"""