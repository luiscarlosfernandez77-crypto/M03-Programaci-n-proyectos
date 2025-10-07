nombre=input("Introduce tu nombre: ")
edad=input("introduce tu edad: ")
dni=input("Introduce tu DNI: ")
telefon= input("Introduce tu telefono: ")
nombre2=input("Introduce tu nombre: ")
edad2=input("introduce tu edad: ")
dni2=input("Introduce tu DNI: ")
telefon2= input("Introduce tu telefono: ")
nombre3=input("Introduce tu nombre: ")
edad3=input("introduce tu edad: ")
dni3=input("Introduce tu DNI: ")
telefon3= input("Introduce tu telefono: ")

cabecera1 = "*" * 60 + "\n" + "Datos Cliente".center(60,"*") + "\n" + "*" * 60 + "\n" +\
           "Nombre".ljust(20)+"Edad".ljust(15)+"DNI".ljust(15)+"Teléfono".rjust(10)+"\n"+"*"*60+"\n"
cuerpo=nombre.ljust(20)+edad.ljust(12)+dni.ljust(15)+telefon.rjust(13)  +"\n"+\
       nombre2.ljust(20)+edad2.ljust(12)+dni2.ljust(15)+telefon2.rjust(13)+"\n"+\
       nombre3.ljust(20)+edad3.ljust(12)+dni3.ljust(15)+telefon3.rjust(13)

print(cabecera1+cuerpo)