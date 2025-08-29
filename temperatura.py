#NOMBRE: PROGRAMA PARA VERIFICAR  SI LA TEMPERATURA ES ADECUADA PARA CONGELACIÓN

#ENTRADAS: temperatura 

#SALIDAS:
#TEMPERATURA ADECUADA: INDICAR SI LA TEMPERATURA ES ADECUADA PARA LA CONGELACIÓN

#PROCESO: PEDIR LA TEMPERATURA Y  SI ES ADECUADA PARA LA CONGELACIÓN

temperatura = float(input("Ingrese la temperatura en °C: "))

if temperatura <= 0:
    print("La temperatura es adecuada para la congelación.")
else:
    print("La temperatura NO es adecuada para la congelación.")