import random

name = "juan" #str text
# print(type(name))

age = 24 #int number
# print(type(age))

nombre = "Juan"
precio = 15.5
activo = True

print(isinstance(nombre, str))   # True
print(isinstance(precio, float)) # True
print(isinstance(activo, bool))  # True
print(isinstance(precio, int))   # False

student = True #bool boleano
# print(type(student))

learning = "python"

#operadores matematicos
a = 4 + 7 
b = 4 * 1
c = 4 / 5

#Many Values to Multiple Variables
x, y, z = "orange", "banana", "cherry"

#One Value to Multiple Variables
x = y = z = "orange"

# Unpack a Collection
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits

x = 1 # int
y = 2.8 # float
z = 1j # complex

# Presentación personal
name = "juan diego"
age = 25
city = "medellin"

print(f"Hola, soy {name}Tengo {age} años y vivo en {city}.")



# Factura de una compra
utiles = {
    "cuaderno": 4500,
    "lapiz": 1800
}

print("<==============================>\n")
print(utiles)
print("\n<==============================>\n")

cantidadLapiz = int(input("cuantos lapices quieres comprar: "))
cantidadCuaderno = int(input("cuantos cuadernos quieres comprar: "))

totalCuaderno = cantidadCuaderno * utiles["cuaderno"]
totalLapiz = cantidadLapiz * utiles["lapiz"]

print("\n======================================")
print("\tFactura de compra")
print("======================================\n")
print("---------------------------------------")
print(f"Cuadernos: {cantidadCuaderno}\nSubtotal cuadernos: ${totalCuaderno}")
print("---------------------------------------")
print(f"Lapiz: {cantidadLapiz}\nSubtotal lapiz: ${totalLapiz}")
print("---------------------------------------")
print(f"TOTAL: ${totalLapiz + totalCuaderno}")




# Salario semanal

salario = 65000
dia = salario
semana  = salario * 6
mes = semana * 5 - 120000 * 5
print(f"salario semanal: ${semana}\nDinero ganado en 4 semanas: ${semana*4}\nTotal de dinero si gastara $120.000 cada semana: {mes}")

# Analizador de nombres
name = "juan diego mesa"
print(name.upper())
print(name.lower())
print(name.split(" ")[0])
print(name.split(" ")[1])


# Mensaje secreto
mensaje = "Aprender Python es divertido"
print(mensaje[0:8])
print(mensaje[9:14])
print(mensaje[-9:])
new = mensaje.split(" ")
print(new)
print(new[3], new[2], new[1], new[0])


NumImpar = random.randrange(1, 20, 3)
NumPar = random.randrange(2, 20, 2)

L1 = NumImpar
L2 = NumPar
L3 = L1
L4 = L2

Ar = L1 * L2
Per = (L1 + L2)*2

print(f"Lado par es de: {L2}, lado impar es de: {L1},  el area es: {Ar},  el perimetro es: {Per}")

#rectangulo
pR = (L1 + L2)*2
aR = L1 * L2
vR = L1 * L2 * aR
print(f"rectangulo: -area: {aR} -perimetro: {pR} -volumen: {vR}")

a = random.randrange(1, 20)

L1 = L2 = L3 = L4 = a

# cuandrado
pC = L1 * 4 
aC = L1 * 2
vC = L1 * L2 * L3
print(f"cuadrado: -area: {aC} -perimetro: {pC} -volumen: {vC}")

#triangulo
pT = L1 + L2 + L3
aT = (L1 * L2) / 2
vT = L1 * L2 * L3
print(f"triangulo: -area: {aT} -perimetro: {pT} -volumen: {vT}")

    
"""calculo de edad""" 
    
name = input("Cual es tu nombre? ") 
age = int(input("cual es tu edad? "))


#forma con if elif else
if age < 18:
    print(f"Hola, {name} eres menor de edad")
elif age >= 18 and age <= 65:
    print(f"hola, {name} eres mayor de edad")
else:
    print(f"Hola, {name} eres adulto mayor")   

    
#forma con operador ternario

resultado = 'eres menor de edad' if age > 0 and age < 18 else 'eres mayor de edad' if age >= 18 and age <= 65 else 'eres adulto mayor'

print(f"Hola, {name} {resultado}")

    
""" calculadora """

print("calculadora")
number1 = int(input("ingrese el primer valor de la operacion: "))
operador = input("ingrese el operador matematico (suma: +, resta: -, multiplicacion: *, division: /): ").strip()
number2 = int(input("ingrese el segundo valor de la operacion: "))


if "+" in operador:
    print(f"Resultado: {number1 + number2}")
elif "-" in operador:
    print(f"Resultado: {number1 - number2}")
elif "*" in operador:
    print(f"Resultado: {number1 * number2}")
elif "/" in operador:
    print(f"Resultado: {number1 / number2}")


