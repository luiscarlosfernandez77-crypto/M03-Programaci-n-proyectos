# Tenemos que introducir un string en una situacion definida

nombres="calbert,miguel,oscar"
nombre="barbara"
variable=0
continuar=True
totalnombre=len(nombres)
while continuar:
    comparador=nombres[variable]
    if variable==0:
        if nombres[variable]>nombre[0]:
            nombres=nombres[:variable]+nombre+","+nombres[variable:]
            continuar=False
    elif comparador==",":
        if nombres[variable+1]>nombre[0]:
            nombres=nombres[:variable+1]+nombre+","+nombres[variable+1:]
            continuar=False
    elif variable==totalnombre-1:
        nombres=nombres+f",{nombre}"
        continuar = False
    variable+=1
print(nombres)
