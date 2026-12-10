
""" Python Indentation """
 
""" La sangría se refiere a los espacios al inicio de una línea de código.

    Mientras que en otros lenguajes de programación la sangría en el código es para la legibilidad solo que la sangría en Python es muy importante.

    Python utiliza sangría para indicar un bloque de código. """
#if 5 > 2:
    #print("Five is greater than two!") 
    
""" Python te dará un error si te saltas la sangría: """
#if 5 > 2:
#print("Five is greater than two!")

#===========================================================================================================================

""" 
Sentencias en Python -  Python Statements

    Declaraciones
        Un programa informático es una lista de "instrucciones" que debe ser "ejecutada" por un ordenador. En un lenguaje de programación, estas instrucciones se denominan sentencias. La siguiente afirmación imprime el texto "¡Python es divertido!" en la pantalla:
"""
# print("Python is fun!") ejemplo

#===========================================================================================================================

""" 
Python Output / Print

    Texto impreso 
    Ya has aprendido que puedes usar la función para mostrar texto o valores de salida:print()
"""
# print("Hello World!")

#===========================================================================================================================

""" 
Comillas dobles
    El texto en Python debe estar entre comillas. Puedes usar comillas dobles o comillas simples:"'
"""
# print("This will work!")
# print('This will also work!')



""" 
Impresión sin línea nueva
    Por defecto, la función termina con una nueva línea.print() 
    Si quieres imprimir varias palabras en la misma línea, puedes usar el parámetro:end
"""
# print("Hello World!", end=" ")
# print("I will print on the same line.")
#resultado Hello World! I will print on the same line.

#===========================================================================================================================

"""
Variables Python
    Las variables son contenedores para almacenar valores de datos.
    Una variable se crea en el momento en que le asignas un valor por primera vez.
"""
x = 5
y = "John"

#----------------------------------------------------------------------------------------------------------------

""" 
Las variables no necesitan declararse con ningún tipo en particular, e incluso pueden cambiar de tipo una vez que se hayan establecido.
"""
x = 4       # x is of type int
x = "Sally" # x is now of type str
#----------------------------------------------------------------------------------------------------------------
""" 
Variables Python - Case-Sensitive 
    Los nombres de variables son sensibles a mayúsculas y mayúsculas.
"""
#Esto generará dos variables:
a = 4
A = "Sally"
#A will not overwrite a
#----------------------------------------------------------------------------------------------------------------
""" 
Variables Python - Nombres de variables 
    Una variable puede tener un nombre corto (como x e y) o un nombre más descriptivo (edad, nombre de coche, total_volume).
    Reglas para variables en Python:
    -debe comenzar con una letra o el carácter de guion bajo
    -no puede empezar con un número
    -solo puede contener caracteres alfanuméricos y guiones bajos (A-z, 0-9 y _ )
    -son sensibles a mayúsculas minúsculas (edad, edad y edad son tres variables diferentes)
    -no puede ser ninguna de las palabras clave de Python.
"""
myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"
#----------------------------------------------------------------------------------------------------------------
""" 
Variables Python - Nombres de variables de varias palabras
    Los nombres de variables con más de una palabra pueden ser difíciles de leer. Hay varias técnicas que puedes usar para hacerlos más legibles:
"""
# Camel Case
myVariableName = "John"

# """ Pascal Case """
MyVariableName = "John"

# """ Snake Case """
my_variable_name = "John"
#----------------------------------------------------------------------------------------------------------------
""" 
Variables Python - Asignar múltiples valores 
    Muchos valores a múltiples variables
        Python te permite asignar valores a varias variables en una sola línea:
"""
x, y, z = "Orange", "Banana", "Cherry"
#Nota: Asegúrate de que el número de variables coincida con el número de valores, o de lo contrario te dará un error.
#----------------------------------------------------------------------------------------------------------------
""" 
Un valor para múltiples variables
        Y puedes asignar el mismo valor a varias variables en una sola línea: 
"""
x = y = z = "Orange"
#----------------------------------------------------------------------------------------------------------------
""" 
Variables Python - Unpack a Collection 
    Si tienes una colección de valores en un , etc. Python te permite extraer los valores en variables. Esto se llama UNPACKING.listtuple
"""
# Unpack a list:
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
# apple
# banana
# cherry

#===========================================================================================================================

""" 
Casting 
    Si quieres especificar el tipo de dato de una variable, esto se puede hacer mediante casting.
"""
x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0


#===========================================================================================================================

""" 
Variables Python - Consigue el tipo
    Puedes obtener el tipo de dato de una variable con la función.type() 
"""
x = 5
y = "John"
# print(type(x))
# print(type(y))

my_int_1 = 56
my_int_2 = -4
#print(type(my_int_2))

my_float_1 = -12.0
my_float_2 = 4.9

floor_div_ints = my_int_1 // my_int_2

