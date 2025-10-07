
cabecera1 = "*" * 56 + "\n" + "CARTA DEL RESTAURANTE".center(56) + "\n" + "*" * 56 + "\n" +\
           "Nombre".ljust(35) +"Plato".ljust(11) +"Precio".rjust(10) +"\n"
cuerpo1 = "Entrantes".ljust(35) + "Ensalada".ljust(11) + "8,50".rjust(10) + "\n" +\
         "Principales".ljust(35) +"Entrecot".ljust(11) +"23,35".rjust(10) +"\n" +\
         "Postres".ljust(35) +"Tarta".ljust(11) +"6,90".rjust(10) +"\n" +\
         "Bebidas".ljust(35) +"Vino".ljust(11) +"12,00".rjust(10) +"\n"
print(cabecera1 + cuerpo1)
#---------------------------------------

cabecera2 = "*" * 80 + "\n" + "RESERVAS - RESTAURANTE EL BUEN SABOR".center(80) + "\n" + "*" * 80 + "\n" +\
           "Nombre".ljust(20)+"Fecha".ljust(15)+"Hora".ljust(10)+"Personas".ljust(12)+"Mesa".ljust(10)+"Teléfono".rjust(13)+"\n"+"*"*80+"\n"
cuerpo2 = "María González".ljust(20)+"15/12/2024".ljust(15)+"14:30".ljust(15)+"4".ljust(7)+"A12".ljust(10)+"612345678".rjust(13)+"\n" +\
          "Juan Pérez".ljust(20)+"16/12/2024".ljust(15)+"21:00".ljust(15)+"2".ljust(7)+"B5".ljust(10)+"698765432".rjust(13)+"\n" +\
          "Ana Rodríguez".ljust(20)+"17/12/2024".ljust(15)+"13:15".ljust(15)+"6".ljust(7)+"C8".ljust(10)+"655443322".rjust(13)+"\n" +\
          "Carlos López".ljust(20)+"18/12/2024".ljust(15)+"20:45".ljust(15)+"8".ljust(7)+"D3".ljust(10)+"677889900".rjust(13)+"\n"
print(cabecera2+cuerpo2)
#------------------------------------------------
cabecera3="*" * 90 + "\n" + "PEDIDOS EN CURSO - COCINA".center(90) + "\n" + "*" * 90 + "\n" +\
           "Mesa".ljust(8)+"Pedido".ljust(25)+"Cant".ljust(6)+"Estado".ljust(15)+"Tiempo".ljust(12)+"Chef".ljust(15)+"Notas".rjust(9)+"\n"+"*"*90+"\n"
cuerpo3="A5".ljust(8)+"Entrecot".ljust(27)+"2".ljust(4)+"En Cocina".ljust(15)+"15 min".ljust(12)+"Chef Carlos".ljust(15)+"Poco hecho".rjust(9)+"\n"+\
        "B2".ljust(8)+"Paella Valenciana".ljust(27)+"4".ljust(4)+"Preparando".ljust(15)+"25 min".ljust(12)+"Chef Ana".ljust(15)+"Sin marisco".rjust(9)+"\n"+\
        "C8".ljust(8)+"Ensalada César".ljust(27)+"3".ljust(4)+"Listo".ljust(15)+"0 min".ljust(12)+"Chef Luis".ljust(15)+"Sin crutones".rjust(9)+"\n"+\
        "D1".ljust(8)+"Cocido Madrileño".ljust(27)+"6".ljust(4)+"Servido".ljust(15)+"-5 min".ljust(12)+"Chef Marta".ljust(15)+"Extra garbanzos".rjust(9)+"\n"
print(cabecera3+cuerpo3)
#---------------------------------------
cabecera4="*" * 95 + "\n" + "PLANTILLA DE EMPLEADOS".center(95) + "\n" + "*" * 95 + "\n" +\
           "ID".ljust(6)+"Nombre".ljust(20)+"Puesto".ljust(15)+"Turno".ljust(12)+"Salario".ljust(12)+"Antiguedad".ljust(20)+"Telefono".rjust(10)+"\n"+"*"*95+"\n"