resultado = number1 + number2 if operador == '+' else number1 - number2 if operador == '-' else number1 * number2 if operador == '*' else number1 / number2

print(f"Resultado: {resultado}")


a = "Hell0, World!"
b = a.split(",")
c = a[-6:-1], a[:6]
print(b[1] + b[0])
print(c)


hoy = 23
octuber = "octubre"
print(f"hoy es {hoy} de {octuber}")



id = 118735173
nombre = "santo tomas"
apellido = "santo"
edad = 24
print(f"hola, {nombre + " " + apellido} tu cedula es {id} y tienes {edad} años")




TRM = 3240
dolares = 120
print(f"para la TRM de hoy es: ${TRM} total es de ${TRM * dolares}")

saldo = 10000

tranferencia = int(input("ingrese el monto a tranferir:"))
saldo = tranferencia - saldo
print(f"saldo total: ${saldo * TRM}")

retiro = int(input("ingrese el monto a tranferir:"))
saldo = retiro - saldo
print(f"saldo total: ${saldo * TRM}") 

consignacion = int(input("ingrese el monto a tranferir:"))
saldo = consignacion + saldo
print(f"saldo total: ${saldo * TRM}")  


""" datos personales """
print("<==================================>\n \t Registro de datos \n<==================================>\n-----------------------------------")
nameUser = input("Nombre Completo: ").strip().title()
numberIdentification = int(input("Numero de identificacion: "))
date = input("Fecha de Nacimiento (DD/MM/AA): ")
gender = input("Genero (Masculino, femenino, otro.): ").strip().title()
Chilldren = input("Tienes Hijos: ").strip().lower()
numberChilldren = int(input("cuantos hijos tienes? ")) if Chilldren == "si" else 0
print("------------------------------------\n")

print("<===== Datos Personales =====>\n")
print(f"Nombre de usuario: {nameUser}\nNuemeeo de identificacion: {numberIdentification}\nFecha de nacimiento: {date}\ngenero: {gender}\nTienes hijos: {Chilldren}\nNumero de hijos: {numberChilldren}")



respueste = input("señor usuario ingrese la traduccion literal de la palabra: ")

passward = int(input('pasward: '))
contador = 0
passward = 1234

while contador < 4:
  if contador == passward:
    print('Acceso concedido')
    break
  else:
    print('error')
    contador += 1



contador = 10

while contador > 0:
  print(contador)
  contador -= 1
   
num = int(input("Adivina el numero positvo y entero para terminar el bucle: "))

almacenar = num

contador = 1

while contador > 0:
  num = int(input("ingresa un numero positvo y entero: "))
  if num == 0:
    print('numero logrado')
    contador = 0
  else:
    print(f'sigue intentando')
    contador += 1
    almacenar += num
    
print(almacenar)


"""  """
num_secreto = 20

num = int(input('intenta adivinar el numero almacenado en num_secreto: '))

contador = 1

while contador > 0:
  if num == num_secreto:
    print('encontraste el numero secreto')
    contador = 0
  elif num < num_secreto:
    print('numero ingresado es menor al secreto')
    num = int(input('intenta adivinar el numero allmacenado en num_secreto: '))
  elif num > num_secreto:
    print('numero ingresado es mayor al secreto')
    num = int(input('intenta adivinar el numero allmacenado en num_secreto: '))
    

"""  """
user = {
    "usuario": "chipichipi",
    "passward": 123456789,
}

contador = 3

while contador < 0:
    usuario_input = input('Ingrese su nombre de usuario: ').strip().lower()
    passward = int(input('Ingresa tu contraseña: '))
    if usuario_input == user['usuario'] and passward == user['passward']:
      print('Bienvenido')
      break 
    else: 
      print('Nombre de usuario o contraseña incorrectos o no esta registrado')
      contador -= 1
    if contador == 0:
      print('Blockeado')
      break
    
    
"""  """
users = [
  {"user": "juan", "passward": 123},
  {"user": "ana", "passward": 456}
]

print(users[0].get("passward"))
print(users[1].get("passward"))

      
  
# while True:
  
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, True]

contador = 0 

while contador < len(numeros):
  print(f"{numeros[contador]} Esta en el indice: {contador}")
  contador += 1

while True:
  if isinstance(numeros[contador], bool):
    break
  else: 
    print(f"{numeros[contador]} Esta en el indice: {contador}")
  contador += 1



# Calcula la suma y el promedio de una lista de notas con while, sin usar sum(
notas = [3.5, 4.0, 2.8, 5.0, 4.2]
contador = 0
suma = 0

while contador < len(notas):
  suma += notas[contador]
  contador += 1
print(f"nota: {suma} promedio: {suma / len(notas)}") 


#Dada una lista de numeros, crea una nueva lista que contenga solo los numeros pares y otra con los impares.

numeros = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
pares = []
impares = []
contador = 0

