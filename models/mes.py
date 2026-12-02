class miMes:
    def __init__(self,nombreMes):
        self.nombre = nombreMes
        self.tmpMaxima = 0
        self.tmpMinima = 0

    def __str__(self):
        return f"{self.nombre} {self.tmpMaxima} {self.tmpMinima}"

    def calcularTemperaturaMedia(self):
        media = (self.tmpMaxima + self.tmpMinima) / 2
        return media