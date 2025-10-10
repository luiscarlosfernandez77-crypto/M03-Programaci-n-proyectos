import random
# Datos JUgador
jugador1="Jugador 1"
jugador2="Jugador 2"
dado1J1=0
dado2J1=0
dado1J2=0
dado2J2=0
sumdadoJ1=0
sumdadoJ2=0


print("Vamos a tirar los dados de 2 Jugadores y sacar el mas grande")
dado1J1=random.randint(1,7)
dado2J1=random.randint(1,7)
dado1J2=random.randint(1,7)
dado2J2=random.randint(1,7)
print(f"El {jugador1} ha sacador {dado1J1} Y {dado2J1}")
print(f"El {jugador2} ha sacador {dado1J2} Y {dado2J2}")
sumdadoJ1=dado1J1+dado2J1
sumdadoJ2=dado1J2+dado2J2
if sumdadoJ1>sumdadoJ2:
    print(f"El {jugador1} ha sacado los numeros mas grandes")
else:
    print(f"El {jugador2} ha sacado los numeros mas grandes")