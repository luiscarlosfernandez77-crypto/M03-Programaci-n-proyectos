

# Crea un algoritme per a obtenir el grau d’eficiència d’un operari d’una
# fàbrica de cargols, d’acord a les següents condicions , que se l’imposa per
# a un període de proba:
#  Menys de 200 cargols defectuosos.
#  Més de 10000 cargols produïts.
# El grau d’eficiència es determina de la següent manera:
#  Si no compleix cap condició, grau 5.
#  Si només compleix primera condició, grau 6.
#  Si només compleix la segona condició, grau 7.
#  Si compleix les dos condicions, grau 8

print("Calcularemos el grado de eficiencia de la Fabrica")
cdefec=float(input("Introduce los tornillos defectuosos: "))
cprodu=float(input("Introduce los tronillos producidos: "))
if(cdefec<200 or cprodu>1000):
    if not(cdefec<200 and cprodu<1000):
        if not(cdefec>200 and cprodu>1000):
            print("El grado es 8")
        else:
            print("El grado es 7")
    else:
        print("El grado es 6")
else:
    print("El grado es 5")