#print(type(my_float_1))  <class 'float'>
#print(type(my_float_2))  <class 'float'>
#print('Integer Floor Division:', floor_div_ints)

#===========================================================================================================================

#isinstance
""" 
Habrá momentos en tu programa en los que necesites verificar que una variable en particular sea de un tipo específico antes de realizar operaciones sobre ella. Aquí es donde la función isinstance() resulta útil.
Aquí tienes una variable de ejemplo con una cadena asignada:
"""
account_balance = '12'
""" 
Para ver si account_balance es un entero, puedes verificarlo usando la función isinstance() así:
"""
account_balance = '12'

isinstance(account_balance, int) # False


#===========================================================================================================================

""" 
Tipos de datos en Python
    En programación, el tipo de dato es un concepto importante. Las variables pueden almacenar datos de diferentes tipos, y diferentes tipos pueden hacer cosas diferentes. Python tiene los siguientes tipos de datos integrados por defecto, en estas categorías:

    En Python, el tipo de dato se establece cuando asignas un valor a una variable:
"""
x = "Hello World"	#Text Type: str	

x = 20	#Numeric Types: int	
x = 20.5	#Numeric Types: float	
x = 1j	#Numeric Types: complex	

x = ["apple", "banana", "cherry"]	#Sequence Types: list	
x = ("apple", "banana", "cherry")	#Sequence Types: tuple	
x = range(6)	#Sequence Types: range	

x = {"name" : "John", "age" : 36}	#Mapping Type: dict	

x = {"apple", "banana", "cherry"}	#Set Types: set	
x = frozenset({"apple", "banana", "cherry"})    #Set Types: frozenset	

x = True	#Boolean Type: bool	

x = b"Hello"	#Binary Types: bytes	
x = bytearray(5)	#bBinary Types: ytearray	
x = memoryview(bytes(5))	#Binary Types: memoryview	

x = None	#NoneType
#---------------------------------------------------------------------------------------------------------
""" 
Establecer el tipo de dato específico
    Si quieres especificar el tipo de dato, puedes usar lo siguiente Funciones constructoras:
"""
x = str("Hello World")	#str	

x = int(20)	#int	
x = float(20.5)	#float	
x = complex(1j)	#complex	

x = list(("apple", "banana", "cherry"))	#list	
x = tuple(("apple", "banana", "cherry"))	#tuple	
x = range(6)	#range	

x = dict(name="John", age=36)	#dict	

x = set(("apple", "banana", "cherry"))	#set	
x = frozenset(("apple", "banana", "cherry"))	#frozenset	

x = bool(5)	#bool	

x = bytes(5)	#bytes	
x = bytearray(5)	#bytearray	

x = memoryview(bytes(5))	#memoryview	
#===========================================================================================================================
""" 
Conversión de tipos
    Puedes convertir de un tipo a otro con los métodos , , y :int()float()complex() 
"""
x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

#Nota: No puedes convertir números complejos en otro tipo de número.
#===========================================================================================================================
""" 
Random Number
    Python no tiene una función para hacer un número aleatorio, pero Python tiene un módulo incorporado llamado random que puede usarse para crear números aleatorios:random()
    
    Importa el módulo aleatorio y muestra un número aleatorio del 1 al 9:
"""
# import random

# print(random.randrange(1, 10))


#===========================================================================================================================

""" 
Python Casting 
    Especificar un tipo de variable
    Puede haber ocasiones en las que quieras especificar un tipo en una variable. Esto se puede hacer con el lanzamiento. Python es un lenguaje orientado a objetos y, como tal, utiliza clases para definir tipos de datos, incluidos sus tipos primitivos.

    Por tanto, el casting en python se realiza usando funciones constructoras:
    
    int() - construye un número entero a partir de un literal entero, un literal flotante (eliminando todos decimales), o un literal de cadena (siempre que la cadena represente un número entero)
    
    float() - construye un número float a partir de un literal entero, un literal float o un literal de cadena (siempre que la cadena represente un float o un entero)
    
    Str() - construye una cadena a partir de una gran variedad de tipos de datos, incluyendo cadenas, literales enteros y literales float
"""
x = int(1)   # x will be 1
y = int(2.8) # y will be 2
z = int("3") # z will be 3

x = float(1)     # x will be 1.0
y = float(2.8)   # y will be 2.8
z = float("3")   # z will be 3.0
w = float("4.2") # w will be 4.2

x = str("s1") # x will be 's1'
y = str(2)    # y will be '2'
z = str(3.0)  # z will be '3.0'
#===========================================================================================================================
""" NUMERO EN PYTHON """

""" 
round(): Redondea un número a un número especificado de lugares decimales. Por defecto, esta función redondea al entero más cercano y devuelve un número entero sin lugares decimales:
"""
my_int_1 = 4.798
my_int_2 = 4.253

rounded_int_1 = round(my_int_1)
rounded_int_2 = round(my_int_2, 1)
#-------------------------------------------------------------------
""" 
abs(): Devuelve el valor absoluto de un número:
"""

