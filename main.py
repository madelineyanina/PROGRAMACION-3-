# Programación Orientada a Objetos - Archivo Principal
# Nombre del estudiante: Madeline Yanina Chila 

from mascota import Mascota

def main():
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")
    
    # Crear al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "perro", 5)
    mascota2 = Mascota("Luna", "gato", 3)
    mascota3 = Mascota("Toby", "conejo", 2)  # Ejemplo adicional
    
    # Usar los métodos de cada objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    
    mascota3.mostrar_informacion()
    mascota3.hacer_sonido()
    
    print("\n¡Gestión de mascotas completada con Programación Orientada a Objetos!")

if __name__ == "__main__":
    main()