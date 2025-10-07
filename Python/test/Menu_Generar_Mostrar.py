# 1- nuevo gatso
# 2- ver gastos
# 3- salir
totalgasto=59.34
cantidad=0
pagador="Raul"
concepto="compras varias"
participante="Teresa"+"\n".ljust(51)+"Raul"
condicional=True
eleccion=0
eleccion2=0

cabecera="Gastis Comunes".center(70,"*")+"\n"+\
         "Pagador".ljust(20)+"Concepto".ljust(20)+"Cantidad".rjust(5).ljust(10)+"Participante".ljust(20)+"\n"+"*"*70+"\n"

cuerpo=pagador.ljust(20)+concepto.ljust(20)+str(totalgasto).rjust(5).ljust(10)+participante+"\n"+"-"*70+"\n"
print(cabecera+cuerpo)
while condicional:
    if eleccion!=1:
        print("MenuPrinceipal"+"\n"+"1) Nuevo gasto\n"+"2) Ver Gasto\n"+"3) Salir")
        eleccion=int(input("Opcion: "))
        if eleccion==2:
            print(cabecera+cuerpo)
            print("Total gastos".ljust(40) + str(totalgasto)+"\n")
        elif eleccion==3:
            condicional=False
            print("Adios")
    while eleccion==1 :
        print("Nuevo gasto\n1) Concepto\n2) Pagador\n3) Cantidad\n4) Participantes\n5) Save\n6) Go back\n")
        eleccion2=int(input("Opcion: "))
        if eleccion2==1:
            concepto=input("Introduce el concepto: ")
        elif eleccion2 == 2:
            pagador=input("Introduce el pagador: ")
        elif eleccion2 == 3:
            cantidad=float(input("Introduce el gasto en numeros: "))
            totalgasto=totalgasto+cantidad
        elif eleccion2 == 4:
            participante=input("Introduce un particiante: ")
        elif eleccion2 == 5:
            nuevocuepro=pagador.ljust(20)+concepto.ljust(20)+str(cantidad).rjust(5).ljust(10)+participante
            cuerpo=cuerpo+nuevocuepro+"\n"+"-"*70+"\n"
        elif eleccion2==6:
            eleccion=0