num = -15

absolute_value = abs(num)
# print(absolute_value) # 15
#--------------------------------------------------------------------
""" 
pow(): eleva un número a la potencia de otro o realiza exponentiación modular.
"""
result_1 = pow(2, 3)  # Equivalent to 2 ** 3
# print(result_1)  # 8

result_2 = pow(2, 3, 5)  # (2 ** 3) % 5
# print(result_2)  # 3

#===========================================================================================================================

""" 
Python Strings

Las cuerdas son matrices - Strings are Arrays

    Como muchos otros lenguajes de programación populares, las cadenas en Python son matrices de caracteres unicode. Sin embargo, Python no tiene un tipo de dato de carácter, un solo carácter es simplemente una cadena con una longitud de 1. Los corchetes pueden usarse para acceder a elementos de la cuerda.

"""
a = "Hello, World!"
#print(a[1]) e

""" 
Bucle a través de una cuerda 
    Como las cadenas son arrays, podemos recorrer los caracteres de una cadena, con un bucle.for
"""
# for x in "banana":
#   print(x)

""" 
String Length - Longitud de cuerda
    Para obtener la longitud de una cadena, usa la función.len()
"""
a = "Hello, World!"
#print(len(a)) 13

""" 
Check String - Cuerda de control
    Para comprobar si una frase o carácter concreto está presente en una cadena, podemos usar La palabra clave .in
"""

txt = "la patada voladora del mocho"
#print("mocho" in txt)  True

txt = "el grito mortal del mudo!"
if "mudoo" in txt:
  print("si, el sordo escucho el grito del mucdo")

""" 
Check if NOT - Comprueba si no
    Para comprobar si una frase o carácter concreto NO está presente en una cadena, podemos usar La palabra clave .not in
"""
# Comprueba si "caro" NO está presente en el siguiente texto:
txt = "The best things in life are free!"
#print("expensive" not in txt) True
#===========================================================================================================================
""" 
Python - Slicing Strings - Cortes de cadenas

    Puedes devolver un rango de caracteres usando la sintaxis de cortes. Especifique el índice inicial y el índice final, separados por dos puntos, para devolver un parte de la cuerda.
"""
# Lleva los caracteres de la posición 2 a la posición 5 (no incluido):
b = "hello, world!"
# print(b[2:5]) ello
# Nota: El primer carácter tiene índice 0.
""" 
Corte desde el principio
    Al omitir el índice inicial, el rango comenzará en el primer carácter: 
"""
# Consigue los caracteres desde el principio hasta la posición 5 (no incluido):
b = "hello, world!"
# print(b[:5]) hello
""" 
Corte hasta el final
    Al omitir el índice final, el rango irá al final:
"""
# Lleva a los caracteres desde la posición 2 y hasta el final:
b = "Hello, World!"
# print(b[2:]) llo, world!
""" 
Indexación negativa
    Utiliza índices negativos para comenzar el corte desde el final de la cadena:
"""
# Descubre a los caracteres: De: "o" en "world!" (posición -5) Para, pero no incluyó: "d" en "world!" (posición -2):
# print(b[-5:-2]) -5 pocision desde donde inicia la cadena contando de atras a delante -2 donde termina de atras adelante la posicion va desde 1 no desde 0, no existe un índice negativo 0, porque el 0 ya está reservado para el primer elemento desde el inicio
#=======================================================================================================================================================================
""" 
Python - Modify Strings - Modificar cadenas
    Python tiene un conjunto de métodos integrados que puedes usar en cadenas.
    
    Upper Case
    El método devuelve la cadena en mayúsculas:upper()
"""
a = "Hello, World!"
# print(a.upper())

""" Minúsculas
    El método devuelve la cadena en minúsculas:lower() """
# print(a.lower())

""" 
PRIMERA LETRA 
    convierte la primera letra en mayusculas
    capitalize()
"""
#print(a.capitalize())

"""
Eliminar espacios en blanco
    El espacio en blanco es el espacio antes y/o después del texto real, y muy a menudo quieres eliminar ese espacio. 
    El método elimina cualquier espacio en blanco desde el principio o el final:strip()
"""

a = " Hello, World!    "
# print(a.strip())

""" 
Reemplazar la cuerda
    El método replace() reemplaza una cadena por otra cadena:
    También puedes usar .replace() para eliminar caracteres no deseados. Por ejemplo, eliminar guiones de un número de teléfono:
"""

a = "Hello, World!"
#print(a.replace("H", "J"))
phone = '456-147'
clean = phone.replace('-', '')
# print(clean)  # Output: 456147
#===========================================================================================================================
""" 
Split String - Cuerda partida
    El método split() divide la cadena en subcadenas si encuentra instancias del separador:
"""
a = "Hello, World!"
#print(a.split(",")) returns ['Hello', ' World!']
#===========================================================================================================================
""" 
join(): Une las cadenas en una colección en una sola cadena con un separador.
"""
my_list = ['hello', 'world']

