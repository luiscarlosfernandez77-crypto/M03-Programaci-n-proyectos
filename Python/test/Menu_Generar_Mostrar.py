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
notnumber=True

cabecera="Gastis Comunes".center(70,"*")+"\n"+\
         "Pagador".ljust(20)+"Concepto".ljust(20)+"Cantidad".rjust(5).ljust(10)+"Participante".ljust(20)+"\n"+"*"*70+"\n"

cuerpo=pagador.ljust(20)+concepto.ljust(20)+str(totalgasto).rjust(5).ljust(10)+participante+"\n"+"-"*70+"\n"
print(cabecera+cuerpo)
print("Total gastos".ljust(40) + str(totalgasto)+"\n")
while condicional:
    notnumber = True
    #Menu 1
    if eleccion!=1:
        print("MenuPrinceipal"+"\n"+"1) Nuevo gasto\n"+"2) Ver Gasto\n"+"3) Salir")
        # Comprobar que es digito numeroco entre 1-3
        while notnumber:
            eleccion = (input("->Opcion: "))
            if not eleccion.isdigit():
                print("Introduce un numero del 1-3")
            elif int(eleccion) <= 3 and int(eleccion) > 0:
                eleccion=int(eleccion)
                notnumber = False
            else:
                print("Introduce un numero del 1-3")
        # Aqui elejimos la opcion a tratar si elejimos 1 pasamos al Menu 2
        if eleccion==2:
            print(cabecera+cuerpo)
            print("Total gastos".ljust(40) + str(totalgasto)+"\n")
        elif eleccion==3:
            condicional=False
            print("Adios")
    # Menu 2
    while eleccion==1 :
        notnumber = True
        print("Nuevo gasto\n1) Concepto\n2) Pagador\n3) Cantidad\n4) Participantes\n5) Save\n6) Go back\n")
        #Comprobar que es digito numeroco entre 1-6
        while notnumber:
            eleccion2 = (input("->Opcion: "))
            if not eleccion2.isdigit():
                print("Introduce un numero del 1-6")
            elif int(eleccion2) <= 6 and int(eleccion2) > 0:
                eleccion2=int(eleccion2)
                notnumber = False
            else:
                print("Introduce un numero del 1-6")
        # Aqui elegimos la opcion a tratar
        if eleccion2==1:
            concepto=input("Introduce el concepto: ")
        elif eleccion2 == 2:
            pagador=input("Introduce el pagador: ")
        elif eleccion2 == 3:
            cantidad=float(input("Introduce el gasto en numeros: "))
            totalgasto=totalgasto+cantidad
        elif eleccion2 == 4:
            if participante!="":
                participante=participante+"\n".ljust(51)
            participante=participante+input("Introduce un particiante: ")
        elif eleccion2 == 5:
            # Guardamos los datos y los vaciamos para no dar confrictos
            nuevocuepro=pagador.ljust(20)+concepto.ljust(20)+str(cantidad).rjust(5).ljust(10)+participante
            print("Datos guardados, se añadira\n"+nuevocuepro)
            cuerpo=cuerpo+nuevocuepro+"\n"+"-"*70+"\n"
            cantidad = 0
            pagador = ""
            concepto = ""
            participante = ""
        elif eleccion2==6:
            eleccion=0