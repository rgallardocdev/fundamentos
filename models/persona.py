class miPersona:
    def __init__(self, anyo):
        self.nombre = ""
        self.apellidos = ""
        self.anyonacimiento = anyo
        self.pais = ""
        self.__peso = 70

    def __str__(self):
        return f"{self.nombre} {self.getEdad()}"

    def __metodoPrivado(self):
        print("Soy un metodo privado")

    def getNombreCompleto(self, descripcion):
        self.__metodoPrivado()
        print(f"peso: {self.__peso}")
        return f"{self.nombre} {self.apellidos} {descripcion}"

    def getEdad(self):
        return 2026 - self.anyonacimiento