joined_my_str = ' '.join(my_list)
# print(joined_my_str)  # hello world
parts = ['apple', 'banana', 'cherry']
joined = ' - '.join(parts)
#===========================================================================================================================
""" 
startswith(prefix): Devuelve un booleano que indica si una cadena comienza con el prefijo especificado.
"""
my_str = 'hello world'
starrs_with_hello = my_str.startswith('hello')
# print(starrs_with_hello) #True
#===========================================================================================================================
""" 
endswith(suffix): Devuelve un booleano que indica si una cadena termina con el sufijo especificado.
"""
my_str = 'hello world'

ends_with_world = my_str.endswith('world')
# print(ends_with_world)  # True
#===========================================================================================================================
""" 
find(substring): Devuelve el índice de la primera ocurrencia de substring, o -1 si no la encuentra.
"""
my_str = 'hello world'

world_index = my_str.find('world')
# print(world_index)  # 6
#===========================================================================================================================
""" 
count(substring): Devuelve el número de ocurrencias no superpuestas de una subcadena en una cadena.
"""
my_str = 'hello world'

o_count = my_str.count('o')
# print(o_count)  # 2
#===========================================================================================================================
""" 
isupper(): Devuelve True si la cadena contiene al menos un carácter con distinción de mayúsculas y todas las letras con distinción están en mayúsculas. De lo contrario, devuelve False.
"""
my_str = 'hello world'

is_all_upper = my_str.isupper()
# print(is_all_upper)  # False
""" 
islower(): Devuelve True si la cadena contiene al menos un carácter con distinción de mayúsculas y todas las letras con distinción están en minúsculas. De lo contrario, devuelve False.
"""
#===========================================================================================================================
""" 
title(): Devuelve una nueva cadena con la primera letra de cada palabra en mayúsculas y las letras restantes en minúsculas.
"""
my_str = 'hello world'

title_case_my_str = my_str.title()
# print(title_case_my_str)  # Hello World

#===========================================================================================================================

""" 
Python - Formato - Cadenas

    F-Strings

    Para especificar una cadena como una cuerda f, simplemente pon a delante de la cuerda literal, f y {} añadir corchetes como marcadores de posición para variables y otras operaciones.
"""

age = 36
txt = f"My name is John, I am {age}"


""" Un marcador de posición puede incluir un modificador para formatear el valor.

Un modificador se incluye añadiendo dos puntos seguido de un tipo de formato legal, como que significa número de punto fijo con 2 decimales::.2f """
price = 59
txt = f"The price is {price:.2f} dollars"
#print(txt)

""" 
Un marcador de posición puede contener código Python, como operaciones matemáticas:
"""

txt = f"The price is {20 * 59} dollars"

#===========================================================================================================================

""" 
Escape Character

Un caracter de escape es una barra diagonal seguida del caracter que quieres insertar.\

Un ejemplo de carácter ilegal es una doble comilla dentro de una cadena rodeada de comillas dobles:

txt = "We are the so-called "Vikings" from the north."

El carácter escape te permite usar comillas dobles cuando normalmente no te dejarían:

"""
txt = "We are the so-called \"Vikings\" from the north."


