# Nombre: Verificar si una persona puede votar en colombia

#Entradas: 
# Edad: Ingrese su edad para ver si puede votar 
#Nacionalidad: Ingrese su nacionalidad para ver si puede votar en Colombia  

#Salidas: 
# Si puede votar o no puede votar en Colombia

#Procesos: Identificar si la persona puede o no puede votar en Colombia 

edad = int(input("ingrese su edad"))
nacionalidad = input("ingrese su nacionalidad")

if edad >= 18 and nacionalidad.lower () == "colombiana":
   print ("puede votar")
else:
   print ("no puede votar")