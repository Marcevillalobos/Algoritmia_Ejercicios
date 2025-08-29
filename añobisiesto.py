#Nombre: Saber si un año es bisiesto o no 

#Entradas: 
# Años 

#Salidas:
# Año bisiesto o no bisiesto

#Procesos: Ingresa un año e identificar si es año bisiesto o año no bisiesto 
 
año =int(input("ingrese un año"))
if (año % 4 == 0 and año % 100 !=0) or ( año % 400 == 0):
    print("el año es bisiesto")
else:
    print("el año no es bisiesto")