# \'	Single Quote - txt = 'It\'s alright.' -- It's alright.
# \\	Backslash - txt = "This will insert one \\ (backslash)." --- This will insert one \ (backslash).
# \n	New Line - 
# \r	Carriage Return	- retorno de carriage
# \t	Tab	
# \b	Backspace - retroceso
# \f	Form Feed - salto de pagina
# \ooo  Octal value - valor octal	
# \xhh	Hex value - 
#===========================================================================================================================
""" 
Métodos de cuerdas

    Python tiene un conjunto de métodos integrados que puedes usar en cadenas.
    
    Nota: Todos los métodos de cadenas devolven nuevos valores. No cambian la cuerda original.
Método	Descripción
capitalize()	Convierte el primer carácter a mayúscula
casefold()	Convierte la cadena a minúsculas
center()	Devuelve una cadena centrada
count()	Devuelve el número de veces que aparece un valor especificado en una cadena
encode()	Devuelve una versión codificada de la cadena
endswith()	Devuelve True si la cadena termina con el valor especificado
expandtabs()	Establece el tamaño de las tabulaciones en la cadena
find()	Busca un valor especificado en la cadena y devuelve la posición donde se encontró
format()	Da formato a valores especificados dentro de una cadena
format_map()	Da formato a valores especificados dentro de una cadena
index()	Busca un valor especificado en la cadena y devuelve la posición donde se encontró
isalnum()	Devuelve True si todos los caracteres de la cadena son alfanuméricos
isalpha()	Devuelve True si todos los caracteres de la cadena pertenecen al alfabeto
isascii()	Devuelve True si todos los caracteres de la cadena son caracteres ASCII
isdecimal()	Devuelve True si todos los caracteres de la cadena son decimales
isdigit()	Devuelve True si todos los caracteres de la cadena son dígitos
isidentifier()	Devuelve True si la cadena es un identificador válido
islower()	Devuelve True si todos los caracteres de la cadena están en minúsculas
isnumeric()	Devuelve True si todos los caracteres de la cadena son numéricos
isprintable()	Devuelve True si todos los caracteres de la cadena son imprimibles
isspace()	Devuelve True si todos los caracteres de la cadena son espacios en blanco
istitle()	Devuelve True si la cadena sigue las reglas de un título
isupper()	Devuelve True si todos los caracteres de la cadena están en mayúsculas
join()	Une los elementos de un iterable al final de la cadena
ljust()	Devuelve una versión de la cadena alineada a la izquierda
lower()	Convierte la cadena a minúsculas
lstrip()	Devuelve una versión de la cadena sin espacios al principio
maketrans()	Devuelve una tabla de traducción para ser utilizada en operaciones de traducción
partition()	Devuelve una tupla en la que la cadena se divide en tres partes
replace()	Devuelve una cadena en la que un valor especificado es reemplazado por otro valor
rfind()	Busca un valor especificado en la cadena y devuelve la última posición donde se encontró
rindex()	Busca un valor especificado en la cadena y devuelve la última posición donde se encontró donde se encontró
rjust()	Devuelve una versión de la cadena alineada a la derecha
rpartition()	Devuelve una tupla en la que la cadena se divide en tres partes
rsplit()	Divide la cadena en el separador especificado y devuelve una lista
rstrip()	Devuelve una versión de la cadena sin espacios (o caracteres especificados) al final
split()	Divide la cadena en el separador especificado y devuelve una lista
splitlines()	Divide la cadena en los saltos de línea y devuelve una lista
startswith()	Devuelve verdadero (true) si la cadena comienza con el valor especificado
strip()	Devuelve una versión de la cadena sin espacios (o caracteres especificados) al principio y al final
swapcase()	Invierte el formato de mayúsculas y minúsculas: las minúsculas pasan a mayúsculas y viceversa
title()	Convierte el primer carácter de cada palabra a mayúscula
translate()	Devuelve una cadena traducida
upper()	Convierte una cadena a mayúsculas
zfill()	Rellena la cadena con un número especificado de ceros al principio
"""
#===========================================================================================================================


""" 
Booleanos Python


Evalúa valores y variables
La función bool() te permite evaluar cualquier valor, y te dará a ti a cambio, True o False

Evalúa una cadena y un número:

print(bool("Hello"))
print(bool(15))



La mayoría de los valores son verdaderos
Casi cualquier valor se evalúa hasta si tiene algún tipo de contenido.True

Cualquier cadena es True, excepto las cadenas vacías.

Cualquier número es True, excepto 0.

Cualquier lista, tupla, conjunto y diccionario son True, excepto vacíos.



Algunos valores son falsos
De hecho, no hay muchos valores que evalúen a False, salvo los valores vacíos, como (), [], {}, "", el número 0, y el valor None. Y False, por supuesto, el valor se evalúa a False

Lo siguiente devolverá Falso:

bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
bool({})

Las funciones pueden devolver un booleano

Python también tiene muchas funciones integradas que devuelven un valor booleano, como la función, que puede usarse para determinar si un objeto es de un determinado tipo de dato:isinstance()

Comprueba si un objeto es entero o no:

x = 200
print(isinstance(x, int))
"""

#===========================================================================================================================


""" 
Operadores Python

Python divide los operadores en los siguientes grupos:

Operadores aritméticos
Operadores de asignación
Operadores de comparación
Operadores lógicos
Operadores identidad
Operadores de membresía
Operadores bit a bit


División en Python
Python tiene dos operadores de división:

/ - División (devuelve un float)
// - División de suelo (devuelve un int)
"""
#===========================================================================================================================
""" 
Operadores de asignación en Python

Operadores de asignación
Los operadores de asignación se utilizan para asignar valores a variables:

Operator   Example      Sameas
    =	    x = 5	    x = 5	
    +=	    x += 3	    x = x + 3	
    -=	    x -= 3	    x = x - 3	
    *=	    x *= 3	    x = x * 3	
    /=	    x /= 3	    x = x / 3	
    %=	    x %= 3	    x = x % 3	
    //= 	x //=3      x = x // 3	
    **= 	x **=3	    x = x ** 3	
    &=	    x &= 3	    x = x & 3	
    |=	    x |= 3	    x = x | 3	
    ^=	    x ^= 3	    x = x ^ 3	
    >>= 	x >>=3	    x = x >> 3	
    <<= 	x <<=3	    x = x << 3	
    :=	    print(x:=3)	x = 3 print(x)


 """
 #===========================================================================================================================
 
