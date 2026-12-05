import mysql.connector  # librería para la conexión a la base de datos
 
""" conexion = mysql.connector.connect()  """  # 1. conectar
  
""" try:
    # 1. Conectar a la base de datos
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="tienda"
    )
 
    if conexion.is_connected():
        print("Conexión exitosa a la base de datos") 
        
cursor = conexion.cursor()  
sql = "INSERT INTO productos (nombre, valor, stock, id_categorias) VALUES (%s, %s, %s, %s)"
    datos = ("Cargador USB-C", 45000, 20, 1)
    cursor.execute(sql, datos)    
 
 
    conexion.commit()
    cursor.close()                                
    conexion.close() 
    
    
    
    sql = "INSERT INTO productos (nombre, valor, stock, id_categorias) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, ("Cargador USB-C", 45000, 20, 1))
    conexion.commit() 
    
    cursor.execute("SELECT * FROM productos")
    for fila in cursor.fetchall():
        print(fila)
    sql = "UPDATE productos SET valor = %s, stock = %s WHERE id_productos = %s"
    cursor.execute(sql, (95000, 12, 2))
    conexion.commit() 
 
 
    sql = "DELETE FROM productos WHERE id_productos = %s"
    cursor.execute(sql, (13,))
    conexion.commit() 
 
 
    cursor.execute("SELECT * FROM productos")
 
    resultados = cursor.fetchall()  # lista con todas las filas
 
    for fila in resultados:
        print(fila)

    cursor.close() 
 
 
    cursor.execute("SELECT id_productos, nombre, valor, stock FROM productos")
 
    for id_p, nombre, valor, stock in cursor.fetchall():
        print(f"{id_p:>3} | {nombre:<22} | $ {valor:>12,.0f} | {stock:>3} und")
 
    cursor.close() 
 
    cursor.execute("SELECT * FROM productos WHERE id_productos = %s", (1,))
 
    fila = cursor.fetchone()  # una sola fila, o None si no hay
 
    if fila:
        print("Encontrado:", fila)
    else:
        print("No existe ese producto")
 
    cursor.close() 
    
    texto = input("Buscar: ")
 
    cursor = conexion.cursor()
    sql = "SELECT id_productos, nombre, valor FROM productos WHERE nombre LIKE %s"
    cursor.execute(sql, (f"%{texto}%",))
 
    for fila in cursor.fetchall():
        print(fila)
    print(f"{cursor.rowcount} resultado(s)")
 
    cursor.close() 
 
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT nombre, valor, stock FROM productos LIMIT 3")
 
    for fila in cursor.fetchall():
        print(fila["nombre"], "→", fila["stock"], "unidades")
        print(fila)
 
    cursor.close() 
 
 
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT nombre, valor, stock FROM productos LIMIT 3")
 
    for fila in cursor.fetchall():
        print(fila["nombre"], "→", fila["stock"], "unidades")
        print(fila)
 
    cursor.close()

  
    id_p = int(input("Id del producto: "))       # 2
    valor = float(input("Nuevo valor: "))         # 95000
    stock = int(input("Nuevo stock: "))           # 12
 
    cursor = conexion.cursor()
    sql = "UPDATE productos SET valor = %s, stock = %s WHERE id_productos = %s"
    cursor.execute(sql, (valor, stock, id_p))
    conexion.commit()
 
    if cursor.rowcount > 0:
        print("Producto actualizado")
    else:
        print("No existe un producto con ese id")
 
    cursor.close()
    
    
  
  
    id_p = int(input("Id del producto: "))       # 2
    valor = float(input("Nuevo valor: "))         # 95000
    stock = int(input("Nuevo stock: "))           # 12
 
    cursor = conexion.cursor()
    sql = "UPDATE productos SET valor = %s, stock = %s WHERE id_productos = %s"
    cursor.execute(sql, (valor, stock, id_p))
    conexion.commit()
 
    if cursor.rowcount > 0:
        print("Producto actualizado")
    else:
        print("No existe un producto con ese id")
 
    cursor.close() 
    
    
    cursor = conexion.cursor()
    sql = "INSERT INTO productos (nombre, valor, stock, id_categorias) VALUES (%s, %s, %s, %s)"
    try:
        cursor.execute(sql, ("Parlante", 120000, 5, 1))
        cursor.execute(sql, ("Balón", 60000, 10, 99))  # la categoría 99 no existe
        conexion.commit()        # solo llega aquí si las dos funcionaron
        print("Se guardaron los dos productos")
    except mysql.connector.Error as e:
        conexion.rollback()      # deshace TODO lo pendiente
        print("Error:", e.msg)
        print("Se deshicieron los cambios")
    finally:
        cursor.close() 
 
except mysql.connector.Error as e:
    print(f"Error al conectar a la base de datos: {e}")    

finally:
    if "conexion" in locals() and conexion.is_connected():
        conexion.close()
        print("Conexión cerrada")

 """


CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "tienda",
}
 
 
def conectar():
    return mysql.connector.connect(**CONFIG)
 
 
def mostrar(cursor):
    """Imprime el resultado de un SELECT como tabla."""
    filas = cursor.fetchall()
    if not filas:
        print("  (sin resultados)")
        return
    columnas = [d[0] for d in cursor.description]
    anchos = [max(len(str(c)), *(len(str(f[i])) for f in filas)) for i, c in enumerate(columnas)]
    linea = "+".join("-" * (a + 2) for a in anchos)
    print(linea)
    print("|".join(f" {c:<{a}} " for c, a in zip(columnas, anchos)))
    print(linea)
    for f in filas:
        print("|".join(f" {str(v):<{a}} " for v, a in zip(f, anchos)))
    print(linea)
 
 
# ---------- C · CREAR ----------
def insertar(conexion):
    nombre = input("Nombre: ")
    valor = float(input("Valor: "))
    stock = int(input("Stock: "))
    id_cat = int(input("Id de la categoría: "))
    cursor = conexion.cursor()
    sql = "INSERT INTO productos (nombre, valor, stock, id_categorias) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (nombre, valor, stock, id_cat))
    conexion.commit()
    print(f"Producto guardado con id {cursor.lastrowid}")
    cursor.close()
 
 
# ---------- R · LEER ----------
def listar(conexion):
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT p.id_productos AS id, p.nombre, c.nombre AS categoria, p.valor, p.stock
        FROM productos AS p
        INNER JOIN categorias AS c ON p.id_categorias = c.id_categorias
        ORDER BY p.id_productos""")
    mostrar(cursor)
    cursor.close()
 
 
def buscar(conexion):
    texto = input("Texto a buscar: ")
    cursor = conexion.cursor()
    cursor.execute("SELECT id_productos, nombre, valor, stock FROM productos WHERE nombre LIKE %s",
                   (f"%{texto}%",))
    mostrar(cursor)
    cursor.close()
 
 
# ---------- U · ACTUALIZAR ----------
def actualizar(conexion):
    id_p = int(input("Id del producto: "))
    valor = float(input("Nuevo valor: "))
    stock = int(input("Nuevo stock: "))
    cursor = conexion.cursor()
    sql = "UPDATE productos SET valor = %s, stock = %s WHERE id_productos = %s"
    cursor.execute(sql, (valor, stock, id_p))
    conexion.commit()
    print("Producto actualizado" if cursor.rowcount else "No existe un producto con ese id")
    cursor.close()
 
 
# ---------- D · ELIMINAR ----------
def eliminar(conexion):
    id_p = int(input("Id del producto a eliminar: "))
    if input("¿Seguro? (s/n): ").lower() != "s":
        print("Cancelado")
        return
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM productos WHERE id_productos = %s", (id_p,))
    conexion.commit()
    print("Eliminado" if cursor.rowcount else "No existe un producto con ese id")
    cursor.close()
 
 
# ---------- MENÚ ----------
def main():
    try:
        conexion = conectar()
    except mysql.connector.Error as e:
        print(f"No se pudo conectar: {e}")
        return
 
    print("Conexión exitosa a tienda_db")
    opciones = {
        "1": ("Listar productos", listar),
        "2": ("Buscar producto", buscar),
        "3": ("Insertar producto", insertar),
        "4": ("Actualizar producto", actualizar),
        "5": ("Eliminar producto", eliminar),
    }
    while True:
        print("\n===== TIENDA =====")
        for clave, (texto, _) in opciones.items():
            print(f" {clave}. {texto}")
        print(" 0. Salir")
        opcion = input("Opción: ").strip()
        if opcion == "0":
            break
        if opcion in opciones:
            try:
                opciones[opcion][1](conexion)
            except mysql.connector.Error as e:
                conexion.rollback()
                print(f"Error de MySQL: {e.msg}")
            except ValueError:
                print("Escriba un número válido.")
        else:
            print("Opción no válida")
 
    conexion.close()
    print("Conexión cerrada. ¡Hasta luego!")
 
 
if __name__ == "__main__":
    main()