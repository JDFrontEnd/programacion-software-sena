import random

"""
Nivel 1: controlar ciclos
Reto 1. Cuenta regresiva 
"""

""" num = int(input('num: '))

while num >= 0:
    print(num)
    num -= 1 
    """ 
    
""" Reto 2. Suma de números """ 
""" num = int(input('num: '))
total = 0

while num != 0:
        total += num
        num = int(input('num: '))
else:
        print(f'bucle terminado Total: {total}') 
  """   
""" Nivel 2: condiciones y acumuladores
Reto 3. Contador de pares e impares   """  
""" pares = 0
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
  """       
   
""" Reto 4. Adivina el número """     
""" secreto = random.randint(1, 20)
print(secreto)
num = int(input('intenta adivinar el numero secreto: '))
while num != secreto:
        if num < secreto:
                print(f'El numero ingresado es menor que el secreto.')
        elif num > secreto:
                print(f'El numero ingresado es mayor que el secreto.')
        num = int(input('intenta adivinar el numero secreto: '))
else:
        print('Numero acertado')  """
        
""" Nivel 3: pensar un poco más
Reto 5. Analizador de palabras """      
""" palabra = input('Ingresa un palabra: ').strip().lower()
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
        print(f'Cantidad de vocales: {v}\nCantidad de consonantes: {c}') """


""" Reto 6. Cajero automático """
""" isSaldo = 500000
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
        isPregunta = input('-------------------------------------------\nOpciones disponibles\nsaldo, retirar, depositar, salir\n-------------------------------------------\n¿Que quieres hacer? ').strip().lower() """
        
        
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

""" numeros = int(input('ingresa un numero: '))

suma = 0
cantidad = 0

while numeros != -1:
        suma += numeros
        cantidad += 1
        numeros = int(input('ingresa un numero: '))
else: 
        print(f'Suma: {suma}\nCantidad: {cantidad}\nPromedio: {(suma / cantidad):.2f}') """


