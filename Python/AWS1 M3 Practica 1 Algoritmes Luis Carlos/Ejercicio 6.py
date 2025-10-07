

# Una fruiteria ofereix pomes amb descompte segons la següent taula:
# NUM. DE KILOS COMPRATS % DESCOMPTE
# 0 – 2 0%
# 2.01 – 5 10%
# 5.01 – 10 15%
# 10.01 en endavant 20%
# Escriure un algoritme que determini quant pagarà una persona que compri
# pomes es aquesta fruiteria.

print("Calcularemos el precio aplicando descuento segun el kilo de la compra")
kilo=int(input("Intordusca cuantos kilos compra: "))
precio=7
if(kilo>2):
    if (kilo>5):
        if (kilo > 10):
            resultado = kilo * (precio - precio * 0.2)
            print("Con", kilo, "pagas", resultado)
        else:
            resultado = kilo * (precio - precio * 0.15)
            print("Con", kilo, "pagas", resultado)
    else:
        resultado=kilo*(precio-precio*0.1)
        print("Con",kilo,"pagas",resultado)
else:
    print("Con",kilo,"kilos no se aplica descuento pagas",kilo*precio)