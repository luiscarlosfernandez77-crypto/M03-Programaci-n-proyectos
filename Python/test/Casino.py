# - sacar numero de la baraja con 2 jugadores y que no se pueda sacar la misma carta el jugador 2 corazon>Pica>Trebol>Rombo
# - Falta quitar del random la carta que haya sacado el jugador 1
import random

jugador1="Jugador 1"
jugador2="Jugador 2"
simbolo1=0
numero1=0
simbolo2=0
numero2=0
simboloJ1=""
simboloJ2=""
numeroJ1=""
numeroJ2=""

def seleccionasimbolo(simbolo):
    if simbolo==1:
        return "Pica"
    elif simbolo==2:
        return "Corazon"
    elif simbolo==3:
        return "Diamante"
    elif simbolo==4:
        return "Trebol"

def seleccionarnumero(numero):
    if numero==1:
        return "1"
    elif numero==2:
        return "2"
    elif numero==3:
        return "3"
    elif numero==4:
        return "4"
    elif numero==5:
        return "5"
    elif numero==6:
        return "6"
    elif numero==7:
        return "7"
    elif numero==8:
        return "8"
    elif numero==9:
        return "9"
    elif numero==10:
        return "10"
    elif numero==11:
        return "J"
    elif numero==12:
        return "Q"
    elif numero==13:
        return "K"

print("Bienvenidos, Sacaremos 2 cartas con 2 jugadores y la mas grande gana")
simbolo1=random.randrange(1,5)
numero1=random.randrange(1,14)
simboloJ1=seleccionasimbolo(simbolo1)
numeroJ1=seleccionarnumero(numero1)
simbolo2=random.randrange(1,5)
numero2=random.randrange(1,14)
simboloJ2=seleccionasimbolo(simbolo2)
numeroJ2=seleccionarnumero(numero2)
print(f"El {jugador1} ha sacador {numeroJ1} de {simboloJ1}")
print(f"El {jugador2} ha sacador {numeroJ2} de {simboloJ2}")

if numero1>numero2:
    print(f"El {jugador1} ha ganado con {numeroJ1} de {simboloJ1}")
elif numero1==numero2:
    if simbolo1<simbolo2:
        print(f"El {jugador1} ha ganado con {numeroJ1} de {simboloJ1}")
    elif simbolo1==simbolo2:
        print("Empate")
    else:
        print(f"El {jugador2} ha ganado con {numeroJ2} de {simboloJ2}")
else:
    print(f"El {jugador2} ha ganado con {numeroJ2} de {simboloJ2}")