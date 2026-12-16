import random

# ====================================================
# Reto 1. Contador de números positivos y negativos  
# ====================================================


suma = 0
positivos = 0
negativos = 0

numeros = int(input("Ingrese numeros negativos o positivos para finalizar ingrese 0: "))

while numeros != 0:
        if numeros < 0:
                negativos += 1
        elif numeros > 0:
                positivos += 1
        suma += numeros
        numeros = int(input("Ingrese numeros negativos o positivos: "))

print(f'La suma de los numeros es:  {suma}\nLa cantidad de numeros positivos es: {positivos}\nLa cantidad de numeros negativos es: {negativos}')



# ====================================================
# Reto 2. Adivina el número
# ====================================================

numero_secreto = random.randint(1, 50)

contador = 0

while True:
        numero = int(input("Adivina el numero secreto entre 1 y 50: "))
        contador += 1
        if numero == numero_secreto:
                print(f"Ganaste\nTotal de intentos: {contador}")
                break
        elif numero < numero_secreto:
                print("El numero secreto es mayor")
        else:
                print("El numero secreto es menor")
                
                
# ====================================================
# Reto 3. Control de contraseña
# ====================================================                

password = "python123"

intentos = 3

while intentos > 0:
        get_password = input("Ingrese la contraseña: ").strip().lower()
        if get_password == password:
                print("Acceso permitido")
                break
        else:
                print("Contraseña incorrecta")
        intentos -= 1
        if intentos == 0:
                print("Cuenta bloqueado")
                
  
  
# ====================================================
# Reto 4. Registro de números
# ====================================================    
                
numeros = []

contador = 0

menor = 0

mayor = 0

get_numeros = int(input("Ingrese un numeros para finalizar ingrese -1: "))

while get_numeros != -1:
        numeros.append(get_numeros)
        if contador == 0:
                mayor = numeros[contador]
                menor = numeros[contador]
        else:
                if numeros[contador] > mayor:
                        mayor = numeros[contador]

                if numeros[contador] < menor:
                        menor = numeros[contador]
        contador += 1
        get_numeros = int(input("Ingrese un numeros para finalizar ingrese -1: "))


print(f"Lista completa: {numeros}\nCantidad de numeros ingresados: {len(numeros)}\nNumero mayor: {mayor}\nNumero menor: {menor}")


# ====================================================
# Reto 5. Buscador de nombres
# ====================================================    

nombres = ["ana", "juan", "pedro", "maria", "carlos"]

get_nombres = input("Ingrese un nombre: ").strip().lower()

contador = 0

posicion = -1

encontrado = False

while contador < len(nombres):
        if get_nombres == nombres[contador]:
                encontrado = True 
                posicion = contador
                break           
        contador += 1     

if encontrado:         
        print(f"El nombre {get_nombres} se encuentra en la posicion {posicion} de la lista") 
else:
        print(f"El nombre no se encuentra en la lista.")
         
         
# ====================================================
# Reto 6. Elimina los números repetidos
# ====================================================   
         
lista_numeros = []

lista_numeros_sin_repetir = []

contador = 0

while contador < 10:
        get_numeros = int(input("Ingresa un numero: "))
        lista_numeros.append(get_numeros)
        if get_numeros not in lista_numeros_sin_repetir:
                lista_numeros_sin_repetir.append(get_numeros)
        contador += 1

print(f"Lista completa: {lista_numeros}\nLista sin repetir: {lista_numeros_sin_repetir}")



# ====================================================
# Reto 7. Sistema de inventario
# ====================================================   

productos = ["arroz", "leche", "pan"]

contador = 0

while True:
        print('============\n    MENU\n============')
        print("1. Agregar producto\n2. Mostrar productos\n3. Buscar producto\n4. Eliminar producto\n5. Salir")
        opcion = int(input("Ingrese una opcion: "))

        if opcion == 1:
                add_producto = input("Ingrese el producto a agregar: ").strip().lower()
                if add_producto not in productos:
                        productos.append(add_producto)
                else:
                        print('El producto ya esta ehn el inventario')
                
        elif opcion == 2:
                print('----------Inventario----------')
                while contador < len(productos):
                        print(f"{contador + 1}. {productos[contador]}")
                        contador += 1
        elif opcion == 3:
                buscar_producto = input("Ingrese el producto a buscar: ").strip().lower()
                if buscar_producto in productos:
                        print(f"El producto {buscar_producto} se encuentra en la lista")
                else:
                        print(f"El producto {buscar_producto} no se encuentra en la lista")
        elif opcion == 4:
                eliminar_producto = input("Ingrese el producto a eliminar: ").strip().lower()
                if eliminar_producto in productos:
                        productos.remove(eliminar_producto)
                        print(f"El producto {eliminar_producto} ha sido eliminado")
                else:
                        print(f"El producto {eliminar_producto} no se encuentra en la lista")
        elif opcion == 5:
                print("Saliendo del programa...")
                break
        contador = 0
        
        
