repeticion=int(input("Intorduce el cuantos platos queires añadir "))
cuerpo="*" * 40 + "\n" + "CARTA DEL RESTAURANTE".center(40) + "\n" + "*" * 40 + "\n" +\
           "Nombre".ljust(20) +"Plato".ljust(10) +"Precio".rjust(10) +"\n"+"*" * 40 + "\n"
while(repeticion>0):
    categoria1=input("Intorduce la categoria: ")
    plato1=input("Introduce el primer plato: ")
    precio1=input("Introduce el precio del plato: ")
    cuerpo+=categoria1.ljust(20)+plato1.ljust(10)+precio1.rjust(10)+"\n"
    repeticion=repeticion-1
print(cuerpo)