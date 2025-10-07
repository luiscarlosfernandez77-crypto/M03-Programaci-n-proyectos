categoria1= input("Intorduce la categoria: ")
plato1= input("Introduce el plato: ")
precio1=input("Introduce el precio: ")
categoria2= input("Intorduce la categoria: ")
plato2= input("Introduce el precio: ")
precio2=input("Introduce el precio: ")
categoria3= input("Intorduce la categoria: ")
plato3= input("Introduce el precio: ")
precio3=input("Introduce el precio: ")

variable=True
cabecera1 = "*" * 40 + "\n" + "CARTA DEL RESTAURANTE".center(40) + "\n" + "*" * 40 + "\n" +\
           "Nombre".ljust(20) +"Plato".ljust(10) +"Precio".rjust(10) +"\n"+"*" * 40 + "\n"
cuerpo=categoria1.ljust(20)+plato1.ljust(10)+precio1.rjust(10)+"\n"+\
       categoria2.ljust(20)+plato2.ljust(10)+precio2.rjust(10)+"\n"+\
       categoria3.ljust(20)+plato3.ljust(10)+precio3.rjust(10)+"\n"
print(cabecera1+cuerpo)