""" 
The Walrus Operator
 
El operador walrus es una característica de Python que permite asignar un valor a una variable dentro de una expresión.

La idea principal es que puedes asignar un valor a una variable y utilizar ese mismo valor al mismo tiempo, sin tener que escribir una asignación separada.
 
"""

edad = 20

print(edad)
# El operador = asigna el valor 20 a la variable edad.

# print(edad := 20)

precio = 10000
descuento = precio * 0.20
precio_final = precio - descuento

# print(precio_final)

precio = 10000

# print(precio_final := precio - precio * 0.20)

#===========================================================================================================================

""" 
Operadores de comparación

Operadores de comparación de encadenamiento
Python permite encadenar operadores de comparación:
"""
x = 5

# print(1 < x < 10)

# print(1 < x and x < 10)
#===========================================================================================================================

""" 
Operadores de identidad en Python

Operadores de identidad
Los operadores identidad se utilizan para comparar los objetos, no si son iguales, sino si en realidad son el mismo objeto, con la misma ubicación de memoria:


Diferencia entre y is==
es - Comprueba si ambas variables apuntan al mismo objeto en memoria
== - Comprueba si los valores de ambas variables son iguales
"""

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

# print(x is z)
# print(x is y)
# print(x == y)

""" 
El operador is not devuelve True si ambas variables no apuntan al mismo objeto:

"""
x = ["apple", "banana"]
y = ["apple", "banana"]

# print(x is not y)
#===========================================================================================================================

""" 
Python Bitwise Operators

Operadores de bits en Python
"""

#===========================================================================================================================

""" 
Precedencia de Operador en Python

Precedencia de operador
La precedencia de operador describe el orden en que se realizan las operaciones.

os paréntesis tienen la mayor precedencia, lo que significa que las expresiones dentro Los paréntesis deben evaluarse primero:
"""
# print((6 + 3) - (6 + 3))


""" 
La multiplicación tiene mayor precedencia que Suma , y por tanto las multiplicaciones son Evaluado antes de añadidos:*+
"""
# print(100 + 5 * 3)

""" 
Orden de precedencia
El orden de precedencia se describe en la tabla siguiente, comenzando con la precedencia más alta en la parte superior:

Operator	    Description	
()	            Parentheses	
**	            Exponentiation	
+x  -x  ~x	    Unary plus, unary minus, and bitwise NOT	
*  /  //  %	    Multiplication, division, floor division, and modulus	
+  -	        Addition and subtraction	
<<  >>	        Bitwise left and right shifts	
&	            Bitwise AND	
^	            Bitwise XOR	
|	            Bitwise OR	
==  !=  >  >=  <  <=  is  is not  in  not in 	Comparisons, identity, and membership operators	
not	            Logical NOT	
and	            AND	
or	            OR	
"""
0
""" 
Evaluación de izquierda a derecha
Si dos operadores tienen la misma precedencia, la expresión se evalúa de izquierda a derecha.
"""

""" 
Adición y La resta tiene la misma precedencia, y por tanto Evaluamos la expresión de izquierda a derecha:+-
"""
# print(5 + 4 - 7 + 3)

#===========================================================================================================================
""" El Operador Ternario 

Es especialmente útil cuando quieres tomar una decisión sencilla y asignar un resultado a una variable.

El operador ternario permite asignar un valor si una condición es verdadera, y otro si es falsa:

"""

num = 6

x = "WEEKEND!" if num > 5 else "Workday"
# Nota: El operador ternario no es un operador real, es una expresión condicional, O una frase abreviada de si lo dicen.

""" En lugar de Elif:
El operador ternario puede usarse en lugar de en sentencias if más largas:elif 

Asignar:
- "Viernes" si num es 5
- "Sábado" si num es 6
- "Domingo" si num es 7
- si no, asignar "día laborable":

num = 6
"""
# x = "Viernes" if num == 5 else "Sábado" if num == 6 else "Domingo" if num == 7 else "día laborable"

""" 
Uso de sentencias if
Estos operadores se pueden usar en condicionales para comparar valores y ejecutar cierto código basado en si el condicional evalúa a True o False.

En Python, el condicional más básico es la declaración if. Aquí está la sintaxis básica:
"""
condition = True
if condition:
    pass # Code to execute if condition is True

#===========================================================================================================================

""" 
Funciones 
También puedes escribir tus propias funciones personalizadas. Para hacerlo, usa la palabra clave def, seguida del nombre que deseas darle a tu función, un par de paréntesis y dos puntos. Luego, en una nueva línea, escribe el código que tu función debería ejecutar. El código que ejecuta la función también se conoce como el cuerpo de la función.

Aquí está un ejemplo de una función personalizada llamada hello que imprime la cadena Hello World en el terminal:
"""

def hello():
    print("¡Hello Word!")
    
# hello()

""" 
Usar parámetros y argumentos
Aquí hay otra función simple que imprime la suma de dos números en el terminal:
"""

