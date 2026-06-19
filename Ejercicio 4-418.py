class Programador:

    def __init__(self, nombre, apellidos):
        # Se asigna el nombre del programador
        self.nombre = nombre

        # Se asignan los apellidos del programador
        self.apellidos = apellidos

class EquipoMaratonProgramacion:

    def __init__(self, nombreEquipo, universidad, lenguajeProgramacion):
        # Se asigna el nombre del equipo
        self.nombreEquipo = nombreEquipo

        # Se asigna la universidad del equipo
        self.universidad = universidad

        # Se asigna el lenguaje de programación
        self.lenguajeProgramacion = lenguajeProgramacion

        # Se inicializa el tamaño del equipo
        self.tamanoEquipo = 0

        # Se crea la lista de programadores
        self.programadores = []

    def estaLleno(self):
        # Se verifica si el equipo alcanzó el tamaño máximo
        return self.tamanoEquipo == 3

    def anadir(self, programador):
        # Se verifica si el equipo está completo
        if self.estaLleno():
            raise Exception(
                "El equipo está completo. No se pudo agregar programador."
            )

        # Se agrega el programador al equipo
        self.programadores.append(programador)

        # Se incrementa el tamaño del equipo
        self.tamanoEquipo += 1

    @staticmethod
    def validarCampo(campo):
        # Se verifica que el campo no contenga dígitos
        for caracter in campo:
            if caracter.isdigit():
                raise Exception("El nombre no puede tener dígitos.")

        # Se verifica la longitud del campo
        if len(campo) > 20:
            raise Exception(
                "La longitud no debe ser superior a 20 caracteres."
            )


if __name__ == "__main__":

    # Se solicita el nombre del equipo
    nombre = input("Nombre del equipo = ")

    # Se solicita la universidad
    universidad = input("Universidad = ")

    # Se solicita el lenguaje de programación
    lenguaje = input("Lenguaje de programación = ")

    # Se crea el equipo de programación
    equipo = EquipoMaratonProgramacion(
        nombre,
        universidad,
        lenguaje
    )

    print("Datos de los integrantes del equipo")

    for i in range(3):

        # Se solicita el nombre del integrante
        nombreProgramador = input("Nombre del integrante = ")

        # Se valida el nombre ingresado
        EquipoMaratonProgramacion.validarCampo(nombreProgramador)

        # Se solicitan los apellidos del integrante
        apellidosProgramador = input("Apellidos del integrante = ")

        # Se validan los apellidos ingresados
        EquipoMaratonProgramacion.validarCampo(apellidosProgramador)

        # Se crea un objeto de tipo Programador
        programador = Programador(
            nombreProgramador,
            apellidosProgramador
        )

        # Se agrega el programador al equipo
        equipo.anadir(programador)



