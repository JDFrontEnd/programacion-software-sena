import mysql.connector  # librería para la conexión a la base de datos
 
conexion = mysql.connector.connect()   # 1. conectar
  
try:
    # 1. Conectar a la base de datos
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="tienda_db"
    )
 
    if conexion.is_connected():
        print("Conexión exitosa a la base de datos")
        
    cursor = conexion.cursor()  
    
    sql = "INSERT INTO productos (nombre, valor, stock, id_categorias) VALUES (%s, %s, %s, %s)"
    datos = ("Cargador USB-C", 45000, 20, 1)
    cursor.execute(sql, datos)    
 
 
    conexion.commit()
    
    
    
    
    sql = "INSERT INTO productos (nombre, valor, stock, id_categorias) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, ("Cargador USB-C", 45000, 20, 1))
    conexion.commit()
    
    cursor.execute("SELECT * FROM productos")
    for fila in cursor.fetchall():
        print(fila)
 
 
 
 
 
 
 
 
 
 
 
 
 
 
except mysql.connector.Error as e:
    print(f"Error al conectar a la base de datos: {e}")    

finally:
    if "conexion" in locals() and conexion.is_connected():
        conexion.close()
        print("Conexión cerrada")


