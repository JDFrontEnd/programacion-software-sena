import mysql.connector #libreria para la conexion a la base de datos

try:
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="tienda_db"
    )
    if conexion.is_connected():
        print("Conexión exitosa a la base de datos")
        
    cursor = conexion.cursor() #creamos un cursor para ejecutar sentencias sql

    sql = "SELECT * FROM productos" #sentencia sql para seleccionar todos los productos de la tabla productos
    cursor.execute(sql) #ejecutamos la sentencia sql
    resultados = cursor.fetchall() #obtenemos todos los resultados de la consulta
    print("Productos disponibles:")
    for producto in resultados: #iteramos sobre los resultados y los imprimimos
        print(f"ID: {producto[0]}, Nombre: {producto[1]}, Precio: {producto[2]}")
    while True: #creamos un bucle infinito para que el usuario pueda comprar varios productos
        id_producto = input("Ingrese el ID del producto que desea comprar: ")
        cantidad = input("Ingrese la cantidad que desea comprar: ")
        sql = "SELECT * FROM productos WHERE id = %s" #sentencia sql para seleccionar el producto con el id ingresado por el usuario  
        cursor.execute(sql, (id_producto,)) #ejecutamos la sentencia sql   
        producto = cursor.fetchone() #obtenemos el producto seleccionado
        if producto is None: #si el producto no existe, imprimimos un mensaje de error y volvemos al bucle
            print("Producto no encontrado")
            continue
        total = producto[2] * int(cantidad) #calculamos el total a pagar
        print(f"Total a pagar: {total}")
    

except mysql.connector.Error as e:
    print(f"Error al conectar a la base de datos:")

finally:
    if 'conexion' in locals() and conexion.is_connected():
        conexion.close()
        print("Conexión cerrada")

    

""" maquina de golocinas 

menu = {
    "papas": 1000,
    "pool": 2000,
    "festival": 800
}
 

def MenuFun():
    ver_menu = input("¿quieres ver el menu? (si): ").strip().lower()
    if ver_menu != "si":
        print("ERROR: ingrese correctamente 'si'")
        return MenuFun()
    elif ver_menu == "si":
        print(menu)
MenuFun()
    
orden = input("que quieres llevar ej: papas, pool /")
    
total = menu

pago = 10

if "papas" in orden:
    if orden == "papas":
        total = menu["papas"]
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))
    elif orden == "papas, pool" or orden == "pool, papas":
        total = menu["papas"] + menu["pool"]
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))  
    elif orden == "papas, festival" or orden == "festival, papas":
        total = menu["papas"] + menu["festival"]
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))
    elif orden == "papas, pool, festivas" or orden == "papas, festival, pool" or orden == "pool, papas, festival" or orden == "pool, festival, papas" or orden == "festival, papas, pool" or orden == "festival, pool, papas":
        total = menu["papas"] + menu["pool"] + menu["festival"]
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))   
elif "pool" in orden:    
    if orden == "pool":
        total == menu["pool"]
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))
    elif orden == "pool, festival" or orden == "festival, pool":
        total = menu["pool"] + menu["festival"]    
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))
elif "festival" in orden:
    if orden == "festival":
        total = menu["festival"]
        pago = int(input(f"total a pagar: {total} ingrese el total a pagar: /"))

if pago != total:
    pago = int(input(f"El total a pagar es incorreto: {total} ingrese el total a pagar: /"))
    

if pago == int(total):
    print("pago verificado, gracias por su compra")"""