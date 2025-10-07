

# Desenvolupa un algorisme que permeti llegir un valor qualsevol des del teclat i escriure per pantalla si es parell o senar

print("Calculo del senar de un valor")
valor=int(input("Introduce el valor para calcular su senar: "))
if (valor%2==0):
    print("El valor "+str(valor)+" es par")
else:
    print("El valor " + str(valor) + " es impar")