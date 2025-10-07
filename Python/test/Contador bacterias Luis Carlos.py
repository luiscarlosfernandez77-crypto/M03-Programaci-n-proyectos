conts=1
b1=1000
b2=500
ca=1000000
while (b1>0 and ca>0) or (b2>0 and ca>0) or (b1>0 and b2>0):
    #cada segundo
    ca=ca*2

    print("\t=> Bacterias B1 = {}, Bacterias B2 = {}, Celulas = {}".format(b1,b2,ca))
    # Cada 2 Segundos
    if conts%2==0:
        if ca>b1*3:
            ca=ca-b1*3
        else:
            b1=(ca//3)
            ca=ca%3
        b1 = b1 * 2
    if conts%3==0:
        if b2/2<b1:
            b1=b1-b2//2
        else:
            b2=b1*2
            b1=b1%2
        if ca>b1*2:
            ca=ca-b1*2
        else:
            b1=(ca//2)
            ca=ca%2
        b1*=2
        b2*=2
    if conts%4==0:
        b2 = b2 - (b1 // 3)
        b1 = b1 - (ca // 5)
    conts+=1

