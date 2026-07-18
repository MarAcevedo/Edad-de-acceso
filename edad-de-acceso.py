# Ingresar la edad del usuario: 

edad_Usuario = int(input("Porfavor ingrese su edad: "))

# Verificar si la edad ingresada cumple con el requisito de entrar al baile 

if edad_Usuario>= 18:
    permitido = True
else:
     permitido = False 

# Mostrar al usuario si puede ingresar o no el baile 

if permitido == True:
    print("Ustede puede ingresar")
else:
    print("Usted no tiene la edad suficiente para ingresar")
