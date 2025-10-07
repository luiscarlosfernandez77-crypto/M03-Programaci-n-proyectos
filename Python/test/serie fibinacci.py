#-- serie fibcachi que se aplica hasta que sea mas grande que 200

valo1=0
valo2=1
resultado=0
print("0 , 1 ,",end=" ")
while(resultado<200):
    resultado=valo1+valo2
    valo1=valo2
    valo2=resultado
    print(resultado,",",end=" ")