# ====================================================
# Reto 8. Analizador de calificaciones
# ====================================================   
        
notas = []        
        
get_calificaciones = float(input("Ingrese la calificacion (0-5) terminar con -1: "))

aprovados = 0
reprovados = 0

suma = 0

while get_calificaciones != -1:
        if get_calificaciones >= 0 and get_calificaciones <= 5:
                notas.append(get_calificaciones)
                if get_calificaciones >= 3 and get_calificaciones <= 5:
                        aprovados += 1
                elif get_calificaciones >= 0 and get_calificaciones < 3:
                        reprovados += 1
                suma += get_calificaciones
        else:
                print("Calificacion invalida")
        get_calificaciones = float (input("Ingrese la calificacion (0-5) terminar con -1: "))
   
   
if len(notas) > 0:     
        print(f"Cantidad estudiantes: {len(notas)}\nAprovados: {aprovados}\nReprovados: {reprovados}\nPromedio: {suma / len(notas)}\nNota mas alta: {max(notas)}\nNota mas baja: {min(notas)}")
else:
        print('No se ingreso ninguna nota')

# ====================================================
# Reto 9. Simulador de cajero automático mejorado
# ====================================================  

isSaldo = 500000
retiros = []
consignaciones = []
contador = 0
isPregunta =int(input('-----------------------------------\nOpciones disponibles\n1. Consultar saldo\n2. Retirar dinero\n3. Depositar dinero\n4. Ver movimientos\n5. Salir\n-----------------------------------\n¿Que quieres hacer? '))

while isPregunta != 5:
        if isPregunta == 1:
                print(f'Saldo disponible: {isSaldo}')
        elif isPregunta == 2:
                retirar = int(input('cuanto deseas retirar: '))
                if retirar > 0 and isSaldo >= retirar:
                        isSaldo -= retirar
                        retiros.append(f'{retirar}')
                        print(f'Dinero retirado: {retirar}\nSaldo: {isSaldo}')
                else:
                        print('Cantidad inválida o saldo insuficiente')
        elif isPregunta == 3:
                consignar = int(input('Cuanto deseas depositar: '))  
                if consignar <= 0:
                        print('No puedes consignar valores negativos ni 0')
                else:
                        isSaldo += consignar
                        consignaciones.append(f'{consignar}')
                        print(f'Dinero consignado: {consignar}\nSaldo: {isSaldo}')     
        elif isPregunta == 4:
                print('Consignaciones')
                while contador < len(consignaciones):
                        print(f'Dinero consignado: {consignaciones[contador]}')
                        contador += 1
                else:
                        contador = 0
                print('\nRetiros')
                while contador < len(retiros):
                        print(f'Dinero retirado: {retiros[contador]}')
                        contador += 1
                else:
                        contador = 0
        else:
                print('Comando incorrecto')
        isPregunta =int(input('-----------------------------------\nOpciones disponibles\n1. Consultar saldo\n2. Retirar dinero\n3. Depositar dinero\n4. Ver movimientos\n5. Salir\n-----------------------------------\n¿Que quieres hacer? '))



# ====================================================
# Reto A — Encontrar el mayor
# ====================================================  

lista_numeros = []
mayor = 0

contador = 0

while contador < 5:
        get_numero = int(input('Ingrese un numero: '))
        mayor = get_numero
        lista_numeros.append(get_numero)
        if mayor < lista_numeros[contador]:
                mayor = lista_numeros[contador]
        contador += 1
        
print(f'{lista_numeros} mayor: {mayor}')



# ====================================================
# Reto B — Eliminar números negativos
# ====================================================  

numeros = []

positivos = []

contador = 0

while contador < 8:
        get_numero = int(input('ingrese cualquier numero positivo o negativo: '))
        numeros.append(get_numero)
        if get_numero >= 0:
                positivos.append(get_numero)
        contador += 1

print(f'Numeros ingresados: {numeros}\nNuemros positivos: {positivos}')


# ====================================================
# Reto C — Contador de palabras
# ====================================================  

get_words = input('Ingresa una 5 palabras separadas por (,): ').split(',')

Contador = 0

i = 0

while Contador < len(get_words):
        if len(get_words[Contador].strip()) > 5:
                 i += 1
        Contador += 1
        
print(f'Palabras con mas de 5 letras: {i}')
         