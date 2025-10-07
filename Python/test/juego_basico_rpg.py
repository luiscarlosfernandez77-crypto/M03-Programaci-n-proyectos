#Menu donde elijas el personaje nombre, tipo de heroe(gerrero,magompaladin)
#Menu dia: Entrenar a enemigos reales, enfrentarde al boss, tienda, descansar, ver estats y salir
#en dascanso recueras vida, tienda tendra menu de comprar arma, escudo y salir
import random
#Jugador------------------------
nomp=""
vidap=0
atkp=0
defp=0
#Enemigo------------------------
nome=""
vidae=0
atke=0
defe=0
#Boss---------------------------
nomb=""
vidab=0
atkb=0
defb=0
#Variables extras-------------------
jugando=True
notNumber=True

while not Jugando:
    print("Bienvenido, elige tu nombre")
    nomp=input("Nombre: ")
    while notNumber:
        print("Elige tu clase\n1. Paladin\n2. Mago\n3. Gerrero")
        clase=input("Clase: ")
        if not clase.isdigit():
                print("Introduce un numero del 1-3")
        elif int(clase) <= 3 and int(clase) > 0:
            clase=int(clase)
            notnumber = False
        else:
            print("Introduce un numero del 1-3")
    if clase==1:
        vidap=150
        atkp=20
        defp=15
    elif clase==2:
        vidap=100
        atkp=30
        defp=5
    elif clase==3:
        vidap=120
        atkp=25
        defp=10
    