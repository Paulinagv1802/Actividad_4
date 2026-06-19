import math


class CalculosNumericos:

    @staticmethod
    def calcularLogaritmoNeperiano(valor):
        try:
            # Se verifica que el valor sea positivo
            if valor < 0:
                raise ArithmeticError("El valor debe ser un número positivo")

            # Se calcula el logaritmo neperiano
            resultado = math.log(valor)

            # Se imprime el resultado obtenido
            print("Resultado =", resultado)

        except ArithmeticError:
            # Se informa que el valor debe ser positivo
            print("El valor debe ser un número positivo para calcular el logaritmo")

        except ValueError:
            # Se informa que el valor debe ser numérico
            print("El valor debe ser numérico para calcular el logaritmo")

    @staticmethod
    def calcularRaizCuadrada(valor):
        try:
            # Se verifica que el valor sea positivo
            if valor < 0:
                raise ArithmeticError("El valor debe ser un número positivo")

            # Se calcula la raíz cuadrada
            resultado = math.sqrt(valor)

            # Se imprime el resultado obtenido
            print("Resultado =", resultado)

        except ArithmeticError:
            # Se informa que el valor debe ser positivo
            print("El valor debe ser un número positivo para calcular la raíz cuadrada")

        except ValueError:
            # Se informa que el valor debe ser numérico
            print("El valor debe ser numérico para calcular la raíz cuadrada")


if __name__ == "__main__":

    print("Valor numérico = ", end="")

    try:
        # Se lee el valor ingresado
        valor = float(input())

        # Se calcula el logaritmo neperiano
        CalculosNumericos.calcularLogaritmoNeperiano(valor)

        # Se calcula la raíz cuadrada
        CalculosNumericos.calcularRaizCuadrada(valor)

    except ValueError:
        # Se informa que el valor ingresado no es numérico
        print("El valor debe ser numérico.")