def calculo_sum(a,b):
    print(a + b)
    
""" 
Puedes ver que nuestra función, calculate_sum, tiene a y b en sus paréntesis, separados por una coma. Esos se llaman parámetros. Piensa en los parámetros como variables de marcador de posición que actúan como "espacios" para los valores que pasas a las funciones cuando las llamas.
"""
""" 
Para usar los parámetros, tienes que pasar "argumentos". Los argumentos son los valores que pasas a una función cuando la llamas.

Aquí está cómo llamar a la función calculate_sum para sumar juntos los números 3 y 1:
"""
    
# calculo_sum(3, 1)

""" 
    !importante
        ----------------------------------------
        Si llamas a la función sin el número correcto de argumentos, obtendrás un TypeError:
        -----------------------------------------
"""
# calculate_sum()

# TypeError: calculate_sum() missing 2 required positional arguments: 'a' and 'b'

""" 
Argumentos posicionales y por palabra clave
Los argumentos en calculate_sum(3, 1) son argumentos posicionales. Python los asigna a los parámetros según su posición: 3 va a a y 1 va a b.

Aquí tienes una función donde el orden de los argumentos importa:
"""

def introduce(name, age):
    print(f'My name is {name} and I am {age} years old.')

introduce('Alice', 25)
# My name is Alice and I am 25 years old.

""" 
También puedes pasar argumentos por palabra clave escribiendo el nombre del parámetro seguido de = y un valor. Python asigna estos argumentos por nombre, así que puedes escribirlos en un orden diferente:
"""

introduce(age=25, name='Alice')
# My name is Alice and I am 25 years old.

""" 
Aquí, name='Alice' pasa 'Alice' al parámetro name. No asigna una variable llamada name afuera de la función.

Puedes combinar argumentos posicionales y por palabra clave, pero los argumentos posicionales deben ir primero:
"""


""" 
Devolver valores desde funciones
Las funciones también usan una palabra clave especial return para salir de la función y devolver un valor. Si no usas explícitamente return, Python devolverá None por defecto.

Como aprendiste en la lección sobre operadores de identidad, None representa la ausencia de un valor. Aquí indica que la función no ha devuelto un resultado explícito.

"""



""" 
Métodos de lista
Python tiene un conjunto de métodos integrados que puedes usar en listas.

Method	Description
append()	Adds an element at the end of the list
clear()	Removes all the elements from the list
copy()	Returns a copy of the list
count()	Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	Sorts the list
"""

""" 
Python Lists


Las listas se utilizan para almacenar varios elementos en una sola variable.

Las listas son uno de los 4 tipos de datos integrados en Python que se utilizan para almacenar colecciones de los otros 3 son Tuple, Set y Dictionary, todos con diferentes cualidades y usos.

Las listas se crean usando corchetes:

Ejemplo
"""

frutas = ["pera", "uva", "anis"]

"""  
List Items

Los elementos de la lista están ordenados, son modificables y permiten valores duplicados.

Los elementos de la lista están indexados, el primer elemento tiene índice [0], El segundo elemento tiene índice, [1]

Nota: Existen algunos métodos de lista que cambian el orden, pero en general: el orden de los elementos no cambia.

Cambiantes
La lista es cambiable, lo que significa que podemos cambiar, añadir y eliminar elementos de una lista una vez creada.


Permitir duplicados
Como las listas están indexadas, las listas pueden tener elementos con el mismo valor:
"""

frutas = ["apple", "banana", "cherry", "apple", "cherry"]



frutas [1,2,3,4,5,6,7,8,9]



""" 
Longitud de la lista
Para determinar cuántos elementos tiene una lista, utiliza la función: len()

"""
thislist = ["apple", "banana", "cherry"]
# print(len(thislist))

""" 
Elementos de la lista - Tipos de datos
Los elementos de la lista pueden ser de cualquier tipo de dato:
"""
list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]

""" 
Una lista puede contener diferentes tipos de datos:
"""
list1 = ["abc", 34, True, 40, "male"]

""" 
type()
Desde la perspectiva de Python, las listas se definen como objetos con el tipo de dato 'lista':
<class 'list'>
"""

"""
El constructor list()
También es posible usar el constructor list() al crear un nueva lista. 
"""
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
# print(thislist)

""" 
Colecciones de Python (Arrays)
Existen cuatro tipos de datos de colección en el lenguaje de programación Python:

List es una colección ordenada y cambiable. Permite miembros duplicados.
Tupla es una colección ordenada e inmutable. Permite miembros duplicados.
Set es una colección que no está ordenada, inmutable*, y sin indexar. No hay miembros duplicados.
Diccionario es una colección que se ordena** y cambiantes. No hay miembros duplicados.
"""



""" 
Python - Cambiar elementos de la lista


Cambiar el valor del objeto
Para cambiar el valor de un artículo específico, Consulte el número de índice:
"""
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"

