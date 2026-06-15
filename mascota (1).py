# Programación Orientada a Objetos - Clase Mascota
# Nombre del estudiante:Madeline Yanina Chila 

class Mascota:
    """Clase que representa una mascota con atributos y métodos"""
    
    def __init__(self, nombre, especie, edad):
        """Constructor de la clase Mascota"""
        self.nombre = nombre      # Atributo
        self.especie = especie    # Atributo
        self.edad = edad          # Atributo
    
    def mostrar_informacion(self):
        """Método para mostrar la información de la mascota"""
        print(f"\n=== Información de {self.nombre} ===")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
    
    def hacer_sonido(self):
        """Método para simular el sonido de la mascota"""
        if self.especie.lower() == "perro":
            print(f"{self.nombre} dice: ¡Guau Guau!")
        elif self.especie.lower() == "gato":
            print(f"{self.nombre} dice: ¡Miau Miau!")
        else:
            print(f"{self.nombre} hace un sonido característico.")