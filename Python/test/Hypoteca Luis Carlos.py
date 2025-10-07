tasa= int(input("Introduce valor tasa del piso: "))
Iprestamo=int(input("Coste del prestamo: "))
Ianual=int(input("Ingreso familia: "))
Any=int(input("Introduce los años"))

coste=tasa*0.8

if Iprestamo<=coste:
    Imensual=Iprestamo*2/(Any*12)
    Imp50=Ianual*0.5/12
    if(Imensual<=Imp50):
        print("Teienes el restamo, has de pagar al mes "+Imensual)
    else:
        print("No hay ipoteca.")
else:
    print("No hay ipoteca.")