""" 
Cambiar un rango de valores de objetos
Para cambiar el valor de los elementos dentro de un rango específico, define una lista con los nuevos valores y consulta el rango de números de índice donde quieres insertar los nuevos valores:
"""
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:2] = ["blackcurrant", "watermelon"]

""" 
Si insertas más elementos de los que reemplazas, los nuevos elementos se insertarán donde lo especificaste y los objetos restantes se moverán en consecuencia:
Cambia el segundo valor reemplazándolo por dos nuevos Valores:
"""

thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["blackcurrant", "watermelon"]
# Nota: La longitud de la lista cambiará cuando el número de elementos insertados no coincida con el número de elementos reemplazados.

""" 
Si insertas menos elementos de los que reemplazas, los nuevos elementos se insertarán donde lo especificaste y los objetos restantes se moverán en consecuencia:
Cambia el segundo y tercer valor reemplazándolo por un solo valor:
"""

thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["watermelon"]


""" 
Elementos insertados
Para insertar un nuevo elemento de lista, sin reemplazar ninguno de los valores existentes, podemos usar el método.insert()

El método inserta un ítem en el índice especificado:insert()
"""

thislist = ["apple", "banana", "cherry"]
thislist.insert(5, "1", '2')
# ['apple', 'banana', 'watermelon']


""" 
Python - Add List Items

Añadir elementos
Para añadir un elemento al final de la lista, utiliza el método:append()

"""

thislist = ["apple", "banana", 4]
thislist.append("orange")
# ['apple', 'banana', 'cherry', 'orange']

""" 
Extender la lista
Para añadir elementos de otra lista a la lista actual, utiliza el método.extend()
"""
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
# ['apple', 'banana', 'cherry', 'mango', 'pineapple', 'papaya']
# 


# 
""" 
Los elementos se añadirán al final de la lista.

Añadir cualquier iterable
El método no tiene que añadir listas, puedes añadir cualquier objeto iterable (tuplas, conjuntos, diccionarios etc.).extend()

Ejemplo
Añadir elementos de una tupla a una lista:

"""
thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)


""" 
Python - Eliminar elementos de la lista

Eliminar el elemento especificado
El método elimina el elemento especificado.remove()
"""
thislist = [2, 5, 5, 5]
thislist.remove(2)


""" 
Si hay más de un elemento con el valor especificado, el método elimina el primero Ocurrencia:
Si no especificas el índice, el método elimina el último elemento.
"""
thislist = [5, 5, 8, 47, 6]
thislist.pop(3)


""" 
La palabra clave (del) también elimina la especificación Índice:
"""
thislist = [5, 4, 1, 23]
del thislist[3]
""" 
La palabra clave también puede eliminar la lista por completo.
"""
del thislist


""" 
Borrar la lista
El método clear() vacía la lista.

La lista sigue ahí, pero no tiene contenido.
"""
thislist = [4, 4, 7, 6]
thislist.clear()

""" 
Python - Ordenar listas

Los objetos de lista tienen un método que ordena la lista alfanuméricamente, ascendente, por defecto:sort()
print(thislist)
""" 
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
thislist = [100, 50, 65, 82, 23]
thislist.sort()

""" 
Ordenar descendente
Para ordenar de forma descendente, utilice el argumento de palabra clave :reverse = True
"""
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)

""" 
Ordenación insensible a mayúsculas y minúsculas
Por defecto, el método distingue entre mayúsculas y minúsculas, lo que resulta en que todas las letras mayúsculas se ordenan antes de las minúsculas:sort()

Ejemplo
La clasificación que distingue mayúsculas y minúsculas puede dar un resultado inesperado:
"""
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()

# print(thislist)



""" 
while
Uso de un bucle de tiempo
Puedes recorrer los elementos de la lista usando un bucle.while

Utilice la función para determinar la longitud de la lista, Luego empieza desde 0 y recorre los elementos de la lista consultando sus índices.len()

Recuerda aumentar el índice en 1 después de cada iteración.
"""

thislist = ["apple", "banana", "cherry"]
i = 0
# while i < len(thislist):
#   print(thislist[i])
#   i = i + 1
  
""" 
Python - Comprensión de listas
"""
    
""" 
for
"""

"""
Ejemplo:

Basándote en una lista de frutas, quieres una lista nueva, que contenga únicamente las frutas con la letra "A" en el nombre.

Sin comprensión de listas tendrás que escribir una declaración con una prueba condicional en su interior:for
"""
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)
"""
Con la comprensión de listas puedes hacer todo eso con una sola línea de código: 
"""
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]
""" 
La sintaxis
newlist = [expression for item in iterable if condition == True]
El valor de retorno es una lista nueva, dejando la lista antigua sin cambios.
Condición
La condición es como un filtro que solo acepta los elementos que evalúan hasta .True
Ejemplo
Acepta solo elementos que no sean "apple":
"""
newlist = [x for x in fruits if x != "apple"]
