import os

class LeerArchivo:

    @staticmethod
    def main():
        """
        Método principal que lee un archivo de texto y muestra su contenido
        en pantalla.
        """

        nombre_archivo = "C:/Users/USUARIO/Desktop/Computador/UNAL/POO 2026 - 1s/Actividad 4/prueba.txt"
        
        try:
            
            with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
               
                for linea in archivo:
                    
                    print(linea.rstrip('\n'))
                    
        except FileNotFoundError:
            print("El archivo especificado no fue encontrado.")
        except IOError:
            print("No se pudo leer el archivo.")


if __name__ == "__main__":
    LeerArchivo.main()