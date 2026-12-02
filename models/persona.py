class Persona:
    
    def __init__(self, nombre, ape, anyo, pais):
        
        self.nombre = nombre
        self.apellidos = ape
        self.anyoNacimiento = anyo
        self.pais = pais
    
    
    def getNombreCompleto(self):
        return self.nombre + " " + self.apellidos
    
    def getEdad(self):
        return 2026 - self.anyoNacimiento

