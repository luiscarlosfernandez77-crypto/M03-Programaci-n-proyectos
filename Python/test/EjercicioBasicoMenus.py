# Creamos las variables necesarias, se podria hacer solo con title usando title=title[:-1] en lugar de
# crear las 3 variables ele1, ele2 y ele3 y haber hecho el programa mas sencillo y sin estar ligados tener que
# alargar el programa segun los if necesaros haceindo un bucle que incremente y decresca solo
title="Menu0"
cuerpo="\n1){}\n2){}\n3){}"
mensaje3="Exit"
ele1=0
ele2=0
ele3=0
# Esro seria la condicional para mantenernos en el while y la comprobacion si es letra o numero dentro del rango de 1-3 incluidos los 2
continuar=True
notnumber=True
contador=0
# Primer print basico, usando el title=title[:-1] se podria meter dentro del while sin problemas y asi ahorranos muchos prints
print("{}".center(25, "*").format(title), cuerpo.format(title + "1", title + "2", mensaje3))
# While de todo el programa
while continuar:
    notnumber = True
    contador += 1
    # While de la comprobacion de si es un numero y esta dentro de los rangos 1-3 ambos incluidos
    while notnumber:
        eleccion = (input("->Opcion: "))
        if not eleccion.isdigit():
            print("Introduce un numero del 1-3")
        elif int(eleccion)<=3 and int(eleccion)>0:
            notnumber = False
        else:
            print("Introduce un numero del 1-3")
    #Comprobantes segun la eleccion del usuario para entrar en los menus y submenus
    if contador==1:
        if int(eleccion)!=3:
            # Guardamos la eleccion para poder printarla junto al formato usado sustituyendo los {} con .format uniendo el title con la eleccion actual, se usa igual con el contado en 2 y 3
            ele1=eleccion
            print("{}".center(25, "*").format(title+ele1), cuerpo.format(title+ele1+"1", title+ele1+"2", "Back"))
        else:
            # En caso de estar en el menu 0 terminamos el programaa
            continuar=False
            print("Adios")
    if contador==2:
        if int(eleccion) != 3:
            ele2=eleccion
            print("{}".center(25, "*").format(title + ele1+ele2), cuerpo.format(title + ele1+ele2 + "1", title + ele1+ele2 + "2", "Back"))
        else:
            # Aqui como en contador es 3 se resta 2 para volver al paso anterior printando el title anterior
            contador-=2
            print("{}".center(25, "*").format(title), cuerpo.format(title + "1", title + "2", "Exit"))
    if contador==3:
        if int(eleccion) != 3:
            #Una vez llegos a este punto guardamos el ultimo parametro para decir en que menu nos hemos quedado
            ele3=eleccion
            print("Has elejido el {}".format(title+ele1+ele2+ele3))
            contador-=1
            print("{}".center(25, "*").format(title + ele1 + ele2),cuerpo.format(title + ele1 + ele2 + "1", title + ele1 + ele2 + "2", "Back"))
        else:
            contador-=2
            print("{}".center(25, "*").format(title+ele1), cuerpo.format(title+ele1 + "1", title+ele1 + "2", "Back"))