cuerpo4="001".ljust(6)+"Ana García López".ljust(20)+"Camarera".ljust(15)+"Mañana".ljust(12)+"1.200€".ljust(12)+"2 años".ljust(20)+"611223344".rjust(10)+"\n"+\
        "002".ljust(6)+"Carlos Martín".ljust(20)+"Chef".ljust(15)+"Tarde".ljust(12)+"2.500€".ljust(12)+"5 años".ljust(20)+"622334455".rjust(10)+"\n"+\
        "003".ljust(6)+"Elena Ruiz".ljust(20)+"Gerente".ljust(15)+"Completo".ljust(12)+"3.800€".ljust(12)+"8 años".ljust(20)+"633445566".rjust(10)+"\n"+\
        "004".ljust(6)+"Miguel Ángel".ljust(20)+"Barman".ljust(15)+"Noche".ljust(12)+"1.500€".ljust(12)+"3 años".ljust(20)+"644556677".rjust(10)+"\n"+\
        "005".ljust(6)+"Sofía Hernández".ljust(20)+"Ayudante".ljust(15)+"Mañana".ljust(12)+"950€".ljust(12)+"1 años".ljust(20)+"655667788".rjust(10)+"\n"

print(cabecera4+cuerpo4)

#-----------------------------------------------------------------

cabecera5="*" * 100 + "\n" + "MENÚ SEMANAL - DEL 16 AL 22 DE DICIEMBRE".center(100) + "\n" + "*" * 100 + "\n" +\
           "Día".ljust(12)+"Primeros".ljust(25)+"Segundos".ljust(25)+"Postres".ljust(30)+"Precio".rjust(8)+"\n"+ "*" * 100 + "\n"
cuerpo5="Lunes".ljust(12)+"Sopa de Verduras".ljust(25)+"Pollo Asado".ljust(25)+"Fruta del Tiempo".ljust(30)+"18,50€".rjust(8)+"\n"+\
        "Martes".ljust(12)+"Ensalada Mixta".ljust(25)+"Merluza al Horno".ljust(25)+"Flan Casero".ljust(30)+"20,75€".rjust(8)+"\n"+\
        "Miercoles".ljust(12)+"Lentejas".ljust(25)+"Entrecot".ljust(25)+"Tarta de Queso".ljust(30)+"25,90€".rjust(8)+"\n"+\
        "Jueves".ljust(12)+"Crema de Calabacín".ljust(25)+"Pescado a la Plancha".ljust(25)+"Helado".ljust(30)+"19,80€".rjust(8)+"\n"+\
        "Viernes".ljust(12)+"Paella Valenciana".ljust(25)+"Mariscada".ljust(25)+"Brownie".ljust(30)+"32,50€".rjust(8)+"\n"+\
        "Sabado".ljust(12)+"Cocido Madrileño".ljust(25)+"Cordero Asado".ljust(25)+"Natillas".ljust(30)+"28,75€".rjust(8)+"\n"+\
        "Domingo".ljust(12)+"Menú Especial".ljust(25)+"Menú Especial".ljust(25)+"Menú Especial".ljust(30)+"35,00€".rjust(8)+"\n"
print(cabecera5+cuerpo5)


#-------------------------------------------------------------
cabecera6="*" * 75 + "\n" + "ESTADÍSTICAS DE VENTAS - DICIEMBRE".center(75) + "\n" + "*" * 75 + "\n" +\
           "Producto".ljust(20)+"Unidades".ljust(10)+"Ingresos".ljust(15)+"Tendencia".ljust(19)+"Crecimiento".rjust(11)+"\n"+ "*" * 75 + "\n"
cuerpo6="Entrecot".ljust(20)+"156".rjust(5).ljust(10)+"3.654,60€".ljust(15)+"Ascendente".ljust(19)+"+15%".rjust(11)+"\n"+\
        "Paella Valenciana".ljust(20)+"89".rjust(5).ljust(10)+"1.687,55€".ljust(15)+"Estable".ljust(19)+"+2%".rjust(11)+"\n"+\
        "Ensalada César".ljust(20)+"203".rjust(5).ljust(10)+"1.727,50€".ljust(15)+"Ascendente".ljust(19)+"+22%".rjust(11)+"\n"+\
        "Cocido Madrileño".ljust(20)+"67".rjust(5).ljust(10)+"971,50€".ljust(15)+"Descendente".ljust(19)+"-8%".rjust(11)+"\n"+\
        "Tarta de Queso".ljust(20)+"178".rjust(5).ljust(10)+"1.237,10€".ljust(15)+"Ascendente".ljust(19)+"+18%".rjust(11)+"\n"
print(cabecera6+cuerpo6)