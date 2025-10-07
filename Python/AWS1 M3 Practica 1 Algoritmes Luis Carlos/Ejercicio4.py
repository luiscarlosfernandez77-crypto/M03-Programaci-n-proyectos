

# Desenvolupa un algorisme que pregunti la nota a l’usuari i informi si ha
# aprovat a no. En cas d’estar aprovat indicarà quina qualificació ha tingut:
# bé( nota major que 5 i menor que 6.5), un notable ( nota major o igual que
# 6.5 i menor que 8.5 o un excel∙lent (nota major o igual que 8.5 i menor o
# igual que 10).
print("Mostrar tu nota")
nota=float(input("Escribe nota: "))

if(nota>=5):
    if(nota>=6.5):
        if(nota>=8.5):
            print("Aprobado con nota " + str(nota) + " Exelente")
        else:
            print("Aprobado con nota " + str(nota) + " Notable")
    else:
        print("Aprobado con nota "+str(nota)+" Bien")
else:
    print("Tu nota "+str(nota)+" es suspendido")