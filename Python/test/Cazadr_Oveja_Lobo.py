# dia 2, 3 lobos comen 1 obeja 3 lobos generan un bobo 1, si un lobo no encuentra un grup de mas de 2 lobos muere
#   Cazador viene al pueblo
# dia 3 2 cazadores matan un lobo, cada 2 lobo se come una oveja y nace un lobo, si no son pares se muere,
# dia 4 30 ovejas matan un lobo 10 lobos matan un cazador

ovejas=20
lobos=8
cazador=5
contador=1
while(lobos>0 and ovejas>0 and cazador>0):
    ovejas=ovejas+(ovejas//5)
    if contador%2==0:
        if lobos//3<ovejas:
            lobos=lobos-lobos%3
            ovejas = ovejas-lobos//3
            lobos=lobos+(lobos//3)
        else:
            lobos=ovejas*3
            lobos = lobos + (lobos // 3)
            ovejas=0
        cazador+=1
    if contador%3==0:
        if cazador//2>lobos:
            lobos=0
        else:
            lobos=lobos-cazador//2
        if lobos//2<ovejas:
            lobos=lobos-lobos%2
            ovejas = ovejas-lobos//2
            lobos=lobos+(lobos//2)
        else:
            lobos=ovejas*2
            lobos = lobos + (lobos // 2)
            ovejas=0
    if contador%4==0 and lobos!=0:
        lobos=lobos-(ovejas//30)
        cazador=cazador-(lobos//10)
    contador+=1
print("Ovejas=",ovejas,"Caadores=",cazador,"Lobos=",lobos)