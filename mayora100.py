#ENTRADAS: 
#NUMERO: VERIFICAR SI EL NÚMERO ES MAYOR A 100, MENOR A -100 O ESTÁ ENTRE -100 Y 100

#SALIDAS:
#NUMERO VERIFICADO: INDICAR SI EL NÚMERO ES MAYOR A 100, MENOR A - 100 O ESTÁ ENTRE -100 Y 100

#PROCESO: PEDIR UN NÚMERO Y VERIFICAR SI ES MAYOR A 100, MENOR A -100 O ESTÁ ENTRE -100 Y 100

# VERIFICAR SI UN NÚMERO ES MAYOR A 100, MENOR A -100 O ESTÁ ENTRE -100 Y 100
numero = float(input("Introduce un número: "))

if numero > 100:
    print("El número es mayor a 100.")
elif numero < -100:
    print("El número es menor a -100.")
else:
    print("El número está entre -100 y 100.")