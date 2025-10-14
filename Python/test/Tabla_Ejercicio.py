# Concecionaio motos suzuki y honda,
# Crear un programa que reciba del usuario cada compra
# compras tiene 3 variables, nombre modelo, marca, precio
# Menu 1) Itroducir compra suzuji,  2) introduce una compra Honda, 3) visualiza compras 4) salir
# Visualizar ha de mostrar nombre del modelo, precio suzuki, precio honda

nombreSuzuki=""
nombreHonda=""
precioSusyki=0
precioHonda=0
marcaHonda="Honda"
marcaSusuki="Susuki"

eleccion=0
totalGasto=0
contPrograma=True
menu="*"*35+"\n"+"Menu de compras".center(35)+"\n"+"*"*35+"\n1) Introducir compras suzuki\n2) Intorducir una compra Honda\n3) Visualizar compras\n4) Salir"
cabecera="*"*100+"\n"+"Compras totales".center(100)+"\n"+"*"*100+"\n"+"Nombre del vehiculo".ljust(40)+"Precio Suzuki".ljust(40)+"Precio Honda"+"\n"+"*"*100+"\n"
cuerpo=""
while contPrograma:
    print(menu)
    eleccion=int(input("Introduce eleccion: "))
    if eleccion==4:
        contPrograma = False
    elif eleccion==3:
        if cuerpo!="":
            final="*"*100+"\n"+"Precio total de gastos: ".ljust(75)+f"{totalGasto}€"
            print(cabecera+cuerpo+final)
        else:
            print("No se puede mostrar la tabla vacia")
    elif eleccion==2:
        nombreHonda = input("Introduce el nomre del vehiculo: ")
        precioHonda = float(input("Introduce el precio del vehiculo: "))
        totalGasto+=precioHonda
        cuerpo = cuerpo + nombreHonda.ljust(83)+str(precioHonda)+"€\n"
    elif eleccion==1:
        nombreSuzuki = input("Introduce el nomre del vehiculo: ")
        precioSusyki = float(input("Introduce el precio del vehiculo: "))
        totalGasto+=precioSusyki
        cuerpo = cuerpo + nombreSuzuki.ljust(43)+str(precioSusyki)+"€\n"