while contador < len(numeros):
    if numeros[contador] % 2 == 0:
      pares.append(numeros[contador])
    else:
      impares.append(numeros[contador])
    contador += 1
  
print(pares)
print(impares)

# Pide numeros al usuario y guárdalos en una lista hasta que escriba 0. Luego muestra cuántos ingreso, el
# mayor y el menor (sin usar max() ni min()).

a = []

while True:
  numeros = int(input("Ingrese el primer número: "))
  if numeros != 0:
    a.append(numeros)
  else:
    break
print(a) 


num = int(input("Ingresa un numero: "))

contador = num

while contador > 0:
  print(contador)
  contador -= 1
print("¡Despegue!") 


numbers = []
numPositivos = []
numNegativos = []

num = int(input("Ingrese numeros positivos o negativos el programa termina cuando ingrese -1: "))

while num != -1:
  numbers.append(num)
  if num < 0:
    numNegativos.append(num)
  else:
    numPositivos.append(num)
  num = int(input("Ingrese numeros positivos o negativos: "))

print(f"Cantidad de numeros ingresados: {numbers} \nNuemeros positivos ingresados: {numPositivos} \nNumeros negativos ingresados: {numNegativos}")


import random

"""
Nivel 1: controlar ciclos
Reto 1. Cuenta regresiva 
"""

num = int(input('num: '))

while num >= 0:
    print(num)
    num -= 1 
  
    
""" Reto 2. Suma de números """ 
num = int(input('num: '))
total = 0

while num != 0:
        total += num
        num = int(input('num: '))
else:
        print(f'bucle terminado Total: {total}') 
  
""" Nivel 2: condiciones y acumuladores
Reto 3. Contador de pares e impares   """  
pares = 0
impares = 0
contador = 0

while contador < 10:
        num = int(input('ingresa 10 numeros: '))
        if num % 2 == 0:
                pares += 1
        else:
                impares += 1
        contador += 1
else:
        print(f'Total numeros impares: {impares}\nTotal numeros pares: {pares}')       
   
""" Reto 4. Adivina el número """     
secreto = random.randint(1, 20)
print(secreto)
num = int(input('intenta adivinar el numero secreto: '))
while num != secreto:
        if num < secreto:
                print(f'El numero ingresado es menor que el secreto.')
        elif num > secreto:
                print(f'El numero ingresado es mayor que el secreto.')
        num = int(input('intenta adivinar el numero secreto: '))
else:
        print('Numero acertado') 
        
""" Nivel 3: pensar un poco más
Reto 5. Analizador de palabras """      
palabra = input('Ingresa un palabra: ').strip().lower()
vocales = 'aeiou'
v = 0
c = 0
contador = 0

while contador < len(palabra):
        print(palabra[contador])
        letra = palabra[contador]
        if letra in vocales:
               v += 1
        else:
                c += 1              
        contador += 1
else:
        print(f'Cantidad de vocales: {v}\nCantidad de consonantes: {c}') 


""" Reto 6. Cajero automático """
isSaldo = 500000
isPregunta = input('-------------------------------------------\nOpciones disponibles\nsaldo, retirar, depositar, salir\n-------------------------------------------\n¿Que quieres hacer? ').strip().lower()

while isPregunta != 'salir':
        if isPregunta == 'saldo':
                print(f'Saldo disponible: {isSaldo}')
        elif isPregunta == 'retirar':
                retirar = int(input('cuanto deseas retirar: '))
                if retirar > 0 and isSaldo >= retirar:
                        isSaldo -= retirar
                        print(f'Dinero retirado: {retirar}\nSaldo: {isSaldo}')
                else:
                        print('Cantidad inválida o saldo insuficiente')
        elif isPregunta == 'depositar':
                consignar = int(input('Cuanto deseas depositar: '))  
                if consignar <= 0:
                        print('No puedes consignar valores negativos ni 0')
                else:
                        isSaldo += consignar
                        print(f'Dinero consignado: {consignar}\nSaldo: {isSaldo}')          
        else:
                print('Comando incorrecto')
        isPregunta = input('-------------------------------------------\nOpciones disponibles\nsaldo, retirar, depositar, salir\n-------------------------------------------\n¿Que quieres hacer? ').strip().lower() 
        
        
""" El acumulador misterioso

Necesitas crear un programa que pida números al usuario hasta que escriba -1.

Al finalizar, debe mostrar:
- La suma de los números ingresados.
- La cantidad de números ingresados. """

""" Reglas:
- Utiliza while.
- Utiliza input() y casting.
- No utilices for.
- No utilices listas.
- El -1 no debe sumarse ni contarse. """

numeros = int(input('ingresa un numero: '))

suma = 0
cantidad = 0

while numeros != -1:
        suma += numeros
        cantidad += 1
        numeros = int(input('ingresa un numero: '))
else: 
        print(f'Suma: {suma}\nCantidad: {cantidad}\nPromedio: {(suma / cantidad):.2f}') 