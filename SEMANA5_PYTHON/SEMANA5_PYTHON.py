

def ejer1():

    edad = int(input("Ingrese su edad: "))

    if(edad >= 18):

        print("Puede votar")

    else:

        print("No puede votar")

    if(edad >= 25):

        print("Puede ser candidato")

    else:

        print("No puede ser candidato")



def ejer2():

    lado1 = int(input("Ingrese lado 1: "))
    lado2 = int(input("Ingrese lado 2: "))
    lado3 = int(input("Ingrese lado 3: "))

    if lado1 == lado2 == lado3:
        print("EQUILATERO")

    elif lado1 == lado2 or lado2 == lado3:
        print("ISOSCELES")

    else:
        print("ESCALENO")

            
ejer2()