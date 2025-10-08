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
#Juego cargando con opciones de entrenar(aumenta estadisticas eliminando enemigos random), enfrentarte al boss, ir a la tienda(comprar arma, escudo y salir), descansar(recuperar vida), ver estats y salir
while jugando:
    print("Elige una opcion\n1. Entrenar\n2. Enfrentarte al boss\n3. Ir a la tienda\n4. Descansar\n5. Ver estats\n6. Salir")
    notNumber=True
    while notNumber:
        opcion=input("Opcion: ")
        if not opcion.isdigit():
            print("Introduce un numero del 1-6")
        elif int(opcion) <= 6 and int(opcion) > 0:
            opcion=int(opcion)
            notNumber = False
        else:
            print("Introduce un numero del 1-6")
    if opcion==1:
        #Entrenar
        print("Has elegido entrenar")
        #Generar enemigo random
        enemyrand=random.randint(1,3)
        if enemyrand==1:
            nome="Goblin"
            vidae=50
            atke=15
            defe=5
        elif enemyrand==2:
            nome="Orco"
            vidae=80
            atke=20
            defe=10
        elif enemyrand==3:
            nome="Troll"
            vidae=100
            atke=25
            defe=15
        print("Te has encontrado un "+nome)
        #Combate con enemigo
        while vidae>0 and vidap>0:
            #Turno jugador
            daño_jugador=atkp-defe
            if daño_jugador<0:
                daño_jugador=0
            vidae-=daño_jugador
            print("Le has hecho "+str(daño_jugador)+" de daño al "+nome+". Vida restante del "+nome+": "+str(vidae))
            if vidae<=0:
                print("Has derrotado al "+nome)
                #Aumentar estadisticas jugador
                vidap+=10
                atkp+=5
                defp+=2
                print("Has mejorado tus estadisticas. Vida: "+str(vidap)+", Ataque: "+str(atkp)+", Defensa: "+str(defp))
                break
            #Turno enemigo
            daño_enemigo=atke-defp
            if daño_enemigo<0:
                daño_enemigo=0
            vidap-=daño_enemigo
            print("El "+nome+" te ha hecho "+str(daño_enemigo)+" de daño. Tu vida restante: "+str(vidap))
            if vidap<=0:
                print("Has sido derrotado por el "+nome+". Fin del juego.")
                jugando=False
                break