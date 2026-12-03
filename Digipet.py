INICIO

"""Crear una clase DigiPet"""

#Atributos:
    felicidad = 100
    comida = 100
    salud = 100
    edad = 0
    vivo = True

"""Método alimentar:
    aumentar comida
    limitar a máximo 100

Método jugar:
    aumentar felicidad
    disminuir comida

Método pasear:
    aumentar salud
    disminuir comida

Método pasar_tiempo:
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

FIN"""