# Nombre: Saber si un usuario puede ingresar 

# Entradas: 
# Ingrese la contraseña del usuario 

#Salidas:
# usuario correcto concecido, usuario incorrecto denegado.

#Proceso: Ingrese su nombre de usuario para ver si es concedido o denegado 

usuario = input("ingrese su nombre de usuario")
if usuario == "admin":
    print ("acceso concedido")
else:
    print ("acesso denegado")
