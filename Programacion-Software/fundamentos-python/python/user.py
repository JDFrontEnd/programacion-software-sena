import random

""" num = int(input('num: '))

while num >= 0:
    print(num)
    num -= 1 """
    
""" num = int(input('num: '))
total = 0

while num != 0:
        total += num
        num = int(input('num: '))
else:
        print(f'bucle terminado Total: {total}') """
        
""" pares = []
impares = []

contador = 0

while contador < 10:
        num = int(input('ingresa 10 numeros: '))
        if num % 2 == 0:
                pares.append(num)
        else:
                impares.append(num)
        contador += 1
else:
        print(f'Total numeros impares: {len(impares)}\nTotal numeros pares: {len(pares)}') """
        
        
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
        print('Numero acertado') """
        
        
""" palabra = input('Ingresa un palabra: ').strip().lower()
vocales = 'a e i o u'
v = []
c = []
contador = 0

while contador < len(palabra):
        print(palabra[contador])
        if palabra[contador] in vocales:
               v.append(palabra[contador])
        else:
                c.append(palabra[contador])                
        contador += 1
else:
        print(f'Cantidad de vocales: {len(v)}\nCantidad de consonantes: {len(c)}')
       """


saldo = 500000

""" while != 'salir':
        print('--------------------\nOpciones disponibles\nsaldo, retirar, depositar, salir\n--------------------')
        hasPregunta = input('¿Que quieres hacer? ').strip().lower()
        if hasPregunta == 'saldo':
                
 """